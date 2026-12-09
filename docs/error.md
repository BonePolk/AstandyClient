# Errors

## Connection failures and timeouts

`await client.start()` can raise `ConnectionError` after too many failed connection attempts. Check your handshake token, network, and SOCKS5 settings. See [client settings](reference.md) to change the attempt limit.

`client.rpc_call()` raises `ConnectionError` if it cannot send a request. The default request timeout is 15 seconds. This is separate from `ping_timeout`:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target, timeout=30)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

The timeout includes the time to send the request and wait for a reply. If it runs out, the call raises `AstandyRPCTimeoutError`. You can also catch it as `TimeoutError`. A lost connection raises `AstandyConnectionError`, which you can also catch as `ConnectionError`. The client does not turn these errors into empty success responses. If you cancel a call, it stays cancelled. The client ignores replies that arrive too late.

## Handling RPC errors

Generated methods and `rpc_call()` raise `AstandyRPCException` when the server returns an error. Read its `code`, `description`, `at`, `properties`, `request_id`, `service`, and `method` fields for details. Unknown codes keep all details from the server. Their description is `Unknown RPC error.`

```python
from Astandy.errors import (
    AstandyRPCException,
    AstandyRPCTimeoutError,
    AstandyConnectionError,
)

try:
    profile = await client.me()
except AstandyRPCException as exc:
    client.logger.error("%s; properties=%s", exc, exc.properties)
except AstandyRPCTimeoutError as exc:
    client.logger.warning("Request %s timed out", exc.request_id)
except AstandyConnectionError as exc:
    client.logger.warning("Connection failed: %s", exc)
```

Run this example in an async function after the client connects. You can still read the original protobuf error as `exc.error` or `exc.args[0]`. If you only use the parser, the error may have no service or method name. Error descriptions come from the list below. The server does not send them.

A request may reach the server even if you get a timeout or lose the connection. Check the result before you repeat a purchase or another action that should happen only once. The client does not retry RPC calls for you.

## RPC error codes

The original project notes also list code `405` as an encryption error.

These 157 descriptions are based on the `RpcExceptions/RPC<code>` list in [PR #1](https://github.com/BonePolk/AstandyClient/pull/1/files). They use simple wording here. The current server may use a code in a different way. Codes are grouped to make them easier to find. A code missing from this list may still be valid.

Search for a code like `3303` or a key like `RPC3303`. These codes describe game API errors. They are separate from HTTP status codes.

### General and connection

| Code | Translation key | Description |
| ---: | --- | --- |
| `400` | `RPC400` | Request failed. Please try again later. |
| `401` | `RPC401` | You haven't logged in yet. Sign in to your game account. |
| `404` | `RPC404` | Request not found or expired. Refresh the screen and try again. |
| `500` | `RPC500` | Server error. Try again later. Code: 500 |
| `600` | `RPC600` | Failed to connect to servers. Code: 600 |

### Device checks and features

| Code | Translation key | Description |
| ---: | --- | --- |
| `1001` | `RPC1001` | Invalid data. Please try again. |
| `1002` | `RPC1002` | Hacking app detected! (Game Guardian, Game Killer, or other) |
| `1003` | `RPC1003` | Your device is rooted. Remove root access and try again. |
| `1006` | `RPC1006` | Unofficial game version. Install Standoff 2 from App Store, Google Play, GetApps, or AppGallery. |
| `1007` | `RPC1007` | Google security check failed. Restart the game and try again. |
| `1100` | `RPC1100` | Action blocked or not available right now. Check the requirements and try again. |
| `1200` | `RPC1200` | Please enter a valid email address |
| `1201` | `RPC1201` | You already asked to export this account's data. Wait for the email with the results. |
| `1202` | `RPC1202` | Account recovery failed. Deletion request not found. Make sure you are using the right account. |
| `1500` | `RPC1500` | This feature is turned off for now. Try again later. |
| `1501` | `RPC1501` | This login method is not available now. Wait or use another method. |
| `1511` | `RPC1511` | This feature is turned off for now. Try again later. |
| `1512` | `RPC1512` | This feature is turned off for now. Try again later. |
| `1513` | `RPC1513` | This feature is turned off for now. Try again later. |
| `1514` | `RPC1514` | This feature is turned off for now. Try again later. |

### Session and clans

| Code | Translation key | Description |
| ---: | --- | --- |
| `2000` | `RPC2000` | A new version of Standoff 2 is available. You can download the update in your application store. |
| `2001` | `RPC2001` | Match not found or no longer available. |
| `2002` | `RPC2002` | Not enough Clan rights. Message the Clan Leader or an Officer for help. |
| `2003` | `RPC2003` | Session time expired. Please restart the game. |
| `2007` | `RPC2007` | Could not connect to the server. Try again later or restart the game. |
| `2008` | `RPC2008` | Clan not found |
| `2009` | `RPC2009` | This player is not in your Clan. Action not available. |
| `2010` | `RPC2010` | You have already sent an application to this clan. |
| `2011` | `RPC2011` | You already invited this player to the Clan. Wait for their reply or cancel the invite. |
| `2013` | `RPC2013` | The clan is full. Increase the member limit and try again. |
| `2015` | `RPC2015` | Cannot expand the lobby. Player limit reached. |
| `2016` | `RPC2016` | Invalid clan tag |
| `2017` | `RPC2017` | Invalid clan name |
| `2018` | `RPC2018` | Clan name is already in use |
| `2019` | `RPC2019` | Tag is already in use |
| `2020` | `RPC2020` | You already sent a clan invitation. |
| `2022` | `RPC2022` | Restricted words are used |
| `2023` | `RPC2023` | Wait until the clan is 14 days old before changing its leader. |
| `2024` | `RPC2024` | This player is not in your Clan. Action not available. |
| `2025` | `RPC2025` | You can’t leave the clan while other members are in there |
| `2026` | `RPC2026` | The action is unavailable because this clan is blocked |

### Login and account linking

| Code | Translation key | Description |
| ---: | --- | --- |
| `2101` | `RPC2101` | Account linked to this login service not found. Make sure you are using the right profile. |
| `2104` | `RPC2104` | Unable to sign in through that service. Please try again later. |
| `2105` | `RPC2105` | This service is already linked to an account. Please use a different login method. |
| `2107` | `RPC2107` | Unable to link account. The account selected is already linked to another Standoff 2 profile. |
| `2201` | `RPC2201` | Google Play authentication failed |
| `2202` | `RPC2202` | Google Play authentication failed |
| `2203` | `RPC2203` | Google Play authentication failed |
| `2204` | `RPC2204` | Google sign in failed. Please try again later. |
| `2205` | `RPC2205` | Something went wrong with Google sign in. Try again later or use a different login method. |
| `2211` | `RPC2211` | We had a problem logging you in via Game Center. |
| `2221` | `RPC2221` | Could not confirm your Apple ID/Huawei login. Sign out and sign back in. |
| `2231` | `RPC2231` | VK sign in failed. Please try again later. |

### Statistics, privacy, and friends

| Code | Translation key | Description |
| ---: | --- | --- |
| `2301` | `RPC2301` | This statistic is not available right now. Update the game and try again. |
| `2501` | `RPC2501` | This player does not allow messages in their privacy settings. |
| `2502` | `RPC2502` | This player isn't accepting clan invitations. |
| `2503` | `RPC2503` | This player isn't accepting lobby invitations. |
| `2504` | `RPC2504` | This player isn't accepting friend requests. |
| `2505` | `RPC2505` | This player made their match history private. |
| `2506` | `RPC2506` | This player made their statistics private. |
| `2601` | `RPC2601` | You have reached your friend limit. Please unfriend someone from your list and try again. |
| `2602` | `RPC2602` | You've sent too many friend requests in the last 24 hours. Please try again later. |

### Match requirements

| Code | Translation key | Description |
| ---: | --- | --- |
| `3002` | `RPC3002` | You are currently in a match. Please finish it before starting another. |
| `3003` | `RPC3003` | Match not started. You can only do this during a match. |
| `3005` | `RPC3005` | Team size is not right for a Clan match. Get the right number of players and try again. |
| `3006` | `RPC3006` | No competitive filters selected. Please try again. |
| `3007` | `RPC3007` | You are not in this Clan. Cannot join a Clan match. |
| `3008` | `RPC3008` | This mode requires a higher account level. |

### Players and chat

| Code | Translation key | Description |
| ---: | --- | --- |
| `3101` | `RPC3101` | Player not found |
| `3102` | `RPC3102` | This player has blocked you. |
| `3104` | `RPC3104` | Too many messages. Please wait and try again. |
| `3105` | `RPC3105` | Invalid name or tag. |
| `3106` | `RPC3106` | Chat with this player not found. Send them a message again. |
| `3107` | `RPC3107` | This avatar is not available. Please choose a different one. |
| `3108` | `RPC3108` | You sent too many messages to people outside your friend list in the last 24 hours. Try again later. |
| `3109` | `RPC3109` | Invalid nickname. Check length and allowed characters. |
| `3110` | `RPC3110` | Failed to upload an avatar picture. You’re changing your avatar image too often. Try again later. |

### Inventory

| Code | Translation key | Description |
| ---: | --- | --- |
| `3202` | `RPC3202` | Item not found. It may have been used in crafting or listed for sale. |
| `3204` | `RPC3204` | Failed to list item. Wrong item selection or data mismatch. Try selecting the item again. |
| `3205` | `RPC3205` | You are trying to list too many items at once. Try listing fewer items. |

### Currency and marketplace

| Code | Translation key | Description |
| ---: | --- | --- |
| `3301` | `RPC3301` | This currency is not available right now. Try again later. |
| `3302` | `RPC3302` | This item can't be purchased |
| `3303` | `RPC3303` | Not enough currency for this action. |
| `3304` | `RPC3304` | You do not have the required items for this action. |
| `3305` | `RPC3305` | Invalid operation. Check your action and try again. |
| `3306` | `RPC3306` | Sale not found. It may have been sold or removed from the Marketplace. |
| `3307` | `RPC3307` | Your price is below the Marketplace minimum. Please set a higher price. |
| `3308` | `RPC3308` | You cannot sell this item on the Marketplace. |
| `3311` | `RPC3311` | Invalid operation. Check your action and try again. |
| `3312` | `RPC3312` | You already made a purchase request for this item. |
| `3313` | `RPC3313` | You cannot buy or sell this item on the Marketplace. |
| `3314` | `RPC3314` | Please enter a valid number of items. |
| `3315` | `RPC3315` | This item is already listed for sale. |
| `3321` | `RPC3321` | You can't perform that operation with a negative balance. |
| `3322` | `RPC3322` | This modification is not found or not available. Please choose another and retry. |
| `3323` | `RPC3323` | You cannot remove this modification from the item. |
| `3324` | `RPC3324` | You cannot sell an item with a charm attached. Remove it first and try again. |
| `3325` | `RPC3325` | You cannot use this item as a modification. |
| `3326` | `RPC3326` | This modification does not fit that item or slot. |
| `3327` | `RPC3327` | The Rental Market is closed. The request cannot be completed. |
| `3328` | `RPC3328` | You reached the market transaction limit. Try again later. |

### Crafting and resources

| Code | Translation key | Description |
| ---: | --- | --- |
| `3401` | `RPC3401` | Crafting recipe not found. |
| `3402` | `RPC3402` | You need more resources to do that. |
| `3403` | `RPC3403` | Not enough resources to complete this action. |
| `3404` | `RPC3404` | Too many components selected. Please choose the right amount. |
| `3405` | `RPC3405` | Too many attempts. Please wait and try again. |
| `3406` | `RPC3406` | Too many attempts in a row. Please wait and try again. |
| `3407` | `RPC3407` | Action refused. Try again later. |
| `3411` | `RPC3411` | You cannot use a multiplier for this action. Remove it and try again. |

### Events, challenges, and promo codes

| Code | Translation key | Description |
| ---: | --- | --- |
| `3501` | `RPC3501` | Event not found or no longer available. Check the current events in the game. |
| `3502` | `RPC3502` | Could not claim reward. Please try again. |
| `3601` | `RPC3601` | Challenge not found or no longer available. Refresh the challenge list and try again. |
| `3701` | `RPC3701` | Challenge not found or no longer available. |
| `3704` | `RPC3704` | This task expired. Progress not saved. |
| `3705` | `RPC3705` | Could not update quest progress. Restart the game and try again. |
| `3801` | `RPC3801` | Invalid code. |
| `3802` | `RPC3802` | This code has already been activated on your account. |
| `3803` | `RPC3803` | This code has reached its activation limit. |
| `3804` | `RPC3804` | Too many code activation attempts. Try again later. |

### Matches and system messages

| Code | Translation key | Description |
| ---: | --- | --- |
| `4002` | `RPC4002` | Could not find the match. It might be over or unavailable. |
| `4101` | `RPC4101` | System message not found. |

### Lobbies, matches, and squads

| Code | Translation key | Description |
| ---: | --- | --- |
| `5001` | `RPC5001` | Lobby not found |
| `5002` | `RPC5002` | Only the lobby owner can do this. |
| `5003` | `RPC5003` | You are not a member of this lobby |
| `5004` | `RPC5004` | You are not in a lobby. |
| `5005` | `RPC5005` | No access to lobby |
| `5006` | `RPC5006` | Lobby is full |
| `5007` | `RPC5007` | That player is already in a lobby. |
| `5008` | `RPC5008` | Invalid settings. Cannot create lobby. Try again. |
| `5011` | `RPC5011` | Group chat not found. It may have been deleted. |
| `5012` | `RPC5012` | This is a friends only lobby. Add this player to your friends or ask them for an invite. |
| `5013` | `RPC5013` | An error occurred while connecting to the lobby. |
| `5101` | `RPC5101` | Match not found |
| `5300` | `RPC5300` | You already follow another Commander. Unsubscribe from them first. |
| `5301` | `RPC5301` | Recruit not found |
| `5302` | `RPC5302` | Recruit already in squad |
| `5303` | `RPC5303` | Only squad recruits can do this. |
| `5304` | `RPC5304` | You cannot subscribe to yourself. |
| `5305` | `RPC5305` | You can only choose a Commander within 24 hours of installing the game. |

### Servers, ads, and device actions

| Code | Translation key | Description |
| ---: | --- | --- |
| `6001` | `RPC6001` | Game server not found. Check your internet connection and try again later. |
| `6102` | `RPC6102` | Ad reward is not available right now. Try again later. |
| `6201` | `RPC6201` | You can only rate the app once. |
| `6301` | `RPC6301` | Could not save the image. Check your device storage. |

### Saving changes

| Code | Translation key | Description |
| ---: | --- | --- |
| `7001` | `RPC7001` | Failed to save changes. Try again. |
| `7002` | `RPC7002` | Data changed while processing. Please try again. |

### Purchases and creator codes

| Code | Translation key | Description |
| ---: | --- | --- |
| `8001` | `RPC8001` | Could not confirm your purchase. Try again later. |
| `8002` | `RPC8002` | Item not found. |
| `8003` | `RPC8003` | Purchase failed because of a data error. Please try again later. |
| `8021` | `RPC8021` | Invalid code |
| `8022` | `RPC8022` | You cannot subscribe to this creator right now. |

### Storage and bans

| Code | Translation key | Description |
| ---: | --- | --- |
| `9901` | `RPC9901` | Saved data missing. Please try again later. |
| `9902` | `RPC9902` | Cannot save this data type. |
| `9903` | `RPC9903` | Failed to save. Invalid data format. |
| `9904` | `RPC9904` | Cannot save more of this data type. Remove some and try again. |
| `9905` | `RPC9905` | Failed to save. Data size is too big. Adjust your settings and try again. |
| `9998` | `RPC9998` | Your device has been banned |
| `9999` | `RPC9999` | Your account is banned |

