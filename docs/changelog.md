# Astandy 0.4

- Updated generated RPC wrappers, protobuf schemas, and event metadata.
- `client.me()` now delegates to `getCurrentPlayer`; compatible legacy method names remain aliases.
- The handwritten greeting sends `helloV2` with `HelloRequestV2`, RPC code `2`; the generated legacy `hello` remains separate.
- Renamed development tooling to `Dumper/` and excluded local extraction artifacts from Git.
- Documentation builds from runtime metadata without game dumps.

Read [Migration to 0.4](migration.md), especially the current authentication and encryption limitations, before upgrading.

# Astandy v0.3 More RPC!
- Rewritten rpc dumper and generator.
- Now you can call methods by service name and methods name instead code.

# Astandy v0.2 Proxies!
- The main feature is proxy support for the client.
- StandClient is no longer a new thread. [**Check migration guide!**](migration.md)
- StandClient can now automatically reconnect to the server after the connection is closed!
- New parameter for StandClient: **ping_timeout** – Maximum time (in seconds) to wait for a ping response.
- New parameter for StandClient: **alias_name** – The name of the client used in custom logging.
- New parameter for StandClient: **reconnect_enable** – If set to True, the client will try to reconnect after the connection is closed.
- New method for StandClient: **me** – Returns the player's profile.
- Now only 5 latest old logs saved.

## Astandy v0.2.3 
- StandClient will try to reconnect after any exception occured while client connecting.
- StandClient will retry to connect only **max_retry_count** times.
- New parameter for StandClient: **max_retry_count** – Maximum retries of connecting.
- **client.start()** now can throw ConnectionError if max retries number reached.

## Astandy v0.2.3.1
- Fix Event.wait not awaited

## Astandy v0.2.4
- Filters and comparison types fix

