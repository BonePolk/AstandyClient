# Examples

Install the package with `python -m pip install -e .` from the repository root. Set `ASTANDY_HANDSHAKE` to an existing handshake token before running these examples. They connect to the game server. See [client configuration](reference.md) for proxy settings.

For a complete automatic authorization example, see [SomniaClient](somnia.md).

**StandClient limitation:** startup currently skips the account-handshake call. These examples show API usage but do not guarantee that account-scoped calls will succeed. See [connection limitations](migration.md#connection-limitations).

## Calling a Generated Service

Generated service methods call `client.rpc_call` internally and return parsed protobuf responses.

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

## Low-Level RPC

Use this form when you need the generated `RpcTarget` directly.

```python
from Astandy.generated.protos import matches_message_pb2

request = matches_message_pb2.GetPlayerMatchesRequest()
target = client.raw.MatchesRemoteService.getPlayerMatchesRequest(request)
raw_response = await client.rpc_call(target)
response = client.raw.MatchesRemoteService.getPlayerMatchesResponse(raw_response)
```

## Event Listener

Generated event decorators are available on `StandClient` through the generated mixin.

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

Events are resolved by `(listener, event)` first, then by a numeric code when unambiguous. Codes can be zero or shared; prefer generated decorators over dispatching by code alone.
