# Update to 0.4

Use this guide to update code from 0.3 to 0.4. Read the connection limits first. Then update your method calls.

## Connection limitations

**Current limit:** `_initialize()` calls `hello()`, but the call to `handshake(self._handshake)` is commented out. It then marks the client as logged in. So `start()` can finish even when the account is not logged in. `StandClient` still takes a handshake token, but does not send it during normal setup.

The code that encrypts and decrypts data in `rpc_call()` is also commented out. Changing method names will not fix these problems.

## Player profile and method names

Use the new method name:

```python
from Astandy.generated.protos import player_message_pb2

request = player_message_pb2.GetPlayerRequest()
# 0.3:
# response = await client.raw.PlayerRemoteService.getPlayer2(client, request)
# 0.4:
response = await client.raw.PlayerRemoteService.getCurrentPlayer(client, request)
```

You can still use `await client.me()`. It calls `getCurrentPlayer` and returns `GetPlayerResponse`.

Some old names still work. An old name is kept only if its arguments and response match one new method. Check the [method list](raw.md) for new names, RPC codes, and old names that still work.

## Send a request with rpc_call

The request method now returns an `RpcTarget`. Pass it to `rpc_call()`:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target, timeout=30)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

Run this code in an async function after the client connects. Generated methods also take `timeout=`. If a request times out, it raises `AstandyRPCTimeoutError`. It no longer returns an empty response. See [errors](error.md).

## Protobuf imports and events

Import messages from `Astandy.generated.protos`. Check each service page for the current request types. Old message types may no longer work.

Add event handlers before starting the client. The client first finds events by `(listener, event)`, then tries the event code. Some codes are zero or shared by several events. Use the generated decorators. See [events](events-reference.md) and [examples](examples.md).

## Tools and package files

- Tools are now in `Dumper/`. Update scripts that still use `Compiler/`.
- Include `Astandy/generated/` in the package, with its `.pyi` and JSON files.
- Git ignores local game files, dump output, and test builds in `Dumper/`.
- MkDocs builds the API pages from files in the library. You do not need game dumps to build the docs.
- The package version and client version are both `0.4`.

See the [Dumper guide](generation.md) for the full steps.

## Older updates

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

You can also send the request yourself:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

Old names like `getPlayer2` work only when they match one new method. Use the new names from the [method list](raw.md).

### From 0.1.3 to 0.2
 
Add `await` before `client.start()`, `client.idle()`, and `client.stop()`.
