# SomniaClient

`SomniaClient` uses Somnia to bypass the latest game API restrictions. It logs in to a saved Somnia account and completes the Warden checks. It does this before `start()` finishes and `OnConnect` handlers run. You need an active Somnia subscription to get a handshake and run device checks.

## Get an API key

1. Go to [somnia.pro](https://somnia.pro/) and sign in or create an account.
2. Get an API key from Somnia. Your key starts with `smn_`.
3. Make sure your Somnia subscription is active and your game account is saved in Somnia.
4. Set `SOMNIA_API_KEY` before you run the example:

```bash
export SOMNIA_API_KEY="smn_your_key_here"
```

Replace `smn_your_key_here` with your real key. Keep it private. Do not put it in Git or share it.

The example reads this key with `os.environ["SOMNIA_API_KEY"]` and passes it to `SomniaClient`. Replace `user@gmail.com` with the email of your saved game account.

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

Set `SOMNIA_API_KEY` to your `smn_...` key. Requests use the `Authorization: Bearer ...` header. They do not use cookies.

## Choose an account

Pass an email string to `start()`, or leave it empty. Do not pass an account dictionary.

```python
accounts = await client.get_accounts()  # dict: email -> account fields
print(accounts)
await client.start("user@gmail.com")
```

`get_accounts()` loads the accounts again and replaces `client.accounts`. If you call `await client.start()` without an email, it loads the accounts and picks one at random. If there are no accounts, it raises `ValueError`. When the client reconnects, it keeps the same email and gets a new handshake.

## Settings

| Argument | Default | Meaning |
| --- | --- | --- |
| `key` | Required | Somnia API key |
| `base_url` | `https://somnia.pro/api/v1` | API address, with `/api/v1` |
| `api_timeout` | `45.0` | HTTP timeout in seconds |

You can also pass `StandClient` settings, such as `ping_timeout`, `alias_name`, `reconnect_enable`, and `max_retry_count`.

Somnia chooses the proxy for the game connection. The client reads a URL like `socks5://host:port` or `socks5://login:password@host:port` from the handshake response. It sets `proxy_host`, `proxy_port`, `proxy_username`, and `proxy_password`. It decodes URL escapes in the login and password.

If the proxy address is missing, empty, or `(SOMNIA PROXY)`, the client connects directly. It clears old proxy settings each time it connects. Do not pass your own proxy settings to `SomniaClient`.

## Other methods

- `await client.somnia_me()` checks the API key and subscription.
- `await client.somnia_accounts()` returns the saved accounts from Somnia.
- `await client.get_accounts()` loads accounts again and returns a dictionary with emails as keys.
- `await client.me()` gets your player profile from the game.
- `await client.idle()` keeps the client running; `await client.stop()` stops it.

Add `@client.OnConnect()` handlers before `start()`. During setup, the client gets a handshake, a Warden token, and a data4 challenge. It calls `/device/run`, sends the result to Warden, and gets the player profile. If an HTTP request fails, including with code 403 or 422, the connection attempt fails. The client retries up to the connection attempt limit.

## Python reference

::: Astandy.somnia.SomniaClient
