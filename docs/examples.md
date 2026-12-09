# Examples

Run `python -m pip install -e .` from the project folder. Before you run these examples, set `ASTANDY_HANDSHAKE` to your handshake token. These examples connect to the game server. See [client settings](reference.md) to use a proxy.

For automatic login, see the full [SomniaClient example](somnia.md).

**StandClient limit:** `start()` currently skips the account handshake. These examples show how to call methods. Calls that need a logged-in account may fail. See [connection limits](migration.md#connection-limitations).

## Call a method

Generated methods use `client.rpc_call` to send requests. They return a protobuf response with fields you can read.

```python
import asyncio
import os

from Astandy import StandClient
from Astandy.generated.protos import matches_message_pb2


client = StandClient(os.environ["ASTANDY_HANDSHAKE"])


async def main():
    try:
        await client.start()
        request = matches_message_pb2.GetPlayerMatchesRequest()
        response = await client.raw.MatchesRemoteService.getPlayerMatches(client, request)
        client.logger.info("matches: %s", response)
    finally:
        await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
```

## Send a request with rpc_call

Use this form to build an `RpcTarget`, send it, and read the response yourself.

```python
from Astandy.generated.protos import matches_message_pb2

request = matches_message_pb2.GetPlayerMatchesRequest()
target = client.raw.MatchesRemoteService.getPlayerMatchesRequest(request)
raw_response = await client.rpc_call(target)
response = client.raw.MatchesRemoteService.getPlayerMatchesResponse(raw_response)
```

## Event listener

Use an event decorator on `StandClient` to add a handler.

```python
import asyncio
import os

from Astandy import StandClient
from Astandy.generated.events import AchievementsRemoteEventListenerOnAchievementsUpdatedEventUpdate


client = StandClient(os.environ["ASTANDY_HANDSHAKE"])


@client.onAchievementsUpdatedEvent()
async def achievements_updated(
    client: StandClient,
    update: AchievementsRemoteEventListenerOnAchievementsUpdatedEventUpdate,
):
    client.logger.info("achievements updated: %s", update.data)


async def main():
    try:
        await client.start()
        await client.idle()
    finally:
        await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
```

The client first finds an event by `(listener, event)`. If that fails, it tries the event code. Some events have code zero or share a code. Use the generated decorators to choose the right event.
