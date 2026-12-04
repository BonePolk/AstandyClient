# Astandy

Astandy is an asynchronous Python client for SO2 game services. It combines connection management and SOCKS5 proxy support with generated protobuf RPC methods and event listeners.

## Start here

1. Install from the repository with Python 3.10 or newer: `python -m pip install -e .`.
2. Provide an existing handshake token in the `ASTANDY_HANDSHAKE` environment variable.
3. Follow the [examples](examples.md) to connect, call a service, and handle events.

The examples make real server requests and require a valid handshake token.

## Guides and references

- [Client configuration](reference.md): lifecycle, proxy settings, and logging.
- [Generated API](raw.md): service methods, request types, and event payloads.
- [Generation guide](generation.md): inputs, extraction, staging, and validation.
- [Migration](migration.md): updating older call sites.
- [Errors](error.md): connection and RPC failures.

Runtime code lives in `Astandy/generated/`. The `Dumper/` directory is a development toolchain and is not required for ordinary client use.
