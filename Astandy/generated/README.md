# Astandy/generated

This folder holds the generated API code used by the client.

The generator reads:

- `Dumper/dump/api_methods.json`
- `Dumper/dump/event_listeners.json`
- `Dumper/dump/protos/*.proto`

Method names come from DLL names, with the first letter changed to lower case.
All current requests use numeric RPC codes. If encryption is unknown, its value
stays `None` in the API data and request targets. Old method names still work
when they match one new method.

Contents:

- `services.py` - methods to build `RpcTarget` objects, read responses, and call services.
- `events.py` - event data classes, decorators, and event lookup tables.
- `protos/` - generated protobuf Python modules.
- `metadata.py` - dumped RPC method data.

The tools are in `Dumper/`. Files in this folder are used by the client. Include them in the Python package.

Example:

```python
from Astandy.generated.protos import matches_message_pb2

request = matches_message_pb2.GetPlayerMatchesRequest()
response = await client.raw.MatchesRemoteService.getPlayerMatches(client, request)
```
