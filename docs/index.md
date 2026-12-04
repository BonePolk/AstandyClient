# Astandy 0.4

An asynchronous Python client for SO2 game services, with generated protobuf RPC methods, event handlers, and SOCKS5 proxy support.

## Find what you need

| Task | Read |
| --- | --- |
| Upgrade an existing 0.3 integration | [Migration to 0.4](migration.md) |
| Authorize a saved Somnia account | [SomniaClient](somnia.md) |
| Connect and call a service | [Examples](examples.md) |
| Find a method, RPC code, or old alias | [Service and method index](raw.md) |
| Find event payloads and listeners | [Event reference](events-reference.md) |
| Configure proxies, retries, or logging | [Client configuration](reference.md) |
| Investigate failed calls or look up an RPC error code | [Errors and code reference](error.md) |
| Regenerate the API | [Dumper workflow](generation.md) |

**StandClient:** version 0.4 currently skips the account-handshake call during initialization. Read the [connection limitations](migration.md#connection-limitations); completion of `StandClient.start()` does not prove account authentication. [SomniaClient](somnia.md) completes handshake and data4 authorization during startup.

## Installation

Use Python 3.10 or newer. From a checkout of this repository:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## Using the reference

Search by method name (for example `getCurrentPlayer`), a legacy alias (`getPlayer2`). The service index lists RPC codes and aliases. Each service has its own page with request/response types and call examples; the sidebar provides links to individual methods.

Generated calls take the client explicitly: `await client.raw.Service.method(client, request)`. Short snippets assume an async function and a connected client; field values must match the server operation.
