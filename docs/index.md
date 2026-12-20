# Astandy

An async Python client for Standoff 2. Call game methods, get events, and use SOCKS5 proxies.

Last game update: Standoff 2 1.2.0f1.

## Find what you need

| Task | Read |
| --- | --- |
| Update code from 0.3 | [Update to 0.4](migration.md) |
| Set up the client | [Client settings](reference.md) |
| Bypass API restrictions with Somnia | [SomniaClient](somnia.md) |
| Connect and call a method | [Examples](examples.md) |
| Find a method and its arguments | [Methods](raw.md) |
| Find an event and its fields | [Events](events-reference.md) |
| Find an error code | [Errors](error.md) |
| Dump new methods | [Dumper guide](generation.md) |

Use [SomniaClient](somnia.md) to bypass the latest game API restrictions.

## Installation

```bash
pip install astandy
```

You need Python 3.10 or newer.

## Find a method

Search by method name, like `getCurrentPlayer`, or by an old name, like `getPlayer2`. The method list shows RPC codes and old names that still work. Each service page shows arguments, response fields, and examples.

Pass `client` as the first argument: `await client.raw.Service.method(client, request)`.

Run short examples inside an async function after the client connects. Replace example values with the values you need.
