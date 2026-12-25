import asyncio
import socket
import ssl
from threading import Thread, Event
from time import sleep
from uuid import uuid4

import lz4.block
from python_socks.async_.asyncio import Proxy
from python_socks._types import ProxyType

from .dispatcher import Dispatcher
from .cipher import AstandyCipher
from .events import BaseEvents
from .types.extras import ConnectionInfo
from .types.rpc_target import RpcTarget
from .generated import Generated, CADATA, GeneratedEvent, GENERATED_UPDATES, UPDATE_INDEX
try:
    from .generated import resolve_update
except ImportError:
    resolve_update = None
from .services import Services
from .logging import AstandyLoggers
from .updates import Connected
from .utils import run_on_uvloop
from .parser import Parser
from .schemes.messages_pb2 import Response, ServerMsg
from .errors import AstandyRPCException, AstandyRPCTimeoutError, AstandyConnectionError
from . import version

REQUEST_TIMEOUT = 15
READ_POLL_INTERVAL = 0.1
STREAM_READER_LIMIT = 4 * 1024 * 1024


class StandClient(Services, BaseEvents, Generated):
    """
    Connect to the game server, call methods, and get events.

    :param handshake: Handshake token for login
    :param ping_timeout: [Default: 15] How long to wait for a ping reply, in seconds.
    :param alias_name: [Default: class name] Client name shown in logs.
    :param reconnect_enable: [Default: True] Connect again if the connection closes.
    """
    SERVER_HOST = "server.boltgaming.io"
    SERVER_PORT = 2223

    def __init__(self, 
                 handshake: str, 
                 ping_timeout=15, 
                 alias_name = '', 
                 reconnect_enable=True,
                 host=None,
                 port=None,
                 username=None,
                 password=None,
                 max_retry_count=3
            ):
        super().__init__()
        Services.__init__(self)
        
        self.ping_timeout = ping_timeout
        self.reconnect_enable = reconnect_enable
        self.proxy_host = host
        self.proxy_port = port
        self.proxy_username = username
        self.proxy_password = password
        self.max_retry_count = max_retry_count

        self._handshake = handshake
        if not alias_name: alias_name = self.__class__.__name__
        
        self._dp = Dispatcher(self)
        self._reader: asyncio.StreamReader = None
        self._writer: asyncio.StreamWriter = None
        self._sock: socket.socket = None
        self._loop = None

        self._running = False
        self._stopped = False
        self._is_first_connect = True
        self._connect_attempts_number = 0
        self._connect_info: ConnectionInfo = ConnectionInfo()
        self._pending_ping: asyncio.Event = asyncio.Event()
        self._reconnecting: asyncio.Event = asyncio.Event()
        self._pending_requests: dict[str, asyncio.Future] = {}

        self._connected = asyncio.Event()
        self._disconnected = asyncio.Event()
        self._send_lock = asyncio.Lock()
        self._authenticated = asyncio.Event()

        self.cipher: AstandyCipher
        self._logger = AstandyLoggers.get_logger(alias_name)

    @property
    def logger(self):
        return self._logger
    
    async def _connect_proxy(self):
        proxy = Proxy(
            proxy_type=ProxyType.SOCKS5,
            host=self.proxy_host,
            port=self.proxy_port,
            username=self.proxy_username,
            password=self.proxy_password
        )

        return await proxy.connect(
            dest_host=StandClient.SERVER_HOST,
            dest_port=StandClient.SERVER_PORT
        )

    async def _connect(self):
        await self._disconnect()
        self._sock = None

        context = ssl.create_default_context()
        if not CADATA:
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
        else:
            context.load_verify_locations(cadata=CADATA)

        host = StandClient.SERVER_HOST
        port = StandClient.SERVER_PORT
        sock = None
        if self.proxy_host and self.proxy_port:
            host = None
            port = None
            self._sock = await self._connect_proxy()

        self._reader, self._writer = await asyncio.open_connection(
            host=host,
            port=port,
            sock=self._sock,
            ssl=context,
            server_hostname=StandClient.SERVER_HOST,
            limit=STREAM_READER_LIMIT,
        )

        self._running = True 

    async def _disconnect(self):
        self._fail_pending_requests()
        try:
            if self._writer:
                self._writer.close()
                await self._writer.wait_closed()
            
            if self._sock:
                self._sock.close()
        except (ssl.SSLError, OSError):
            self.logger.warning('Server sent data after connection closed!')
        finally:
            self._writer = None
            self._reader = None
            self._sock = None

        self._disconnected.set()
        self._authenticated.clear()
        self._connected.clear()

    def _fail_pending_requests(self):
        for request_id, future in list(self._pending_requests.items()):
            if not future.done():
                future.set_exception(AstandyConnectionError(
                    "Connection closed before the RPC response arrived.",
                    request_id=request_id,
                ))

    async def start(self):
        """
        Start the client.

        Connect to the game server.
        :raises ConnectionError: If the client cannot connect to the game server
        """    
        self._run_task = asyncio.create_task(self._run())
        wait_task = asyncio.create_task(self._authenticated.wait())

        done, pending = await asyncio.wait(
            [self._run_task, wait_task],
            return_when=asyncio.FIRST_COMPLETED
        )

        if self._run_task in done:
            wait_task.cancel()
            try:
                await wait_task
            except asyncio.CancelledError:
                pass
            if self._run_task.exception(): raise self._run_task.exception()

    async def idle(self):
        """
        Keep the client running while other async tasks can run.

        """
        while self._running:
            await asyncio.sleep(0.1)
        
        
    async def _run(self):
        self._loop = asyncio.get_event_loop()

        while not self._stopped and (self.reconnect_enable or self._is_first_connect):
            self._connect_attempts_number += 1

            if self._connect_attempts_number > self.max_retry_count: raise ConnectionError

            if not self._is_first_connect: self.logger.info('Reconnecting!')
            self.cipher = AstandyCipher()
            self.generate_keys()
            
            try:
                await self._connect()
                self._connected.set()

                asyncio.create_task(self._initialize())
            except Exception as e:
                self.logger.warning(f'Connection failed {e}!')


            await self._read_loop()

            await self._disconnect()

    async def _before_connected(self):
        """Finish setup after hello, before start() finishes and OnConnect runs."""
        await self.handshake(self._handshake)

    async def _initialize(self):
        try:
            await self.hello()
            await self._before_connected()
            asyncio.create_task(self._ping_loop())
            self._authenticated.set()

            if not self._is_first_connect: self.logger.info('Reconnected!')
            self._is_first_connect = False
            self._connect_attempts_number = 0

            await self._dp.call_listeners(Connected())
        except AstandyRPCException as ex:
            self.logger.critical(f'Failed to authorize {ex}!')
            self._running = False
        except Exception:
            self.logger.exception('Failed to initialize session')
            self._running = False

    async def _read_loop(self):
        try:
            while self._running:
                msg_leng = await self._read_header()
                if msg_leng <= 0: continue
            
                msg = await self._read_exactly(msg_leng)
                if not msg: continue

                if msg == b'\x01': 
                    self._pending_ping.set()
                    continue
            
                asyncio.create_task(self._handle_msg(Parser.parse_response(msg)))
        finally:
            self._running = False
            self._fail_pending_requests()

    async def _ping_loop(self):
        self._logger.extra = self._connect_info
        while self._running:
            self._pending_ping.clear()
            start_time = asyncio.get_event_loop().time()

            if not await self.send_payload(b'\x01'):
                self._logger.critical('Failed to send ping!')
            try:
                await asyncio.wait_for(self._pending_ping.wait(), timeout=self.ping_timeout)
            except asyncio.TimeoutError:
                self._running = False
                self._logger.critical('Ping not received!')
                break
            
            self._connect_info.ping = int((asyncio.get_event_loop().time() - start_time) * 1000)
            
            await asyncio.sleep(5)
        

    async def _read_exactly(self, size: int, timeout: float | None = None) -> bytes | None:
        if not self._reader:
            return None
        if size <= 0:
            return b""

        read_task = asyncio.create_task(self._reader.readexactly(size))
        deadline = None if timeout is None else asyncio.get_running_loop().time() + timeout
        try:
            while self._running:
                wait_timeout = READ_POLL_INTERVAL
                if deadline is not None:
                    remaining = deadline - asyncio.get_running_loop().time()
                    if remaining <= 0:
                        return None
                    wait_timeout = min(wait_timeout, remaining)

                done, _ = await asyncio.wait({read_task}, timeout=wait_timeout)
                if read_task in done:
                    return read_task.result()
            return None
        except asyncio.IncompleteReadError:
            self._running = False
            self._logger.critical("Connection closed by server!")
            return None
        except Exception as e:
            self._running = False
            self._logger.exception(f"Unexpected error while reading payload: {e}")
            return None
        finally:
            if not read_task.done():
                read_task.cancel()
                try:
                    await read_task
                except (asyncio.CancelledError, Exception):
                    pass

    async def _read_header(self):
        header = await self._read_exactly(4)
        if not header: return -1
        return int.from_bytes(header, byteorder='big')
    
    async def _handle_msg(self, server_msg: ServerMsg):
        for response in server_msg.responses:
            future = self._pending_requests.get(response.id)
            if future is not None and not future.done():
                future.set_result(response)
            else:
                self._logger.warning(f"Skipped {response.id} response!")
        
        for event in server_msg.events:
            update = resolve_update(event.listener, event.event, event.code, event.params.one) if resolve_update else None
            if update:
                await self._dp.call_listeners(update)
            elif GeneratedEvent.has_value(event.code):
                await self._dp.call_listeners(GENERATED_UPDATES[event.code][UPDATE_INDEX[event.code]](event.params.one))
            else:
                self.logger.warning(f"Unknown event code {event.code}!")

        for compressed in server_msg.compressed_instances:
            data = lz4.block.decompress(compressed.compressed, uncompressed_size=compressed.uncompressed_size)
            await self._handle_msg(Parser.parse_response(data))

    async def rpc_call(self, target: RpcTarget, timeout: float | None = REQUEST_TIMEOUT) -> Response:
        """Send a request and wait for a reply. Raise an error if the request fails.

        :param target: Request target.
        :param timeout: Time limit in seconds to send the request and get a reply. Use None for no limit.
        :raises AstandyRPCException: The server returned an error.
        :raises AstandyRPCTimeoutError: The request took too long.
        :raises AstandyConnectionError: The connection failed or closed.
        """
        request_id = str(uuid4())
        future = asyncio.get_running_loop().create_future()
        self._pending_requests[request_id] = future

        async def exchange():
            if not await self._send_payload(Parser.new_msg(
                request_id, target.code, target.request, target.service, target.method
            )):
                raise AstandyConnectionError(
                    "Failed to send RPC: connection lost or closed.",
                    request_id=request_id, service=target.service, method=target.method,
                )
            return await future

        try:
            response = await asyncio.wait_for(exchange(), timeout=timeout)
            Parser.raise_for_exception(response, target=target)
            return response
        except asyncio.TimeoutError as exc:
            raise AstandyRPCTimeoutError(target, request_id, timeout) from exc
        except AstandyConnectionError as exc:
            exc.service = target.service
            exc.method = target.method
            raise
        except OSError as exc:
            raise AstandyConnectionError(
                "Transport failed during RPC.", request_id=request_id,
                service=target.service, method=target.method,
            ) from exc
        finally:
            self._pending_requests.pop(request_id, None)
            if not future.done():
                future.cancel()
            elif not future.cancelled():
                future.exception()  # Retrieve disconnect errors even if sending failed.

    async def send_request(self, code: int, request:bytes):
        """
        Send a request to the game server and wait for a reply.

        :param code: RPC method code
        :param request: Request data
        """
        return await self.rpc_call(
            RpcTarget(
                code,
                "",
                "",
                request,
                False
            )
        )
    
    async def _send_payload(self, payload):
        await self._connected.wait()
        if not self._running or not self._writer: return False

        async with self._send_lock:
            try:
                self._writer.write(len(payload).to_bytes(4, byteorder='big')+payload)
                await self._writer.drain()
                return True
            except (BrokenPipeError, ConnectionResetError):
                self._logger.critical("Connection lost while sending data.")
                return False
            except Exception as e:
                self._logger.exception(f"Unexpected error while sending payload: {e}")
                return False
    
    async def send_payload(self, payload: bytes):
        """
        Send data to the server.

        :param payload: Data to send.
        :return: True if the data was sent, otherwise False.
        """
        if not await self._send_payload(payload):
            self._running = False
            return False
        return True

    async def stop(self):
        """
        Stop the client.
        """
        if not self._running: return
        self._disconnected.clear()
        self._stopped = True
        self._running = False
        await self._disconnected.wait()
