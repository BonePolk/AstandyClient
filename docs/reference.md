# Client configuration

Create a `StandClient` inside your async entry point. Register event handlers before calling `await client.start()`.

| Argument | Default | Meaning |
| --- | --- | --- |
| `handshake` | Required | Handshake token used to authenticate |
| `ping_timeout` | `15` | Maximum wait for a ping response, in seconds |
| `alias_name` | Class name | Name used by the client logger |
| `reconnect_enable` | `True` | Enable reconnection after disconnects |
| `max_retry_count` | `3` | Connection attempt limit enforced by the client |
| `host`, `port` | `None` | SOCKS5 proxy address and port |
| `username`, `password` | `None` | Optional SOCKS5 credentials |

`host` and `port` configure the proxy, not the game server. The game endpoint is defined by `StandClient.SERVER_HOST` and `StandClient.SERVER_PORT`.

```python
client = StandClient(
    handshake,
    alias_name="example",
    host="127.0.0.1",
    port=1080,
    reconnect_enable=True,
    max_retry_count=3,
)
```

For automatic authorization through Somnia, use [SomniaClient](somnia.md).

## Lifecycle

- `await client.start()` starts the connection and waits for the internal initialization flag or a connection task failure. The account-handshake call is currently skipped; see [connection limitations](migration.md#connection-limitations).
- `await client.idle()` waits while the client is running; it does not block the event loop.
- `await client.stop()` requests shutdown. Place it in `finally` around your client work.
- `await client.me()` returns the current player's `GetPlayerResponse`.

See [examples](examples.md) for complete programs and [errors](error.md) for failure handling.

## Logging

Importing `Astandy` configures Python logging with console and file handlers. Log files are written to `astandy_logs/` relative to the working directory. Existing `.log` files are renamed to `.log.old`, and only the five newest old logs are retained. The working directory must be writable.

## Python reference

::: Astandy.client.StandClient
