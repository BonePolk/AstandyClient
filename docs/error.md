# Connection and RPC errors

## Connection failures and timeouts

`await client.start()` can raise `ConnectionError` when the connection attempt limit is reached. Check the handshake token, network access, and any SOCKS5 settings. See [client configuration](reference.md) for retry parameters.

`client.rpc_call()` raises `ConnectionError` if sending the request fails. Its response timeout defaults to 15 seconds and is separate from `ping_timeout`:

```python
target = client.raw.PlayerRemoteService.getCurrentPlayerRequest(request)
raw_response = await client.rpc_call(target, timeout=30)
response = client.raw.PlayerRemoteService.getCurrentPlayerResponse(raw_response)
```

The timeout covers both sending and waiting for the response. A timeout raises `AstandyRPCTimeoutError`, which is also a standard `TimeoutError`. It never returns an empty success response. Disconnects raise `AstandyConnectionError`, a `ConnectionError` subclass. Cancellation propagates normally, and late responses are ignored.

## Handling RPC errors

Both generated calls and direct `rpc_call()` raise `AstandyRPCException` for server errors. The exception exposes `code`, `description`, `at`, `properties`, `request_id`, `service`, and `method`. Unknown codes retain all server details and use the description `Unknown RPC error.`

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

This snippet belongs inside an async function with a connected client. For compatibility, the original exception protobuf remains available as `exc.error` and `exc.args[0]`. Parser-only calls may have no service/method context. Descriptions come from the reference below; they are not supplied by the server.

A timeout or disconnect does not prove that the server rejected the operation. Check the resulting state before retrying purchases or other operations that should only happen once. No automatic RPC retry is performed.

## RPC error code reference

Code `405` is additionally described as an encryption error in the original project notes.

The following 157 descriptions come from [PR #1: описание ошибок rpc](https://github.com/BonePolk/AstandyClient/pull/1/files), which proposed the `RpcExceptions/RPC<code>` translation map. They are a reference from that contribution, not a guarantee that every current server response uses the same meaning. The sections below group codes for navigation; a missing code is not necessarily invalid.

Search this page or the documentation by numeric code (for example `3303`) or translation key (`RPC3303`). These are RPC application errors, not HTTP status codes.

### General and connection

| Code | Translation key | Description |
| ---: | --- | --- |
| `400` | `RPC400` | Request failed. Please try again later. |
| `401` | `RPC401` | You haven't logged in yet. Sign in to your game account. |
| `404` | `RPC404` | Request not found or expired. Refresh the screen and try again. |
| `500` | `RPC500` | A server error has occurred.<br>We'll have all the issues fixed very soon. Please try again later.<br>Code: 500 |
| `600` | `RPC600` | Failed to connect to servers. Code: 600 |

### Device checks and feature availability

| Code | Translation key | Description |
| ---: | --- | --- |
| `1001` | `RPC1001` | Invalid data. Please try again. |
| `1002` | `RPC1002` | Hacking app detected! (Game Guardian, Game Killer, or other) |
| `1003` | `RPC1003` | Your device is rooted so you cannot connect. Please, unroot the device and try again. |
| `1006` | `RPC1006` | It seems that you have a third-party version of Standoff 2 installed on your device. Please, download the game from official sources (App Store, Google Play, GetApps or AppGallery). |
| `1007` | `RPC1007` | Google security check failed. Restart the game and try again. |
| `1100` | `RPC1100` | Action blocked or not available right now. Check the requirements and try again. |
| `1200` | `RPC1200` | Please enter a valid email address |
| `1201` | `RPC1201` | A data export request has already been made for this account. Please wait for the results to be sent to the specified email address. |
| `1202` | `RPC1202` | Account recovery failed. Deletion request not found. Make sure you are using the right account. |
| `1500` | `RPC1500` | This feature has been temporarily disabled. We are working on restoring it. Please try again later. |
| `1501` | `RPC1501` | This authorization method is currently unavailable. Please, wait a while or choose another method. |
| `1511` | `RPC1511` | This feature has been temporarily disabled. We are working on restoring it. Please try again later. |
| `1512` | `RPC1512` | This feature has been temporarily disabled. We are working on restoring it. Please try again later. |
| `1513` | `RPC1513` | This feature has been temporarily disabled. We are working on restoring it. Please try again later. |
| `1514` | `RPC1514` | This feature has been temporarily disabled. We are working on restoring it. Please try again later. |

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
| `2013` | `RPC2013` | You cannot add a player because the clan is full.<br>Increase the max number of clan members and try again. |
| `2015` | `RPC2015` | Cannot expand the lobby. Player limit reached. |
| `2016` | `RPC2016` | Invalid clan tag |
| `2017` | `RPC2017` | Invalid clan name |
| `2018` | `RPC2018` | Clan name is already in use |
| `2019` | `RPC2019` | Tag is already in use |
| `2020` | `RPC2020` | You already sent a clan invitation. |
| `2022` | `RPC2022` | Restricted words are used |
| `2023` | `RPC2023` | Leadership can be transferred only 14 days after the creation of the clan. |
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
| `2501` | `RPC2501` | This player has restricted conversations in their privacy settings. Your message cannot be delivered. |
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
| `3108` | `RPC3108` | In the past 24 hours, you have sent too many messages to users who are not on your friend list. Try again later. |
| `3109` | `RPC3109` | Invalid nickname. Check length and allowed characters. |
| `3110` | `RPC3110` | Failed to upload an avatar picture. You’re changing your avatar image too often. Try again later. |

### Inventory

| Code | Translation key | Description |
| ---: | --- | --- |
| `3202` | `RPC3202` | The item was not found.<br>It may have been used in crafting or put up for sale in the Marketplace. |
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
| `3306` | `RPC3306` | The lot was not found.<br>It may already have been sold or removed from the Marketplace. |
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
| `3327` | `RPC3327` | The Rental Market is closed. Your request can't be fulfilled. |
| `3328` | `RPC3328` | You’ve reached the limit of transactions on the market. Try again later. |

### Crafting and resources

| Code | Translation key | Description |
| ---: | --- | --- |
| `3401` | `RPC3401` | Crafting recipe not found. |
| `3402` | `RPC3402` | You need more resources to do that. |
| `3403` | `RPC3403` | Not enough resources to complete this action. |
| `3404` | `RPC3404` | Too many components selected. Please choose the right amount. |
| `3405` | `RPC3405` | Too many attempts. Please wait and try again. |
| `3406` | `RPC3406` | Too many attempts in a row. Please wait and try again. |
| `3407` | `RPC3407` | Operation declined. Try again later. |
| `3411` | `RPC3411` | This action does not support multipliers. Remove it and try again. |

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
| `5305` | `RPC5305` | You installed the game more than 24 hours ago, and can no longer choose a Commander. |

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
| `8022` | `RPC8022` | Subscribing to this creator is not available right now. |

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

