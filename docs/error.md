# Connection and RPC errors

`await client.start()` can raise `ConnectionError` when the connection attempt limit is reached. Check the handshake token, network access, and any SOCKS5 settings. See [client configuration](reference.md) for retry parameters.

`client.rpc_call()` raises `ConnectionError` if sending the request fails. Its response timeout defaults to 15 seconds and is separate from `ping_timeout`:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target, timeout=30)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

Use this snippet inside an async function with a started client and a `GetPlayerRequest`. Currently, an RPC timeout is logged and returns an empty `Response`; it does not propagate `asyncio.TimeoutError`. Do not treat an empty response as confirmation that a server operation succeeded.

Server-reported exceptions are represented by `Astandy.errors.AstandyRPCException` during response parsing. Inspect the exception payload and client logs for details. Whether an error reaches your call site depends on the response-processing path.

The existing project notes identify code `405` as an encryption error. The current metadata extractor cannot infer encryption flags, and `rpc_call()` currently has payload encryption/decryption disabled. Regenerating metadata alone does not resolve encryption failures.
