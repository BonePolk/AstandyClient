import asyncio
import json
import random
from urllib.parse import unquote, urlsplit

import aiohttp

from .cipher import AstandyCipher
from .client import StandClient
from .errors import SomniaAPIError
from .generated.protos import relay_message_pb2 as relay
from .updates import Connected


class SomniaClient(StandClient):
    """
    Client with automatic login through Somnia.

    :param key: Somnia API key
    :param base_url: Somnia API address
    :param api_timeout: How long to wait for an API reply, in seconds
    """
    def __init__(self,
                 key: str,
                 *args,
                 base_url='https://somnia.pro/api/v1',
                 api_timeout=45.0,
                 **kwargs
            ):
        super().__init__('', *args, **kwargs)

        self._somnia_key = key
        self.email: str | None = None
        self.accounts: dict[str, dict] = {}
        self.base_url = base_url.rstrip('/')
        self.api_timeout = api_timeout
        self._attempt_error: Exception | None = None
        self._last_error: Exception | None = None
        self._in_run = False
        self._init_task: asyncio.Task | None = None

    def _is_connection_active(self) -> bool:
        return bool(self._running or self._writer or self._sock or self._connected.is_set())

    def _close_current_connection(self, exc: Exception):
        if self._attempt_error is None:
            self._attempt_error = exc
        self._last_error = exc
        self._running = False
        self._fail_pending_requests()
        if self._writer:
            self._writer.close()
        elif self._sock:
            self._sock.close()
        self._connected.clear()
        self._authenticated.clear()

    def _handle_connection_error(self, exc: Exception):
        if self._in_run or self._is_connection_active():
            self._close_current_connection(exc)

    def _raise_api_error(self, message: str, *, status=None, path=None, detail=None, cause=None):
        error = SomniaAPIError(message, status=status, path=path, detail=detail)
        self._handle_connection_error(error)
        if cause is not None:
            raise error from cause
        raise error

    @staticmethod
    async def _read_error_detail(response: aiohttp.ClientResponse) -> str | None:
        try:
            text = (await response.text()).strip()
        except Exception:
            return None
        if not text:
            return None
        try:
            body = json.loads(text)
        except ValueError:
            return text[:500]
        if isinstance(body, dict):
            for key in ('detail', 'error', 'message'):
                value = body.get(key)
                if value:
                    return str(value)
        return text[:500]

    async def _api_request(self, method: str, path: str, payload=None) -> dict:
        try:
            async with aiohttp.ClientSession(
                headers={'Authorization': f'Bearer {self._somnia_key}'},
                cookie_jar=aiohttp.DummyCookieJar(),
                timeout=aiohttp.ClientTimeout(total=self.api_timeout)
            ) as session:
                async with session.request(
                    method,
                    f'{self.base_url}{path}',
                    json=payload,
                    allow_redirects=False
                ) as response:
                    if 300 <= response.status < 400:
                        self._raise_api_error(
                            f'Somnia API {method} {path} returned an unexpected redirect (HTTP {response.status})',
                            status=response.status,
                            path=path,
                        )
                    if response.status >= 400:
                        detail = await self._read_error_detail(response)
                        message = f'Somnia API {method} {path} failed (HTTP {response.status})'
                        if detail:
                            message = f'{message}: {detail}'
                        self._raise_api_error(
                            message,
                            status=response.status,
                            path=path,
                            detail=detail,
                        )
                    try:
                        data = await response.json()
                    except (aiohttp.ContentTypeError, ValueError) as exc:
                        self._raise_api_error(
                            f'Somnia API {method} {path} returned invalid JSON',
                            status=response.status,
                            path=path,
                            cause=exc,
                        )
        except SomniaAPIError:
            raise
        except TimeoutError as exc:
            self._raise_api_error(
                f'Somnia API {method} {path} timed out after {self.api_timeout}s',
                path=path,
                cause=exc,
            )
        except aiohttp.ClientError as exc:
            self._raise_api_error(
                f'Somnia API {method} {path} request failed: {exc}',
                path=path,
                cause=exc,
            )

        if not isinstance(data, dict):
            self._raise_api_error(
                f'Somnia API {method} {path} returned a non-object response',
                path=path,
            )

        return data

    def _required_text(self, data: dict, field: str, *, path: str | None = None) -> str:
        value = data.get(field)
        if not isinstance(value, str) or not value:
            self._raise_api_error(f'Somnia API missing required string: {field}', path=path)

        return value

    async def somnia_me(self) -> dict:
        """
        Check API key and subscription.
        """
        return await self._api_request('GET', '/me')

    async def somnia_accounts(self) -> list[dict]:
        """
        Get saved Somnia accounts.
        """
        data = await self._api_request('GET', '/accounts')
        accounts = data.get('accounts')
        if not isinstance(accounts, list):
            self._raise_api_error('Somnia API missing accounts list', path='/accounts')

        return accounts

    async def get_accounts(self) -> dict[str, dict]:
        """
        Load accounts again and return a dictionary with emails as keys.
        """
        accounts = {}
        for account in await self.somnia_accounts():
            if not isinstance(account, dict):
                self._raise_api_error('Somnia API returned an invalid account', path='/accounts')
            email = self._required_text(account, 'email', path='/accounts').strip().lower()
            accounts[email] = account

        self.accounts = accounts
        return self.accounts

    async def start(self, email: str | None = None):
        """
        Start the client with a saved Somnia account.

        :param email: Account email. Leave it out to load accounts and pick one at random.
        """
        task = getattr(self, '_run_task', None)
        if self._running or (task is not None and not task.done()):
            raise RuntimeError('Client is already started')

        if email is None:
            accounts = await self.get_accounts()
            if not accounts: raise ValueError('Somnia has no saved accounts')
            email = random.choice(list(accounts))

        if not isinstance(email, str) or not email.strip():
            raise ValueError('email must be a non-empty string')

        self.email = email.strip().lower()
        self._stopped = False
        self._attempt_error = None
        self._last_error = None
        self._connect_attempts_number = 0
        self._is_first_connect = True
        self._authenticated.clear()
        self._disconnected.clear()
        await super().start()

    async def _run(self):
        self._loop = asyncio.get_event_loop()
        self._in_run = True
        try:
            while not self._stopped and (self.reconnect_enable or self._is_first_connect):
                self._connect_attempts_number += 1

                if self._connect_attempts_number > self.max_retry_count:
                    if self._last_error is not None:
                        raise self._last_error
                    raise ConnectionError

                if not self._is_first_connect:
                    self.logger.info('Reconnecting!')
                self.cipher = AstandyCipher()
                self.generate_keys()

                self._attempt_error = None
                try:
                    await self._connect()
                    self._connected.set()

                    self._init_task = asyncio.create_task(self._initialize())
                except Exception as e:
                    self.logger.warning(f'Connection failed: {e}')
                    self._close_current_connection(e)

                await self._read_loop()

                init_task = self._init_task
                self._init_task = None
                if init_task is not None and not init_task.done():
                    init_task.cancel()
                    try:
                        await init_task
                    except asyncio.CancelledError:
                        pass

                await self._disconnect()

                if self._attempt_error is not None and not self._stopped:
                    self._last_error = self._attempt_error
                    if self._connect_attempts_number >= self.max_retry_count or (
                        not self.reconnect_enable and not self._is_first_connect
                    ):
                        raise self._last_error
        finally:
            self._in_run = False

    async def _initialize(self):
        try:
            await self.hello()
            await self._before_connected()
            if self._stopped or self._attempt_error is not None or (self._in_run and not self._running):
                return
            asyncio.create_task(self._ping_loop())
            self._authenticated.set()

            if not self._is_first_connect:
                self.logger.info('Reconnected!')
            self._is_first_connect = False
            self._connect_attempts_number = 0
            self._last_error = None

            await self._dp.call_listeners(Connected())
        except asyncio.CancelledError:
            raise
        except Exception as ex:
            self.logger.critical(f'Failed to initialize Somnia session: {ex}')
            self._close_current_connection(ex)

    async def _connect(self):
        if not self.email: raise ValueError('Select an account with start() before connecting')

        payload = {'email': self.email}

        data = await self._api_request('POST', '/handshake', payload)
        self._handshake = self._required_text(data, 'handshake', path='/handshake')
        self._set_proxy(data.get('proxy'))

        await super()._connect()

    def _set_proxy(self, proxy: str | None):
        self.proxy_host = None
        self.proxy_port = None
        self.proxy_username = None
        self.proxy_password = None

        if not proxy or proxy == '(SOMNIA PROXY)': return

        parsed = urlsplit(proxy)
        if parsed.scheme != 'socks5' or not parsed.hostname or not parsed.port:
            raise ValueError('Somnia API returned an invalid SOCKS5 proxy')

        self.proxy_host = parsed.hostname
        self.proxy_port = parsed.port
        self.proxy_username = unquote(parsed.username) if parsed.username is not None else None
        self.proxy_password = unquote(parsed.password) if parsed.password is not None else None

    async def _warden(self, **payload):
        return await self.raw.RelayRemoteService.execute(
            self,
            relay.ExecuteRequest(
                payload={'provider': b'warden', **payload}
            )
        )

    async def _before_connected(self):
        await super()._before_connected()

        token_response: relay.ExecuteResponse = await self._warden(method=b'token')
        token = token_response.values.items.get('token')
        if not token: raise RuntimeError('Warden did not return a session token')

        features_response: relay.ExecuteResponse = await self._warden(
            method=b'features',
            platform=b'android',
            cpu_arch=b'arm64',
            store=b'google_play'
        )
        data4 = features_response.values.items.get('data4')
        if not data4: raise RuntimeError('Warden did not return data4 challenge')

        data = await self._api_request('POST', '/device/run', {
            'email': self.email,
            'req': data4,
            'nonce': token
        })
        result = self._required_text(data, 'result', path='/device/run')

        await self._warden(
            method=b'feature',
            name=b'data4',
            data=result.encode('utf-8')
        )
        await self.me()
