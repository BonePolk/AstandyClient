# Astandy 0.4

- Added `SomniaClient(key)` for automatic login and Warden data4 checks through Somnia.
- `start(email)` connects to a saved account. `start()` loads accounts and picks one at random. `get_accounts()` loads them again and returns a dictionary with emails as keys.
- The client uses the SOCKS5 proxy URL from Somnia, with its login and password. If the address is missing or is `(SOMNIA PROXY)`, it connects directly.
- Added `_before_connected()`. The client waits for it before `start()` finishes and `OnConnect` handlers run.
- The client clears the closed proxy socket before it reconnects.
- Added RPC error descriptions and error details for failed requests, timeouts, and lost connections.
- Added `aiohttp` to the required packages.
- Updated generated methods, protobuf messages, and event data.
- `client.me()` now calls `getCurrentPlayer`. Old method names still work when they match one new method.
- Renamed the tools folder to `Dumper/`. Git now ignores local dump files.
- Docs build from API files in the library. Game dumps are not needed.

Read [Update to 0.4](migration.md) before updating. It explains connection setup and the current encryption behavior.

# Astandy 0.3: More RPC

- Rewrote the RPC dumper and generator.
- You can now call methods by service and method name instead of code.

# Astandy 0.2: Proxies

- Added proxy support.
- `StandClient` no longer runs in a separate thread. See the [update guide](migration.md).
- The client can reconnect when the connection closes.
- Added `ping_timeout`: how long to wait for a ping reply, in seconds.
- Added `alias_name`: the client name shown in logs.
- Added `reconnect_enable`: set to `True` to reconnect after the connection closes.
- Added `me()` to get your player profile.
- Only the five newest old logs are kept.

## Astandy 0.2.3

- The client retries if an error happens while connecting.
- Added `max_retry_count` to limit connection attempts.
- `client.start()` can raise `ConnectionError` when it reaches the attempt limit.

## Astandy 0.2.3.1

- Fixed a missing `await` for `Event.wait()`.

## Astandy 0.2.4

- Fixed filters and comparison types.
