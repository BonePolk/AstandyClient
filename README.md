# Astandy

An asynchronous Python client for SO2 game services. Astandy provides connection management, SOCKS5 proxy support, generated protobuf RPC methods, and event handlers.

📚 **Documentation: [Read the Docs](https://astandyclient.readthedocs.io/en/latest/)**

## Installation

Python 3.10 or newer is required. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

The package declares its runtime dependencies in `pyproject.toml`, including `protobuf<7.0.0`. The metadata extraction and API generation toolchain is only needed when regenerating the API.

## Upgrading from 0.3

See [Migration to 0.4](docs/migration.md) and [helloV2 / connection initialization](docs/connection.md). The current initialization path skips account authentication; a successful `start()` does not establish an authenticated account session.

## Quick start

Supply an existing handshake token through `ASTANDY_HANDSHAKE` in your environment. Token acquisition is outside this example.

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

`start()`, `idle()`, and `stop()` are asynchronous. Use `idle()` when keeping a client alive to receive events. Importing Astandy configures logging and creates `astandy_logs/` in the current working directory.

## Generated services

After starting a client, call generated methods through `client.raw`. Pass the client explicitly as the first argument:

```python
from Astandy.generated.protos import player_message_pb2

request = player_message_pb2.GetPlayerRequest()
response = await client.raw.PlayerRemoteService.getCurrentPlayer(client, request)
```

For direct access to an `RpcTarget` and response parsing:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

These snippets belong inside an async function with a started client. See [examples](docs/examples.md), [client configuration](docs/reference.md), and the [generated API reference](docs/raw.md).

## Repository layout

| Path | Purpose |
| --- | --- |
| `Astandy/` | Client, transport, services, and event dispatch |
| `Astandy/generated/` | Runtime API metadata, service wrappers, events, and protobuf modules |
| `Dumper/` | Metadata extraction and runtime generation tools |
| `Dumper/assets/` | Local input DLLs and IL2CPP dumps |
| `Dumper/dump/` | Extracted metadata, protobuf schemas, descriptors, and validation reports |
| `Dumper/staging/` | Candidate runtime and installation snapshot |
| `Dumper/.archive/` | Local compressed copies of previous generated output and backups |
| `docs/` | MkDocs sources; `raw.md` is generated |
| `tests/` | Existing tests, some requiring configuration and a server connection |

## Development

Follow the [generation guide](docs/generation.md) to refresh metadata or build a candidate runtime. The current generator reads `Dumper/dump/`; the old commands writing metadata directly into `Dumper/` do not update its inputs.

For local documentation:

```bash
python -m pip install mkdocs 'mkdocstrings[python]'
python -m mkdocs serve
```

`docs/raw.md` is generated automatically from the versioned runtime metadata when MkDocs builds or serves the documentation. Both `docs/raw.md` and the built `site/` are ignored by Git.

Build to a temporary directory:

```bash
python -m mkdocs build --strict --site-dir /tmp/astandy-docs
```

Generated runtime modules are part of the Python package. Distribute all `Astandy` subpackages, including `Astandy.generated.protos`.
