# Astandy/generated

This directory contains generated runtime code.

Generated files are built from:

- `Dumper/dump/api_methods.json`
- `Dumper/dump/event_listeners.json`
- `Dumper/dump/protos/*.proto`

Method names use Python lowerCamelCase derived from CLR names. All current
requests use numeric RPC IDs. Unknown encryption flags remain `None` in
metadata and targets. Compatible legacy method names are retained as aliases.

Contents:

- `services.py` - generated `RpcTarget` factories, response adapters, and async service calls.
- `events.py` - generated remote event updates, listener decorators, and dispatch maps.
- `protos/` - generated protobuf Python modules.
- `metadata.py` - extracted RPC metadata.

`Dumper/` is the generator/tooling side. This directory is the runtime side and should be included in the Python package.

Example:

```python
from Astandy.generated.protos import matches_message_pb2

request = matches_message_pb2.GetPlayerMatchesRequest()
response = await client.raw.MatchesRemoteService.getPlayerMatches(client, request)
```
