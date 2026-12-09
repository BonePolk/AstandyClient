# Astandy

An asynchronous Python client for SO2 game services, with generated protobuf RPC methods, event handlers, and SOCKS5 proxy support.

Last update at 1.1.0 standoff 2

## Find what you need

| Task | Read |
| --- | --- |
| Upgrade an existing 0.3 integration | [Migration to 0.4](migration.md) |
| Client config reference | [Client configuration](reference.md) |
| New Somnia integration | [SomniaClient](somnia.md) |
| Connect and call a service | [Examples](examples.md) |
| All suppoorted methods | [Methods reference](raw.md) |
| All supported events| [Event reference](events-reference.md) |
| All supported error codes | [Errors and code reference](error.md) |
| How to dump new methods | [Dumper workflow](generation.md) |

To bypass latest api usage restrinctions use [SomniaClient](somnia.md).

## Installation

```bash
pip install astandy
```

## Using the reference

Search by method name (for example `getCurrentPlayer`), a legacy alias (`getPlayer2`). The service index lists RPC codes and aliases. Each service has its own page with request/response types and call examples; the sidebar provides links to individual methods.

Generated calls take the client explicitly: `await client.raw.Service.method(client, request)`. Short snippets assume an async function and a connected client; field values must match the server operation.
