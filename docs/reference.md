# Client settings

Create a `StandClient` in your async function. Add event handlers before `await client.start()`.

| Argument | Default | Meaning |
| --- | --- | --- |
| `handshake` | Required | Handshake token for login |
| `ping_timeout` | `15` | How long to wait for a ping reply, in seconds |
| `alias_name` | Class name | Name shown in logs |
| `reconnect_enable` | `True` | Connect again if the connection closes |
| `max_retry_count` | `3` | Maximum number of connection attempts |
| `host`, `port` | `None` | SOCKS5 proxy address and port |
| `username`, `password` | `None` | SOCKS5 login and password, if needed |

Set `host` and `port` to your proxy address. The game server address is set in `StandClient.SERVER_HOST` and `StandClient.SERVER_PORT`.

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

For automatic login with Somnia, use [SomniaClient](somnia.md).

## Start and stop

- `await client.start()` connects and waits for setup to finish or fail. `StandClient` currently skips the account handshake. See [connection limits](migration.md#connection-limitations).
- `await client.idle()` keeps the client running so it can get events. Other async tasks can still run.
- `await client.stop()` stops the client. Put it in a `finally` block.
- `await client.me()` returns your player profile as `GetPlayerResponse`.

See [examples](examples.md) for full programs. See [errors](error.md) to handle errors.

## Logging

When you import `Astandy`, it sets up logs in the console and in files. Files go in `astandy_logs/` under the folder where you run the program. Old `.log` files become `.log.old`. Only the five newest old logs are kept. The client needs write access to this folder.

## Python reference

::: Astandy.client.StandClient
