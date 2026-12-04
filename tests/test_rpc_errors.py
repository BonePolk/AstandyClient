import asyncio
import unittest
from unittest.mock import AsyncMock, Mock

from Astandy.client import StandClient
from Astandy.errors import AstandyRPCException, AstandyRPCTimeoutError, AstandyConnectionError
from Astandy.parser import Parser
from Astandy.schemes.messages_pb2 import Response, ServerMsg
from Astandy.types.rpc_target import RpcTarget


class RPCErrorTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.client = object.__new__(StandClient)
        self.client._pending_requests = {}
        self.client._logger = Mock()
        self.client._writer = None
        self.client._sock = None
        self.client._disconnected = asyncio.Event()
        self.client._authenticated = asyncio.Event()
        self.client._connected = asyncio.Event()
        self.target = RpcTarget(23, "PlayerRemoteService", "getCurrentPlayer", b"")

    async def respond(self, code=0):
        response = Response(id=next(iter(self.client._pending_requests)))
        response.exception.code = code
        response.exception.at = 123
        response.exception.properties["reason"] = "test"
        await self.client._handle_msg(ServerMsg(responses=[response]))
        return True

    async def test_server_error_has_description_context_and_original_payload(self):
        async def send(_):
            return await self.respond(3303)
        self.client._send_payload = send
        with self.assertRaises(AstandyRPCException) as caught:
            await self.client.rpc_call(self.target)
        error = caught.exception
        self.assertEqual(error.code, 3303)
        self.assertIn("currency", error.description)
        self.assertEqual(error.properties, {"reason": "test"})
        self.assertEqual(error.at, 123)
        self.assertEqual(error.method, "getCurrentPlayer")
        self.assertIs(error.args[0], error.error)
        self.assertIn("3303", str(error))
        self.assertFalse(self.client._pending_requests)

    async def test_success_and_duplicate_response(self):
        async def send(_):
            await self.respond()
            await self.respond()
            return True
        self.client._send_payload = send
        response = await self.client.rpc_call(self.target)
        self.assertEqual(response.exception.code, 0)
        self.assertFalse(self.client._pending_requests)

    async def test_timeout_covers_blocked_send(self):
        async def send(_):
            await asyncio.Event().wait()
        self.client._send_payload = send
        with self.assertRaises(AstandyRPCTimeoutError) as caught:
            await self.client.rpc_call(self.target, timeout=0.01)
        self.assertIsInstance(caught.exception, TimeoutError)
        self.assertFalse(self.client._pending_requests)

    async def test_timeout_and_late_response(self):
        self.client._send_payload = AsyncMock(return_value=True)
        with self.assertRaises(AstandyRPCTimeoutError) as caught:
            await self.client.rpc_call(self.target, timeout=0.01)
        await self.client._handle_msg(ServerMsg(responses=[Response(id=caught.exception.request_id)]))
        self.assertFalse(self.client._pending_requests)

    async def test_send_failure_and_serialization_failure_clean_up(self):
        self.client._send_payload = AsyncMock(return_value=False)
        with self.assertRaises(AstandyConnectionError):
            await self.client.rpc_call(self.target)
        self.assertFalse(self.client._pending_requests)
        self.client._send_payload = AsyncMock(side_effect=RuntimeError("send failed"))
        with self.assertRaises(RuntimeError):
            await self.client.rpc_call(self.target)
        self.assertFalse(self.client._pending_requests)

    async def test_disconnect_fails_waiter_promptly(self):
        sent = asyncio.Event()
        async def send(_):
            sent.set()
            return True
        self.client._send_payload = send
        task = asyncio.create_task(self.client.rpc_call(self.target, timeout=10))
        await sent.wait()
        await self.client._disconnect()
        with self.assertRaises(AstandyConnectionError) as caught:
            await asyncio.wait_for(task, timeout=0.5)
        self.assertEqual(caught.exception.service, self.target.service)
        self.assertFalse(self.client._pending_requests)

    async def test_cancellation_cleans_up(self):
        sent = asyncio.Event()
        async def send(_):
            sent.set()
            return True
        self.client._send_payload = send
        task = asyncio.create_task(self.client.rpc_call(self.target))
        await sent.wait()
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertFalse(self.client._pending_requests)

    async def test_generated_method_propagates_server_error(self):
        from Astandy.generated import raw
        from Astandy.generated.protos.player_message_pb2 import GetPlayerRequest
        async def send(_):
            return await self.respond(401)
        self.client._send_payload = send
        with self.assertRaises(AstandyRPCException) as caught:
            await raw.PlayerRemoteService.getCurrentPlayer(self.client, GetPlayerRequest())
        self.assertEqual(caught.exception.code, 401)
        self.assertEqual(caught.exception.service, "PlayerRemoteService")
        self.assertFalse(self.client._pending_requests)

    async def test_transport_exception_is_chained(self):
        self.client._send_payload = AsyncMock(side_effect=OSError("socket failed"))
        with self.assertRaises(AstandyConnectionError) as caught:
            await self.client.rpc_call(self.target)
        self.assertIsInstance(caught.exception.__cause__, OSError)
        self.assertFalse(self.client._pending_requests)

    async def test_read_loop_failure_fails_pending_request(self):
        sent = asyncio.Event()
        async def send(_):
            sent.set()
            return True
        self.client._send_payload = send
        task = asyncio.create_task(self.client.rpc_call(self.target))
        await sent.wait()
        self.client._running = True
        self.client._read_header = AsyncMock(side_effect=OSError("read failed"))
        with self.assertRaises(OSError):
            await self.client._read_loop()
        with self.assertRaises(AstandyConnectionError):
            await task
        self.assertFalse(self.client._pending_requests)

    def test_parser_unknown_error_and_empty_response(self):
        response = Response()
        response.exception.code = 123456
        with self.assertRaises(AstandyRPCException) as caught:
            Parser.parse_empty_rpc_response(response)
        self.assertEqual(caught.exception.description, "Unknown RPC error.")
        self.assertEqual(caught.exception.code, 123456)
        self.assertIsNone(Parser.parse_empty_rpc_response(Response()))


if __name__ == "__main__":
    unittest.main()
