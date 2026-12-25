import asyncio
import unittest
from unittest.mock import Mock

from Astandy.client import StandClient
from Astandy.errors import AstandyConnectionError
from Astandy.schemes.messages_pb2 import BinaryValue, Response, ServerMsg


def frame_packet(payload: bytes) -> bytes:
    return len(payload).to_bytes(4, byteorder="big") + payload


class LargePacketReadTests(unittest.IsolatedAsyncioTestCase):
    def _make_client(self, reader: asyncio.StreamReader) -> StandClient:
        client = object.__new__(StandClient)
        client._reader = reader
        client._writer = None
        client._sock = None
        client._running = True
        client._pending_requests = {}
        client._pending_ping = asyncio.Event()
        client._disconnected = asyncio.Event()
        client._authenticated = asyncio.Event()
        client._connected = asyncio.Event()
        client._logger = Mock()
        return client

    async def test_slow_large_packet_exceeding_one_second_and_following_packets(self):
        reader = asyncio.StreamReader(limit=64 * 1024)
        client = self._make_client(reader)

        large_payload = bytes(range(256)) * (8 * 1024)  # 2 MiB
        msg1 = ServerMsg(
            responses=[Response(id="large-1", data=[BinaryValue(one=large_payload)])]
        ).SerializeToString()
        msg2 = ServerMsg(
            responses=[Response(id="after-2", data=[BinaryValue(one=b"ok")])]
        ).SerializeToString()

        loop = asyncio.get_running_loop()
        fut1 = loop.create_future()
        fut2 = loop.create_future()
        client._pending_requests["large-1"] = fut1
        client._pending_requests["after-2"] = fut2

        framed = frame_packet(msg1) + frame_packet(b"\x01") + frame_packet(msg2)

        async def feed_slowly():
            # Split across ~1.25s (> old 1s timeout) in chunks smaller than the packet
            chunk_size = len(msg1) // 12
            offset = 0
            while offset < len(framed):
                end = min(offset + chunk_size, len(framed))
                reader.feed_data(framed[offset:end])
                offset = end
                if offset < len(framed):
                    await asyncio.sleep(0.11)
            reader.feed_eof()

        read_task = asyncio.create_task(client._read_loop())
        feeder_task = asyncio.create_task(feed_slowly())

        resp1 = await asyncio.wait_for(fut1, timeout=5.0)
        resp2 = await asyncio.wait_for(fut2, timeout=5.0)
        await asyncio.wait_for(feeder_task, timeout=5.0)
        await asyncio.wait_for(read_task, timeout=5.0)

        self.assertEqual(resp1.data[0].one, large_payload)
        self.assertEqual(resp2.data[0].one, b"ok")
        self.assertTrue(client._pending_ping.is_set())

    async def test_fragmented_header_across_poll_intervals(self):
        reader = asyncio.StreamReader()
        client = self._make_client(reader)

        payload = ServerMsg(
            responses=[Response(id="frag-1", data=[BinaryValue(one=b"hello")])]
        ).SerializeToString()
        framed = frame_packet(payload)

        fut = asyncio.get_running_loop().create_future()
        client._pending_requests["frag-1"] = fut

        async def feed_fragmented():
            reader.feed_data(framed[:2])
            await asyncio.sleep(0.25)  # Exceeds READ_POLL_INTERVAL (0.1s)
            reader.feed_data(framed[2:4])
            await asyncio.sleep(0.15)
            reader.feed_data(framed[4:])
            reader.feed_eof()

        read_task = asyncio.create_task(client._read_loop())
        feeder_task = asyncio.create_task(feed_fragmented())

        resp = await asyncio.wait_for(fut, timeout=3.0)
        await asyncio.wait_for(feeder_task, timeout=3.0)
        await asyncio.wait_for(read_task, timeout=3.0)

        self.assertEqual(resp.data[0].one, b"hello")

    async def test_stop_exits_promptly_while_waiting_mid_packet(self):
        reader = asyncio.StreamReader()
        client = self._make_client(reader)

        # Send header claiming 1 MiB, then only 100 bytes
        reader.feed_data((1024 * 1024).to_bytes(4, byteorder="big") + b"x" * 100)
        read_task = asyncio.create_task(client._read_loop())
        await asyncio.sleep(0.05)

        client._running = False
        await asyncio.wait_for(read_task, timeout=1.0)
        self.assertFalse(client._running)

    async def test_eof_mid_large_packet_fails_pending_requests(self):
        reader = asyncio.StreamReader()
        client = self._make_client(reader)

        fut = asyncio.get_running_loop().create_future()
        client._pending_requests["req-eof"] = fut

        reader.feed_data((1024 * 1024).to_bytes(4, byteorder="big") + b"partial")
        reader.feed_eof()

        await asyncio.wait_for(client._read_loop(), timeout=1.0)
        self.assertFalse(client._running)
        self.assertIsInstance(fut.exception(), AstandyConnectionError)


if __name__ == "__main__":
    unittest.main()
