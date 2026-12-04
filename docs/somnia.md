# SomniaClient

`SomniaClient` authorizes saved Somnia accounts and opens the Warden integrity session before `start()` completes and `OnConnect` handlers run. An active Somnia subscription is required for handshake and device execution.

## Connect

```python
import asyncio
import os

from Astandy import SomniaClient


async def main():
    client = SomniaClient(os.environ["SOMNIA_API_KEY"])
    try:
        await client.start("user@gmail.com")
        profile = await client.me()
        client.logger.info(f'Player: {profile}')
    finally:
        await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
```

Set `SOMNIA_API_KEY` to your `smn_...` key. Authentication uses only `Authorization: Bearer ...`; cookies are disabled.

## Select an account

`start` accepts an email string or no argument. A dictionary is not accepted.

```python
accounts = await client.get_accounts()  # dict: email -> account fields
print(accounts)
await client.start("user@gmail.com")
```

Each `get_accounts()` call fetches a fresh dictionary and replaces `client.accounts`. Without an email, `await client.start()` always fetches accounts and chooses one randomly. If no accounts exist it raises `ValueError`. Automatic reconnects retain the chosen email and obtain a fresh handshake.

## Configuration

| Argument | Default | Meaning |
| --- | --- | --- |
| `key` | Required | Somnia API key |
| `base_url` | `https://somnia.pro/api/v1` | API URL including the version prefix |
| `api_timeout` | `45.0` | HTTP timeout in seconds |

Other connection options, such as `ping_timeout`, `alias_name`, `reconnect_enable`, and `max_retry_count`, are forwarded to `StandClient`.

The handshake response controls the game connection's proxy. A `socks5://host:port` or `socks5://login:password@host:port` URL populates `proxy_host`, `proxy_port`, `proxy_username`, and `proxy_password`. Credentials are URL-decoded. Missing or empty proxy addresses and `(SOMNIA PROXY)` clear these settings and use a direct connection. Old proxy settings are cleared on every connection. Do not pass a proxy override to the constructor.

## API helpers and lifecycle

- `await client.somnia_me()` checks the API key and subscription.
- `await client.somnia_accounts()` returns the API account list.
- `await client.get_accounts()` refreshes the dictionary indexed by email.
- `await client.me()` requests the game player profile.
- `await client.idle()` keeps the client running; `await client.stop()` stops it.

Register `@client.OnConnect()` handlers before `start()`. The session setup hook runs handshake, retrieves the Warden token and data4 challenge, submits `/device/run`, forwards its result to Warden, and requests the profile. HTTP errors, including 403 and 422, fail the connection attempt and follow the connection retry limit.

## Python reference

::: Astandy.somnia.SomniaClient
