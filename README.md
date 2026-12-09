# Astandy

An async Python client for Standoff 2. Call game methods, get events, and use SOCKS5 proxies.

📚 **Documentation: [Read the Docs](https://astandyclient.readthedocs.io/en/latest/)**

## Installation

You need Python 3.10 or newer. Install with `python -m pip install --upgrade astandy`. To install from source, run these commands from the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

Required packages are listed in `pyproject.toml`, including `protobuf<7.0.0`. You only need the Dumper tools to update the generated API.

## Update from 0.3

See [Update to 0.4](docs/migration.md). `StandClient` sends your handshake token during setup, after `hello()`. Use [SomniaClient](docs/somnia.md) to bypass the latest game API restrictions through Somnia.

## Quick start

Set `ASTANDY_HANDSHAKE` to your handshake token before running this example. This example does not get a token for you.

```python
import asyncio
import os

from Astandy import StandClient


async def main():
    client = StandClient(os.environ["ASTANDY_HANDSHAKE"])
    try:
        await client.start()
        profile = await client.me()
        print(profile)
    finally:
        await client.stop()


if __name__ == "__main__":
    asyncio.run(main())
```

Use `await` with `start()`, `idle()`, and `stop()`. Call `idle()` to keep the client running and get events. When you import Astandy, it sets up logs and creates `astandy_logs/` in the folder where you run the program.

## Generated services

After the client connects, call methods through `client.raw`. Pass `client` as the first argument:

```python
from Astandy.generated.protos import player_message_pb2

request = player_message_pb2.GetPlayerRequest()
response = await client.raw.PlayerRemoteService.getCurrentPlayer(client, request)
```

To build and send an `RpcTarget` yourself:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

Run these examples in an async function after the client connects. See [examples](docs/examples.md), [client settings](docs/reference.md), and the [method list](docs/raw.md).

## Project folders

| Path | Purpose |
| --- | --- |
| `Astandy/` | Client, connection code, services, and events |
| `Astandy/generated/` | Generated methods, events, protobuf types, and API data |
| `Dumper/` | Tools to dump game data and generate API code |
| `Dumper/assets/` | Local input DLLs and IL2CPP dumps |
| `Dumper/dump/` | Dumped method data, protobuf types, and check results |
| `Dumper/staging/` | New API code for review and a record of files to install |
| `Dumper/.archive/` | Compressed old generated files and backups |
| `docs/` | Docs source files; `raw.md` is generated |
| `tests/` | Tests; some need settings and a server connection |

## Development

Use the [Dumper guide](docs/generation.md) to update game data and generate API code for review. The generator reads `Dumper/dump/`. Old commands that write JSON files straight into `Dumper/` do not update the data it uses.

For local documentation:

```bash
python -m pip install mkdocs -r docs/requirements.txt
python -m mkdocs serve
```

MkDocs creates the method and event pages from API files kept in Git. It does this when you build or serve the docs. Git ignores these generated pages and the built `site/` folder.

Build to a temporary directory:

```bash
python -m mkdocs build --strict --site-dir /tmp/astandy-docs
```

Include all `Astandy` subpackages when you build the Python package, including `Astandy.generated.protos`.

## SomniaClient

Use `SomniaClient` to bypass the latest game API restrictions through Somnia. Go to [somnia.pro](https://somnia.pro/), sign in, and get an API key. See the [API key guide](docs/somnia.md#get-an-api-key) and [full example](docs/somnia.md#connect).

`SomniaClient` gets a new handshake for a saved account each time it connects.
It uses `/device/run` to complete the Warden data4 checks. Then it calls `me()`.
After these steps, `start()` finishes and `OnConnect` handlers run.
The setup uses `_before_connected()` and waits for it to finish.
`SomniaClient` does not replace `_initialize()`.

```python
from Astandy import SomniaClient

client = SomniaClient(
    key=os.environ["SOMNIA_API_KEY"],
    base_url="https://somnia.pro/api/v1",  # default
)

@client.OnConnect()
async def connected(client, event):
    print("Somnia session ready")

# Inside an async function:
# accounts = await client.get_accounts()  # dict: email -> account
# await client.start("user@gmail.com")
# Or: await client.start()  # refresh accounts and choose randomly
# await client.idle()
# await client.stop()
```

API requests use `Authorization: Bearer smn_...`. If an HTTP request fails,
including with code 403 or 422, the connection attempt fails.
`somnia_me()` checks your API key and subscription. `somnia_accounts()` lists
saved accounts. The regular `me()` gets your player profile from the game.

The client sets the game proxy from the SOCKS5 URL returned by `/handshake`.
It decodes URL escapes in the login and password. If `proxy` is missing, empty,
or `(SOMNIA PROXY)`, it connects directly. It clears old proxy settings each
time it connects. The default API request timeout is 45 seconds.

`await client.get_accounts()` loads accounts again and replaces `client.accounts`.
It returns a dictionary with emails as keys. Pass an email string to `start(email)`.
If you call `start()` without an email, it loads accounts and picks one at random.
When the client reconnects, it keeps the same account. If there are no accounts,
it raises `ValueError`.
