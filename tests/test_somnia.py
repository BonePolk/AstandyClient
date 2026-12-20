import asyncio
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

from aiohttp import web

from Astandy import SomniaClient, StandClient
from Astandy.errors import AstandyConnectionError, SomniaAPIError


class SomniaTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.requests = []
        self.response_overrides = {}

        async def handler(request):
            self.assertEqual(request.headers.get("Authorization"), "Bearer smn_test")
            self.assertNotIn("Cookie", request.headers)
            payload = await request.json() if request.method == "POST" else None
            self.requests.append((request.path, payload))
            if request.path in self.response_overrides:
                override = self.response_overrides[request.path]
                if callable(override):
                    result = override(request)
                    return await result if asyncio.iscoroutine(result) else result
                return override
            responses = {
                "/api/v1/handshake": {"handshake": "ticket", "proxy": "(SOMNIA PROXY)"},
                "/api/v1/device/run": {"result": "answer"},
                "/api/v1/me": {"subscription_active": True},
                "/api/v1/accounts": {"accounts": [{"email": "user@gmail.com"}]},
            }
            return web.json_response(responses[request.path])

        app = web.Application()
        app.router.add_route("*", "/api/v1/{tail:.*}", handler)
        self.runner = web.AppRunner(app)
        await self.runner.setup()
        site = web.TCPSite(self.runner, "127.0.0.1", 0)
        await site.start()
        port = site._server.sockets[0].getsockname()[1]
        self.client = SomniaClient("smn_test",
                                   base_url=f"http://127.0.0.1:{port}/api/v1")

        self.client.email = "user@gmail.com"

    async def asyncTearDown(self):
        await self.runner.cleanup()

    async def test_handshake_refresh_and_strict_payloads(self):
        with patch.object(StandClient, "_connect", new_callable=AsyncMock):
            await self.client._connect()
            await self.client._connect()
        self.assertEqual(self.requests, [
            ("/api/v1/handshake", {"email": "user@gmail.com"}),
            ("/api/v1/handshake", {"email": "user@gmail.com"}),
        ])
        self.assertEqual(self.client._handshake, "ticket")

    async def test_integrity_before_connected(self):
        calls = []

        async def handshake(ticket):
            calls.append("handshake")

        async def relay(client, request):
            method = request.payload["method"]
            calls.append(method)
            values = {b"token": {"token": "nonce"}, b"features": {"data4": "challenge"}}
            if method == b"feature":
                self.assertEqual(request.payload["data"], b"answer")
            return SimpleNamespace(values=SimpleNamespace(items=values.get(method, {})))

        self.client.handshake = handshake
        self.client.me = AsyncMock()
        self.client.raw = SimpleNamespace(RelayRemoteService=SimpleNamespace(execute=relay))
        await self.client._before_connected()
        self.assertEqual(calls, ["handshake", b"token", b"features", b"feature"])
        self.assertEqual(self.requests, [("/api/v1/device/run", {
            "email": "user@gmail.com", "req": "challenge", "nonce": "nonce",
        })])
        self.client.me.assert_awaited_once()
        self.assertFalse(self.client._authenticated.is_set())

    async def test_missing_token_stops_flow(self):
        self.client.handshake = AsyncMock()
        self.client._warden = AsyncMock(return_value=SimpleNamespace(values=SimpleNamespace(items={})))
        with self.assertRaisesRegex(RuntimeError, "session token"):
            await self.client._before_connected()
        self.assertEqual(self.requests, [])

    async def test_account_helpers(self):
        self.assertTrue((await self.client.somnia_me())["subscription_active"])
        self.assertEqual(await self.client.somnia_accounts(), [{"email": "user@gmail.com"}])

    async def test_initialization_waits_for_hook(self):
        order = []

        async def setup():
            self.assertFalse(self.client._authenticated.is_set())
            order.append("setup")

        async def connected(update):
            self.assertTrue(self.client._authenticated.is_set())
            order.append("connected")

        self.client.hello = AsyncMock()
        self.client._before_connected = setup
        self.client._ping_loop = AsyncMock()
        self.client._dp.call_listeners = connected
        await self.client._initialize()
        self.assertEqual(order, ["setup", "connected"])

    async def test_select_email_and_refresh(self):
        accounts = await self.client.get_accounts()
        self.assertEqual(accounts, {"user@gmail.com": {"email": "user@gmail.com"}})
        self.client.accounts["stale@example.com"] = {"email": "stale@example.com"}
        self.assertNotIn("stale@example.com", await self.client.get_accounts())
        with patch.object(StandClient, "start", new_callable=AsyncMock) as start:
            await self.client.start("user@gmail.com")
            start.assert_awaited_once()
        self.assertEqual(self.client.email, "user@gmail.com")

    async def test_start_without_email_refreshes_accounts(self):
        client = SomniaClient("smn_test", base_url=self.client.base_url)
        with patch.object(StandClient, "start", new_callable=AsyncMock):
            await client.start()
            await client.start()
        self.assertEqual(client.email, "user@gmail.com")
        self.assertEqual(len(self.requests), 2)

    async def test_start_rejects_account_dict(self):
        with self.assertRaisesRegex(ValueError, "non-empty string"):
            await self.client.start({"email": "user@gmail.com"})

    async def test_empty_accounts_and_running_client(self):
        self.client.somnia_accounts = AsyncMock(return_value=[])
        with self.assertRaisesRegex(ValueError, "no saved accounts"):
            await self.client.start()
        self.client._running = True
        with self.assertRaisesRegex(RuntimeError, "already started"):
            await self.client.start("other@example.com")
        self.assertEqual(self.client.email, "user@gmail.com")

    async def test_returned_proxy_is_used_by_transport(self):
        response = {"handshake": "ticket", "proxy": "socks5://user%40mail:p%3Aa%40ss@127.0.0.1:1080"}
        self.client._api_request = AsyncMock(return_value=response)
        with patch.object(StandClient, "_connect", new_callable=AsyncMock) as connect:
            await self.client._connect()
            connect.assert_awaited_once()
        self.assertEqual(self.client.proxy_host, "127.0.0.1")
        self.assertEqual(self.client.proxy_port, 1080)
        self.assertEqual(self.client.proxy_username, "user@mail")
        self.assertEqual(self.client.proxy_password, "p:a@ss")

        for proxy in ("socks5://127.0.0.2:1081", "(SOMNIA PROXY)", None, ""):
            with self.subTest(proxy=proxy):
                response["proxy"] = proxy
                with patch.object(StandClient, "_connect", new_callable=AsyncMock):
                    await self.client._connect()
                self.assertIsNone(self.client.proxy_username)
                self.assertIsNone(self.client.proxy_password)
                self.assertEqual(self.client.proxy_host, "127.0.0.2" if proxy and proxy.startswith("socks5://") else None)
                self.assertEqual(self.client.proxy_port, 1081 if proxy and proxy.startswith("socks5://") else None)

    async def test_invalid_proxy_does_not_connect(self):
        for proxy in ("http://127.0.0.1:1080", "socks5://127.0.0.1", "socks5://127.0.0.1:99999"):
            with self.subTest(proxy=proxy):
                self.client._api_request = AsyncMock(return_value={"handshake": "ticket", "proxy": proxy})
                with patch.object(StandClient, "_connect", new_callable=AsyncMock) as connect:
                    with self.assertRaises(ValueError):
                        await self.client._connect()
                    connect.assert_not_awaited()

    @staticmethod
    def _fake_transport():
        closed = asyncio.Event()
        writer = MagicMock()
        writer.close = MagicMock(side_effect=closed.set)
        writer.wait_closed = AsyncMock()

        async def readexactly(size):
            await closed.wait()
            raise asyncio.IncompleteReadError(b"", size)

        reader = MagicMock()
        reader.readexactly = readexactly
        return reader, writer

    async def test_api_error_details_and_types(self):
        self.response_overrides["/api/v1/me"] = web.json_response(
            {"detail": "subscription expired"}, status=403
        )
        with self.assertRaises(SomniaAPIError) as caught:
            await self.client.somnia_me()
        self.assertIsInstance(caught.exception, RuntimeError)
        self.assertEqual(caught.exception.status, 403)
        self.assertEqual(caught.exception.path, "/me")
        self.assertEqual(caught.exception.detail, "subscription expired")
        self.assertIn("subscription expired", str(caught.exception))
        self.assertFalse(self.client._stopped)

        self.response_overrides["/api/v1/me"] = web.Response(status=302, headers={"Location": "https://example.com"})
        with self.assertRaises(SomniaAPIError) as caught:
            await self.client.somnia_me()
        self.assertEqual(caught.exception.status, 302)

        self.response_overrides["/api/v1/me"] = web.Response(text="not json", content_type="application/json")
        with self.assertRaises(SomniaAPIError):
            await self.client.somnia_me()

        self.response_overrides["/api/v1/me"] = web.json_response(["not", "dict"])
        with self.assertRaises(SomniaAPIError):
            await self.client.somnia_me()

        self.response_overrides["/api/v1/me"] = web.Response(text="gateway down", status=502)
        with self.assertRaises(SomniaAPIError) as caught:
            await self.client.somnia_me()
        self.assertEqual(caught.exception.status, 502)
        self.assertEqual(caught.exception.detail, "gateway down")

        async def slow(request):
            await asyncio.sleep(0.2)
            return web.json_response({"subscription_active": True})

        self.client.api_timeout = 0.05
        self.response_overrides["/api/v1/me"] = slow
        with self.assertRaises(SomniaAPIError) as caught:
            await self.client.somnia_me()
        self.assertIn("timed out", str(caught.exception))

        dead_client = SomniaClient("smn_test", base_url="http://127.0.0.1:1/api/v1", api_timeout=1.0)
        with self.assertRaises(SomniaAPIError):
            await dead_client.somnia_me()

    async def test_handshake_api_error_closes_and_raises_after_retries(self):
        self.response_overrides["/api/v1/handshake"] = lambda _: web.json_response(
            {"error": "invalid key"}, status=401
        )
        client = SomniaClient(
            "smn_test",
            base_url=self.client.base_url,
            reconnect_enable=True,
            max_retry_count=3,
        )
        with patch.object(StandClient, "_connect", new_callable=AsyncMock) as connect:
            with self.assertRaises(SomniaAPIError) as caught:
                await client.start("user@gmail.com")
            connect.assert_not_awaited()
        self.assertEqual(caught.exception.status, 401)
        self.assertEqual(len(self.requests), 3)
        self.assertFalse(client._running)
        self.assertTrue(client._disconnected.is_set())
        self.assertFalse(client._connected.is_set())
        self.assertFalse(client._authenticated.is_set())

    async def test_data4_api_error_closes_each_attempt_and_raises_after_retries(self):
        self.response_overrides["/api/v1/device/run"] = lambda _: web.json_response(
            {"message": "data4 failed"}, status=500
        )
        client = SomniaClient(
            "smn_test",
            base_url=self.client.base_url,
            reconnect_enable=True,
            max_retry_count=3,
        )
        transports = [self._fake_transport() for _ in range(3)]
        client.hello = AsyncMock()
        client.handshake = AsyncMock()
        client.me = AsyncMock()
        client._warden = AsyncMock(side_effect=[
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge"})),
        ] * 3)
        pending = asyncio.get_running_loop().create_future()
        client._pending_requests["req-1"] = pending

        with patch("Astandy.client.asyncio.open_connection", new_callable=AsyncMock, side_effect=transports):
            with self.assertRaises(SomniaAPIError) as caught:
                await client.start("user@gmail.com")

        self.assertEqual(caught.exception.status, 500)
        self.assertEqual(caught.exception.path, "/device/run")
        self.assertEqual(caught.exception.detail, "data4 failed")
        self.assertEqual([path for path, _ in self.requests], [
            "/api/v1/handshake",
            "/api/v1/device/run",
        ] * 3)
        for _, writer in transports:
            writer.close.assert_called()
            writer.wait_closed.assert_awaited_once()
        self.assertIsNone(client._writer)
        self.assertIsNone(client._reader)
        self.assertIsNone(client._sock)
        self.assertFalse(client._running)
        self.assertTrue(client._disconnected.is_set())
        self.assertFalse(client._connected.is_set())
        self.assertFalse(client._authenticated.is_set())
        self.assertIsInstance(pending.exception(), AstandyConnectionError)
        client.me.assert_not_awaited()

    async def test_data4_error_retries_and_succeeds_on_next_attempt(self):
        attempts = {"count": 0}

        async def device_run(request):
            attempts["count"] += 1
            if attempts["count"] == 1:
                return web.json_response({"detail": "temporary"}, status=502)
            return web.json_response({"result": "answer"})

        self.response_overrides["/api/v1/device/run"] = device_run
        client = SomniaClient(
            "smn_test",
            base_url=self.client.base_url,
            reconnect_enable=True,
            max_retry_count=3,
        )
        reader1, writer1 = self._fake_transport()
        reader2, writer2 = self._fake_transport()
        client.hello = AsyncMock()
        client.handshake = AsyncMock()
        client.me = AsyncMock()
        client._ping_loop = AsyncMock()
        client._warden = AsyncMock(side_effect=[
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce1"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge1"})),
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce2"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge2"})),
            SimpleNamespace(values=SimpleNamespace(items={})),
        ])
        with patch(
            "Astandy.client.asyncio.open_connection",
            new_callable=AsyncMock,
            side_effect=[(reader1, writer1), (reader2, writer2)],
        ):
            await client.start("user@gmail.com")
            self.assertTrue(client._authenticated.is_set())
            self.assertTrue(client._running)
            writer1.close.assert_called()
            writer1.wait_closed.assert_awaited_once()
            self.assertEqual(client._connect_attempts_number, 0)
            await client.stop()
        writer2.close.assert_called()
        writer2.wait_closed.assert_awaited_once()
        self.assertEqual(sum(1 for path, _ in self.requests if path == "/api/v1/handshake"), 2)

    async def test_data4_missing_and_invalid_result_close_connection(self):
        cases = [
            (
                "missing data4",
                [
                    SimpleNamespace(values=SimpleNamespace(items={"token": "nonce"})),
                    SimpleNamespace(values=SimpleNamespace(items={})),
                ] * 2,
                None,
                RuntimeError,
                "data4 challenge",
            ),
            (
                "missing result",
                [
                    SimpleNamespace(values=SimpleNamespace(items={"token": "nonce"})),
                    SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge"})),
                ] * 2,
                lambda _: web.json_response({"ok": True}),
                SomniaAPIError,
                "result",
            ),
            (
                "warden feature error",
                [
                    SimpleNamespace(values=SimpleNamespace(items={"token": "nonce"})),
                    SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge"})),
                    RuntimeError("warden rejected data4"),
                ] * 2,
                lambda _: web.json_response({"result": "answer"}),
                RuntimeError,
                "warden rejected data4",
            ),
        ]
        for label, warden_effects, override, exc_type, pattern in cases:
            with self.subTest(label=label):
                self.requests.clear()
                if override is not None:
                    self.response_overrides["/api/v1/device/run"] = override
                else:
                    self.response_overrides.pop("/api/v1/device/run", None)
                client = SomniaClient(
                    "smn_test",
                    base_url=self.client.base_url,
                    reconnect_enable=True,
                    max_retry_count=2,
                )
                transports = [self._fake_transport() for _ in range(2)]
                client.hello = AsyncMock()
                client.handshake = AsyncMock()
                client.me = AsyncMock()
                client._warden = AsyncMock(side_effect=warden_effects)
                with patch("Astandy.client.asyncio.open_connection", new_callable=AsyncMock, side_effect=transports):
                    with self.assertRaisesRegex(exc_type, pattern):
                        await client.start("user@gmail.com")
                for _, writer in transports:
                    writer.close.assert_called()
                    writer.wait_closed.assert_awaited_once()
                self.assertFalse(client._running)
                self.assertTrue(client._disconnected.is_set())
                self.assertEqual(sum(1 for path, _ in self.requests if path == "/api/v1/handshake"), 2)

    async def test_api_error_while_connected_closes_connection_and_retries(self):
        client = SomniaClient(
            "smn_test",
            base_url=self.client.base_url,
            reconnect_enable=True,
            max_retry_count=2,
        )
        reader1, writer1 = self._fake_transport()
        reader2, writer2 = self._fake_transport()
        client.hello = AsyncMock()
        client.handshake = AsyncMock()
        client.me = AsyncMock()
        client._ping_loop = AsyncMock()
        client._warden = AsyncMock(side_effect=[
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge"})),
            SimpleNamespace(values=SimpleNamespace(items={})),
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce2"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge2"})),
            SimpleNamespace(values=SimpleNamespace(items={})),
        ])
        with patch(
            "Astandy.client.asyncio.open_connection",
            new_callable=AsyncMock,
            side_effect=[(reader1, writer1), (reader2, writer2)],
        ):
            await client.start("user@gmail.com")
            self.assertTrue(client._running)
            self.response_overrides["/api/v1/me"] = web.json_response({"detail": "banned"}, status=403)
            with self.assertRaises(SomniaAPIError):
                await client.somnia_me()
            await asyncio.sleep(0.05)
            writer1.close.assert_called()
            writer1.wait_closed.assert_awaited_once()
            self.assertTrue(client._running)
            self.assertEqual(sum(1 for path, _ in self.requests if path == "/api/v1/handshake"), 2)
            await client.stop()
        writer2.close.assert_called()
        writer2.wait_closed.assert_awaited_once()
        self.assertIsNone(client._writer)
        self.assertTrue(client._stopped)
        self.assertFalse(client._running)
        self.assertTrue(client._disconnected.is_set())

    async def test_restart_works_after_pre_connect_api_error(self):
        self.response_overrides["/api/v1/me"] = web.json_response({"detail": "temp"}, status=500)
        client = SomniaClient("smn_test", base_url=self.client.base_url)
        with self.assertRaises(SomniaAPIError):
            await client.somnia_me()
        self.assertFalse(client._stopped)
        with patch.object(StandClient, "start", new_callable=AsyncMock) as start:
            await client.start("user@gmail.com")
            start.assert_awaited_once()

    async def test_data4_error_during_reconnect_closes_and_raises_after_retries(self):
        client = SomniaClient(
            "smn_test",
            base_url=self.client.base_url,
            reconnect_enable=True,
            max_retry_count=2,
        )
        reader1, writer1 = self._fake_transport()
        reader2, writer2 = self._fake_transport()
        reader3, writer3 = self._fake_transport()
        client.hello = AsyncMock()
        client.handshake = AsyncMock()
        client.me = AsyncMock()
        client._ping_loop = AsyncMock()
        client._warden = AsyncMock(side_effect=[
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge"})),
            SimpleNamespace(values=SimpleNamespace(items={})),
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce2"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge2"})),
            SimpleNamespace(values=SimpleNamespace(items={"token": "nonce3"})),
            SimpleNamespace(values=SimpleNamespace(items={"data4": "challenge3"})),
        ])
        with patch(
            "Astandy.client.asyncio.open_connection",
            new_callable=AsyncMock,
            side_effect=[(reader1, writer1), (reader2, writer2), (reader3, writer3)],
        ):
            await client.start("user@gmail.com")
            self.response_overrides["/api/v1/device/run"] = lambda _: web.json_response(
                {"detail": "device error"}, status=422
            )
            client._running = False
            writer1.close()
            with self.assertRaises(SomniaAPIError) as caught:
                await client._run_task
        self.assertEqual(caught.exception.status, 422)
        writer2.close.assert_called()
        writer2.wait_closed.assert_awaited_once()
        writer3.close.assert_called()
        writer3.wait_closed.assert_awaited_once()
        self.assertFalse(client._running)
        self.assertTrue(client._disconnected.is_set())
        self.assertEqual(sum(1 for path, _ in self.requests if path == "/api/v1/handshake"), 3)
