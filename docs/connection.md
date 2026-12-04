# helloV2 and connection initialization

The protocol method is spelled **`helloV2`** (not `hellV2`). In 0.4 it is sent by the handwritten `client.hello()` method. It is not exposed as `client.raw.HelloRemoteService.helloV2`.

## Which hello is which?

| Python entry point | Wire method | RPC code | Request | Result |
| --- | --- | --- | --- | --- |
| `await client.hello()` | `HelloRemoteService.helloV2` | `2` | `HelloRequestV2` | Logs the raw response and returns `True` |
| `await client.raw.HelloRemoteService.hello(client, request)` | `HelloRemoteService.hello` | `1` | `HelloRequest` | Parsed `HelloResponse` |

The generated legacy `hello` is retained separately. Calling it is not equivalent to the client's current initialization path.

## helloV2 request and response

Messages live in `Astandy.generated.protos.hello_message_pb2`.

| Message | Field | Type | Current client behavior |
| --- | --- | --- | --- |
| `HelloRequestV2` | `sdkVersion` | `str` | Sends the hardcoded value `"0.27.1"` |
| `HelloResponseV2` | `uniqueValue` | `str` | Schema exists, but `client.hello()` does not parse or return it |

The SDK version is a protocol value in the implementation, not the Astandy package version (`0.4`). The target uses `secure=False`.

For readers inspecting the implementation, its target construction is equivalent to:

```python
from Astandy.generated.protos import hello_message_pb2
from Astandy.types.rpc_target import RpcTarget

request = hello_message_pb2.HelloRequestV2(sdkVersion="0.27.1")
target = RpcTarget(
    2,
    "HelloRemoteService",
    "helloV2",
    request.SerializeToString(),
    secure=False,
)
```

This snippet only constructs a target. Normal startup sends the greeting automatically; it is not an instruction to send a second greeting after `start()`.

## What start currently does

1. Starts the connection loop and opens the transport.
2. Calls `client.hello()` during `_initialize()`.
3. Starts the ping loop and sets the internal `_authenticated` flag.
4. Dispatches the connected update.

**Account authentication is currently skipped:** `await self.handshake(self._handshake)` is commented out in `_initialize()`. The constructor's token is stored but is not sent by this path. Treat `start()` as completion of the implemented initialization sequence, not proof of account authentication.

Also, `hello()` returns `True` without parsing the hello response, and the RPC timeout path can return an empty response. This return value alone does not validate the greeting. See [error handling](error.md).

## Updating 0.3 integrations

Code that overrides `hello()`, uses the old RSA/AES exchange, or calls the generated raw greeting directly needs review. The [0.3 → 0.4 migration guide](migration.md) explains the changes. This page documents current behavior; it does not claim that authentication or encryption is complete.
