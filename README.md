# Astandy

An async Python client for Standoff 2, updated for game version **1.2.0f1**. Call game methods, receive events, and use SOCKS5 proxies.

[Documentation](https://astandyclient.readthedocs.io/en/latest/) · [Telegram channel](https://t.me/astandy_api)

- Open source
- Async
- Full 1.2.0f1 support
- Method dumper

Use [SomniaClient](https://astandyclient.readthedocs.io/en/latest/somnia/) for full access to the game API. It handles the handshake and Warden checks to avoid bans caused by missing checks.

The included [Dumper](https://astandyclient.readthedocs.io/en/latest/generation/) lets you dump new methods and generate the client API after game updates.

## Quick start

You need Python 3.10 or newer.

```bash
python -m pip install --upgrade astandy
```

Save either example as `main.py` and run `python main.py`.

### StandClient

Pass your account's handshake token to `StandClient`. See [connection limitations](https://astandyclient.readthedocs.io/en/latest/migration/#connection-limitations) before connecting.

```python
import asyncio
from Astandy import StandClient


async def main():
    client = StandClient("your_handshake_here")
    try:
        await client.start()
        print(await client.me())
    finally:
        await client.stop()


asyncio.run(main())
```

### SomniaClient

Get an API key at [somnia.pro](https://somnia.pro/), activate your subscription, and save your game account there. Replace the key and email below.

```python
import asyncio
from Astandy import SomniaClient


async def main():
    client = SomniaClient("smn_your_key_here")
    try:
        await client.start("user@gmail.com")
        print(await client.me())
    finally:
        await client.stop()


asyncio.run(main())
```

See the [documentation](https://astandyclient.readthedocs.io/en/latest/) for methods, events, examples, and setup details.

## Sponsors

Thanks to [Somnia](https://somnia.pro/) for supporting the project.
