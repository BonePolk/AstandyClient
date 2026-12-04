import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from aiohttp import web

from Astandy import SomniaClient, StandClient


class SomniaTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.requests = []

        async def handler(request):
            self.assertEqual(request.headers.get("Authorization"), "Bearer smn_test")
            self.assertNotIn("Cookie", request.headers)
            payload = await request.json() if request.method == "POST" else None
            self.requests.append((request.path, payload))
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
