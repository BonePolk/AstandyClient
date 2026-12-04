import common_message_pb2 as _common_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AuthType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TEST: _ClassVar[AuthType]
    GUEST: _ClassVar[AuthType]
    GOOGLE_PLAY: _ClassVar[AuthType]
    FACEBOOK: _ClassVar[AuthType]
    GAME_CENTER: _ClassVar[AuthType]
    APPLE_ID: _ClassVar[AuthType]
    HUAWEI: _ClassVar[AuthType]
    VK: _ClassVar[AuthType]
    BOLT_ID: _ClassVar[AuthType]
    TWITCH: _ClassVar[AuthType]
    OCT: _ClassVar[AuthType]
    YANDEX: _ClassVar[AuthType]

class OnlineStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    StateOffline: _ClassVar[OnlineStatus]
    StateOnline: _ClassVar[OnlineStatus]
    StateBusy: _ClassVar[OnlineStatus]
    StateAway: _ClassVar[OnlineStatus]
    StateSnooze: _ClassVar[OnlineStatus]
    StateLookingToTrade: _ClassVar[OnlineStatus]
    StateLookingToPlay: _ClassVar[OnlineStatus]

class Role(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Tester: _ClassVar[Role]
    Youtuber: _ClassVar[Role]
    Cyberathlete: _ClassVar[Role]

class BanScope(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GLOBAL: _ClassVar[BanScope]
    MARKETPLACE: _ClassVar[BanScope]
    MARKETPLACE_SPECIAL: _ClassVar[BanScope]
    CHAT: _ClassVar[BanScope]
    CLAN_CHAT: _ClassVar[BanScope]
    LOBBY_CHAT: _ClassVar[BanScope]
    MATCH_CHAT: _ClassVar[BanScope]
TEST: AuthType
GUEST: AuthType
GOOGLE_PLAY: AuthType
FACEBOOK: AuthType
GAME_CENTER: AuthType
APPLE_ID: AuthType
HUAWEI: AuthType
VK: AuthType
BOLT_ID: AuthType
TWITCH: AuthType
OCT: AuthType
YANDEX: AuthType
StateOffline: OnlineStatus
StateOnline: OnlineStatus
StateBusy: OnlineStatus
StateAway: OnlineStatus
StateSnooze: OnlineStatus
StateLookingToTrade: OnlineStatus
StateLookingToPlay: OnlineStatus
Tester: Role
Youtuber: Role
Cyberathlete: Role
GLOBAL: BanScope
MARKETPLACE: BanScope
MARKETPLACE_SPECIAL: BanScope
CHAT: BanScope
CLAN_CHAT: BanScope
LOBBY_CHAT: BanScope
MATCH_CHAT: BanScope

class PlayInGame(_message.Message):
    __slots__ = ("gameCode", "gameVersion", "lobbyId", "photonGame", "lobbyName")
    GAMECODE_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    LOBBYID_FIELD_NUMBER: _ClassVar[int]
    PHOTONGAME_FIELD_NUMBER: _ClassVar[int]
    LOBBYNAME_FIELD_NUMBER: _ClassVar[int]
    gameCode: str
    gameVersion: str
    lobbyId: str
    photonGame: _common_message_pb2.PhotonGame
    lobbyName: str
    def __init__(self, gameCode: _Optional[str] = ..., gameVersion: _Optional[str] = ..., lobbyId: _Optional[str] = ..., photonGame: _Optional[_Union[_common_message_pb2.PhotonGame, _Mapping]] = ..., lobbyName: _Optional[str] = ...) -> None: ...

class PlayerStatus(_message.Message):
    __slots__ = ("gpid", "playInGame", "onlineStatus")
    GPID_FIELD_NUMBER: _ClassVar[int]
    PLAYINGAME_FIELD_NUMBER: _ClassVar[int]
    ONLINESTATUS_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    playInGame: PlayInGame
    onlineStatus: OnlineStatus
    def __init__(self, gpid: _Optional[str] = ..., playInGame: _Optional[_Union[PlayInGame, _Mapping]] = ..., onlineStatus: _Optional[_Union[OnlineStatus, str]] = ...) -> None: ...

class Attributes(_message.Message):
    __slots__ = ("map",)
    class MapEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: Attribute
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[Attribute, _Mapping]] = ...) -> None: ...
    MAP_FIELD_NUMBER: _ClassVar[int]
    map: _containers.MessageMap[str, Attribute]
    def __init__(self, map: _Optional[_Mapping[str, Attribute]] = ...) -> None: ...

class Attribute(_message.Message):
    __slots__ = ("type", "int", "float", "string", "boolean")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INT_FIELD_NUMBER: _ClassVar[int]
    FLOAT_FIELD_NUMBER: _ClassVar[int]
    STRING_FIELD_NUMBER: _ClassVar[int]
    BOOLEAN_FIELD_NUMBER: _ClassVar[int]
    type: _common_message_pb2.PropertyType
    int: int
    float: float
    string: str
    boolean: bool
    def __init__(self, type: _Optional[_Union[_common_message_pb2.PropertyType, str]] = ..., int: _Optional[int] = ..., float: _Optional[float] = ..., string: _Optional[str] = ..., boolean: bool = ...) -> None: ...

class Player(_message.Message):
    __slots__ = ("gpid", "uid", "name", "avatarId", "timeInGame", "playerStatus", "logoutDate", "registrationDate", "attributes", "testerRole", "bans", "deleted", "tags", "guest")
    GPID_FIELD_NUMBER: _ClassVar[int]
    UID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    TIMEINGAME_FIELD_NUMBER: _ClassVar[int]
    PLAYERSTATUS_FIELD_NUMBER: _ClassVar[int]
    LOGOUTDATE_FIELD_NUMBER: _ClassVar[int]
    REGISTRATIONDATE_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    TESTERROLE_FIELD_NUMBER: _ClassVar[int]
    BANS_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    GUEST_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    uid: str
    name: str
    avatarId: str
    timeInGame: int
    playerStatus: PlayerStatus
    logoutDate: int
    registrationDate: int
    attributes: Attributes
    testerRole: str
    bans: _containers.RepeatedCompositeFieldContainer[PlayerBan]
    deleted: bool
    tags: _containers.RepeatedScalarFieldContainer[int]
    guest: bool
    def __init__(self, gpid: _Optional[str] = ..., uid: _Optional[str] = ..., name: _Optional[str] = ..., avatarId: _Optional[str] = ..., timeInGame: _Optional[int] = ..., playerStatus: _Optional[_Union[PlayerStatus, _Mapping]] = ..., logoutDate: _Optional[int] = ..., registrationDate: _Optional[int] = ..., attributes: _Optional[_Union[Attributes, _Mapping]] = ..., testerRole: _Optional[str] = ..., bans: _Optional[_Iterable[_Union[PlayerBan, _Mapping]]] = ..., deleted: bool = ..., tags: _Optional[_Iterable[int]] = ..., guest: bool = ...) -> None: ...

class PlayerBan(_message.Message):
    __slots__ = ("banCode", "message", "until", "banScope")
    BANCODE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    UNTIL_FIELD_NUMBER: _ClassVar[int]
    BANSCOPE_FIELD_NUMBER: _ClassVar[int]
    banCode: int
    message: str
    until: int
    banScope: BanScope
    def __init__(self, banCode: _Optional[int] = ..., message: _Optional[str] = ..., until: _Optional[int] = ..., banScope: _Optional[_Union[BanScope, str]] = ...) -> None: ...

class OnPlayerAttributesChanged(_message.Message):
    __slots__ = ("gpid", "attributes", "deleted")
    GPID_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    attributes: Attributes
    deleted: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, gpid: _Optional[str] = ..., attributes: _Optional[_Union[Attributes, _Mapping]] = ..., deleted: _Optional[_Iterable[str]] = ...) -> None: ...

class OnPlayerBanned(_message.Message):
    __slots__ = ("banCode", "message", "until", "banScope")
    BANCODE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    UNTIL_FIELD_NUMBER: _ClassVar[int]
    BANSCOPE_FIELD_NUMBER: _ClassVar[int]
    banCode: int
    message: str
    until: int
    banScope: BanScope
    def __init__(self, banCode: _Optional[int] = ..., message: _Optional[str] = ..., until: _Optional[int] = ..., banScope: _Optional[_Union[BanScope, str]] = ...) -> None: ...

class OnDeviceBanned(_message.Message):
    __slots__ = ("deviceId",)
    DEVICEID_FIELD_NUMBER: _ClassVar[int]
    deviceId: str
    def __init__(self, deviceId: _Optional[str] = ...) -> None: ...

class OnIpBanned(_message.Message):
    __slots__ = ("ip",)
    IP_FIELD_NUMBER: _ClassVar[int]
    ip: str
    def __init__(self, ip: _Optional[str] = ...) -> None: ...

class OnPlayerKicked(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class OnGameDeactivated(_message.Message):
    __slots__ = ("gameId",)
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    gameId: int
    def __init__(self, gameId: _Optional[int] = ...) -> None: ...

class PlayerSettings(_message.Message):
    __slots__ = ("settings",)
    class SettingsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: _containers.ScalarMap[str, str]
    def __init__(self, settings: _Optional[_Mapping[str, str]] = ...) -> None: ...

class GetPlayerRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPlayerResponse(_message.Message):
    __slots__ = ("player", "permissions", "uuid", "intercomHMAC", "email")
    PLAYER_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    UUID_FIELD_NUMBER: _ClassVar[int]
    INTERCOMHMAC_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    player: Player
    permissions: _containers.RepeatedScalarFieldContainer[int]
    uuid: str
    intercomHMAC: str
    email: str
    def __init__(self, player: _Optional[_Union[Player, _Mapping]] = ..., permissions: _Optional[_Iterable[int]] = ..., uuid: _Optional[str] = ..., intercomHMAC: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class GetPlayerByIdRequest(_message.Message):
    __slots__ = ("gpid",)
    GPID_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    def __init__(self, gpid: _Optional[str] = ...) -> None: ...

class GetPlayerByIdResponse(_message.Message):
    __slots__ = ("player",)
    PLAYER_FIELD_NUMBER: _ClassVar[int]
    player: Player
    def __init__(self, player: _Optional[_Union[Player, _Mapping]] = ...) -> None: ...

class GetPlayerByUidRequest(_message.Message):
    __slots__ = ("uid",)
    UID_FIELD_NUMBER: _ClassVar[int]
    uid: str
    def __init__(self, uid: _Optional[str] = ...) -> None: ...

class GetPlayerByUidResponse(_message.Message):
    __slots__ = ("player",)
    PLAYER_FIELD_NUMBER: _ClassVar[int]
    player: Player
    def __init__(self, player: _Optional[_Union[Player, _Mapping]] = ...) -> None: ...

class GetOnlineStatusRequest(_message.Message):
    __slots__ = ("gpid",)
    GPID_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    def __init__(self, gpid: _Optional[str] = ...) -> None: ...

class GetOnlineStatusResponse(_message.Message):
    __slots__ = ("onlineStatus",)
    ONLINESTATUS_FIELD_NUMBER: _ClassVar[int]
    onlineStatus: OnlineStatus
    def __init__(self, onlineStatus: _Optional[_Union[OnlineStatus, str]] = ...) -> None: ...

class SetPlayerNameRequest(_message.Message):
    __slots__ = ("newName",)
    NEWNAME_FIELD_NUMBER: _ClassVar[int]
    newName: str
    def __init__(self, newName: _Optional[str] = ...) -> None: ...

class SetPlayerNameResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetAndGetPlayerNameRequest(_message.Message):
    __slots__ = ("newName",)
    NEWNAME_FIELD_NUMBER: _ClassVar[int]
    newName: str
    def __init__(self, newName: _Optional[str] = ...) -> None: ...

class SetAndGetPlayerNameResponse(_message.Message):
    __slots__ = ("newName",)
    NEWNAME_FIELD_NUMBER: _ClassVar[int]
    newName: str
    def __init__(self, newName: _Optional[str] = ...) -> None: ...

class SetDefaultAvatarRequest(_message.Message):
    __slots__ = ("avatarId",)
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    avatarId: str
    def __init__(self, avatarId: _Optional[str] = ...) -> None: ...

class SetDefaultAvatarResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetPlayerAvatarRequest(_message.Message):
    __slots__ = ("avatar",)
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    avatar: bytes
    def __init__(self, avatar: _Optional[bytes] = ...) -> None: ...

class SetPlayerAvatarResponse(_message.Message):
    __slots__ = ("avatarId",)
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    avatarId: str
    def __init__(self, avatarId: _Optional[str] = ...) -> None: ...

class SetPlayerFirebaseTokenRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class SetPlayerFirebaseTokenResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPlayerSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPlayerSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: PlayerSettings
    def __init__(self, settings: _Optional[_Union[PlayerSettings, _Mapping]] = ...) -> None: ...

class SetPlayerSettingsRequest(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: PlayerSettings
    def __init__(self, settings: _Optional[_Union[PlayerSettings, _Mapping]] = ...) -> None: ...

class SetPlayerSettingsResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetOnlineStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetOnlineStatusResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetAwayStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetAwayStatusResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BanMeRequest(_message.Message):
    __slots__ = ("code", "description")
    CODE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    code: int
    description: str
    def __init__(self, code: _Optional[int] = ..., description: _Optional[str] = ...) -> None: ...

class BanMeResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteAccountByPermissionRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteAccountByPermissionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPlayersBansRequest(_message.Message):
    __slots__ = ("gpid",)
    GPID_FIELD_NUMBER: _ClassVar[int]
    gpid: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, gpid: _Optional[_Iterable[str]] = ...) -> None: ...

class GetPlayersBansResponse(_message.Message):
    __slots__ = ("playerResponses",)
    PLAYERRESPONSES_FIELD_NUMBER: _ClassVar[int]
    playerResponses: _containers.RepeatedCompositeFieldContainer[GetPlayerBanResponse]
    def __init__(self, playerResponses: _Optional[_Iterable[_Union[GetPlayerBanResponse, _Mapping]]] = ...) -> None: ...

class GetPlayerBanResponse(_message.Message):
    __slots__ = ("gpid", "bans")
    GPID_FIELD_NUMBER: _ClassVar[int]
    BANS_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    bans: _containers.RepeatedCompositeFieldContainer[PlayerBan]
    def __init__(self, gpid: _Optional[str] = ..., bans: _Optional[_Iterable[_Union[PlayerBan, _Mapping]]] = ...) -> None: ...

class SetPlayerAttributesRequest(_message.Message):
    __slots__ = ("attributes",)
    class AttributeSetters(_message.Message):
        __slots__ = ("setters",)
        class SettersEntry(_message.Message):
            __slots__ = ("key", "value")
            KEY_FIELD_NUMBER: _ClassVar[int]
            VALUE_FIELD_NUMBER: _ClassVar[int]
            key: str
            value: SetPlayerAttributesRequest.AttributeSetter
            def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[SetPlayerAttributesRequest.AttributeSetter, _Mapping]] = ...) -> None: ...
        SETTERS_FIELD_NUMBER: _ClassVar[int]
        setters: _containers.MessageMap[str, SetPlayerAttributesRequest.AttributeSetter]
        def __init__(self, setters: _Optional[_Mapping[str, SetPlayerAttributesRequest.AttributeSetter]] = ...) -> None: ...
    class AttributeSetter(_message.Message):
        __slots__ = ("int", "float", "string", "boolean")
        INT_FIELD_NUMBER: _ClassVar[int]
        FLOAT_FIELD_NUMBER: _ClassVar[int]
        STRING_FIELD_NUMBER: _ClassVar[int]
        BOOLEAN_FIELD_NUMBER: _ClassVar[int]
        int: int
        float: float
        string: str
        boolean: bool
        def __init__(self, int: _Optional[int] = ..., float: _Optional[float] = ..., string: _Optional[str] = ..., boolean: bool = ...) -> None: ...
    class AttributesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: SetPlayerAttributesRequest.AttributeSetters
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[SetPlayerAttributesRequest.AttributeSetters, _Mapping]] = ...) -> None: ...
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    attributes: _containers.MessageMap[str, SetPlayerAttributesRequest.AttributeSetters]
    def __init__(self, attributes: _Optional[_Mapping[str, SetPlayerAttributesRequest.AttributeSetters]] = ...) -> None: ...

class SetPlayerAttributesResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
