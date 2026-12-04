# Migration to 0.4

This guide compares the 0.3 client with the current 0.4 implementation. Start with the connection changes before updating individual RPC calls.

## Connection limitations

**Current limitation:** `_initialize()` calls `hello()` but its `handshake(self._handshake)` call is commented out. It then sets the internal authenticated flag. Therefore, a successful `start()` does not establish that account authentication succeeded. The constructor still accepts a handshake token, but the normal initialization path currently does not send it. Payload encryption/decryption in `rpc_call()` is also commented out. Migrating method names does not resolve these limitations.

## Player profile and renamed methods

Prefer the current name when making raw calls:

```python
from Astandy.generated.protos import player_message_pb2

request = player_message_pb2.GetPlayerRequest()
# 0.3:
# response = await client.raw.PlayerRemoteService.getPlayer2(client, request)
# 0.4:
response = await client.raw.PlayerRemoteService.getCurrentPlayer(client, request)
```

The convenience call remains `await client.me()`. It now delegates to `getCurrentPlayer` and returns `GetPlayerResponse`.

Compatible old method names are retained as aliases only when the old and new signatures match unambiguously. Do not assume every old name survives. The [service index](raw.md) lists current methods, RPC codes, and available aliases.

## Low-level RPC

Use the request factory's `RpcTarget` directly; do not unpack it into `send_request`:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target, timeout=30)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

Run these snippets inside an async function with a connected client. Generated convenience calls also accept `timeout=`. RPC timeouts now raise `AstandyRPCTimeoutError` instead of returning an empty response; see [errors](error.md).

## Protobuf imports and events

Import messages from `Astandy.generated.protos`. Update removed or renamed request types using the per-service reference; old generated schemas are not a compatibility guarantee.

Register generated event decorators on the client before starting it. Event resolution uses `(listener, event)` first, then an unambiguous numeric code. Code `0` and shared codes cannot identify every event. See [event reference](events-reference.md) and [examples](examples.md).

## Development and packaging

- The tool directory is now `Dumper/`; update scripts that still use `Compiler/`.
- Keep `Astandy/generated/` in your package, including `.pyi` files and metadata JSON.
- Game inputs, extraction output, and staging under `Dumper/` are local ignored files.
- MkDocs generates the API pages from the library metadata; documentation builds do not need game dumps.
- Package and runtime version strings are both `0.4`.

See the [generation guide](generation.md) for the developer workflow.

## Earlier migrations

### From 0.2 to 0.3

Old code often looked like this:

```python
response = client.raw.PlayerRemoteService.getPlayer2Response(
    await client.send_request(
        *client.raw.PlayerRemoteService.getPlayer2Request(request)
    )
)
```

Use the current method name instead:

```python
response = await client.raw.PlayerRemoteService.getCurrentPlayer(client, request)
```

The low-level form is still available:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

Legacy aliases such as `getPlayer2` are generated only when the old and current signatures match unambiguously. Prefer current names from the [API reference](raw.md).

### From 0.1.3 to 0.2
 
Simply add await to client.start(), client.idle() and client.stop()
