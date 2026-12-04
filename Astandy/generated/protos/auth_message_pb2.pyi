import common_message_pb2 as _common_message_pb2
import player_message_pb2 as _player_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Handshake(_message.Message):
    __slots__ = ("ticket",)
    TICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    def __init__(self, ticket: _Optional[str] = ...) -> None: ...

class HandshakeResponse(_message.Message):
    __slots__ = ("country", "boltSettings", "timestamp", "city")
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    BOLTSETTINGS_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    country: str
    boltSettings: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.BoltSetting]
    timestamp: int
    city: str
    def __init__(self, country: _Optional[str] = ..., boltSettings: _Optional[_Iterable[_Union[_common_message_pb2.BoltSetting, _Mapping]]] = ..., timestamp: _Optional[int] = ..., city: _Optional[str] = ...) -> None: ...

class LogoutRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LogoutResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LinkedAuth(_message.Message):
    __slots__ = ("authType", "primary")
    AUTHTYPE_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_FIELD_NUMBER: _ClassVar[int]
    authType: _player_message_pb2.AuthType
    primary: bool
    def __init__(self, authType: _Optional[_Union[_player_message_pb2.AuthType, str]] = ..., primary: bool = ...) -> None: ...

class GetLinkedAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLinkedAuthResponse(_message.Message):
    __slots__ = ("authTypes",)
    AUTHTYPES_FIELD_NUMBER: _ClassVar[int]
    authTypes: _containers.RepeatedCompositeFieldContainer[LinkedAuth]
    def __init__(self, authTypes: _Optional[_Iterable[_Union[LinkedAuth, _Mapping]]] = ...) -> None: ...

class AuthTest(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "token", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    token: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., token: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthGoogle(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "authCode", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    AUTHCODE_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    authCode: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., authCode: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthGoogleIdToken(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "idToken", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    IDTOKEN_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    idToken: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., idToken: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthVk(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "authCode", "locale", "store", "authVkId")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    AUTHCODE_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    AUTHVKID_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    authCode: str
    locale: str
    store: _common_message_pb2.Store
    authVkId: AuthVkId
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., authCode: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ..., authVkId: _Optional[_Union[AuthVkId, _Mapping]] = ...) -> None: ...

class AuthVkId(_message.Message):
    __slots__ = ("authorizationCode", "vkDeviceId", "codeVerifier")
    AUTHORIZATIONCODE_FIELD_NUMBER: _ClassVar[int]
    VKDEVICEID_FIELD_NUMBER: _ClassVar[int]
    CODEVERIFIER_FIELD_NUMBER: _ClassVar[int]
    authorizationCode: str
    vkDeviceId: str
    codeVerifier: str
    def __init__(self, authorizationCode: _Optional[str] = ..., vkDeviceId: _Optional[str] = ..., codeVerifier: _Optional[str] = ...) -> None: ...

class AuthFacebook(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "token", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    token: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., token: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthGameCenter(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "gpid", "bundleId", "publicKeyUrl", "signature", "salt", "timestamp", "defaultName", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    GPID_FIELD_NUMBER: _ClassVar[int]
    BUNDLEID_FIELD_NUMBER: _ClassVar[int]
    PUBLICKEYURL_FIELD_NUMBER: _ClassVar[int]
    SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    SALT_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DEFAULTNAME_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    gpid: str
    bundleId: str
    publicKeyUrl: str
    signature: bytes
    salt: bytes
    timestamp: int
    defaultName: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., gpid: _Optional[str] = ..., bundleId: _Optional[str] = ..., publicKeyUrl: _Optional[str] = ..., signature: _Optional[bytes] = ..., salt: _Optional[bytes] = ..., timestamp: _Optional[int] = ..., defaultName: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthAppleId(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "identityToken", "defaultName", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    IDENTITYTOKEN_FIELD_NUMBER: _ClassVar[int]
    DEFAULTNAME_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    identityToken: str
    defaultName: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., identityToken: _Optional[str] = ..., defaultName: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthHuawei(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "idToken", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    IDTOKEN_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    idToken: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., idToken: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthBoltId(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "token", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    token: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., token: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthTwitch(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "authCode", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    AUTHCODE_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    authCode: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., authCode: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthOct(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "userId", "token", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    USERID_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    userId: str
    token: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., userId: _Optional[str] = ..., token: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class AuthYandex(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "accessToken", "authorizationCode", "codeVerifier", "locale", "store")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    ACCESSTOKEN_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATIONCODE_FIELD_NUMBER: _ClassVar[int]
    CODEVERIFIER_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    accessToken: str
    authorizationCode: str
    codeVerifier: str
    locale: str
    store: _common_message_pb2.Store
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., accessToken: _Optional[str] = ..., authorizationCode: _Optional[str] = ..., codeVerifier: _Optional[str] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ...) -> None: ...

class DeviceInfo(_message.Message):
    __slots__ = ("deviceId", "deviceModel", "adsId", "vndrId")
    DEVICEID_FIELD_NUMBER: _ClassVar[int]
    DEVICEMODEL_FIELD_NUMBER: _ClassVar[int]
    ADSID_FIELD_NUMBER: _ClassVar[int]
    VNDRID_FIELD_NUMBER: _ClassVar[int]
    deviceId: str
    deviceModel: str
    adsId: str
    vndrId: str
    def __init__(self, deviceId: _Optional[str] = ..., deviceModel: _Optional[str] = ..., adsId: _Optional[str] = ..., vndrId: _Optional[str] = ...) -> None: ...

class AppVerification(_message.Message):
    __slots__ = ("isRooted", "apkHash", "jsonForbiddenApps", "path", "contentHash", "appSnapshot", "n", "e", "environment", "token")
    class AppSnapshotEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ISROOTED_FIELD_NUMBER: _ClassVar[int]
    APKHASH_FIELD_NUMBER: _ClassVar[int]
    JSONFORBIDDENAPPS_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    CONTENTHASH_FIELD_NUMBER: _ClassVar[int]
    APPSNAPSHOT_FIELD_NUMBER: _ClassVar[int]
    N_FIELD_NUMBER: _ClassVar[int]
    E_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    isRooted: bool
    apkHash: str
    jsonForbiddenApps: _containers.RepeatedScalarFieldContainer[str]
    path: str
    contentHash: str
    appSnapshot: _containers.ScalarMap[str, str]
    n: bytes
    e: bytes
    environment: _common_message_pb2.EnvironmentInfo
    token: str
    def __init__(self, isRooted: bool = ..., apkHash: _Optional[str] = ..., jsonForbiddenApps: _Optional[_Iterable[str]] = ..., path: _Optional[str] = ..., contentHash: _Optional[str] = ..., appSnapshot: _Optional[_Mapping[str, str]] = ..., n: _Optional[bytes] = ..., e: _Optional[bytes] = ..., environment: _Optional[_Union[_common_message_pb2.EnvironmentInfo, _Mapping]] = ..., token: _Optional[str] = ...) -> None: ...

class TestAuthRequest(_message.Message):
    __slots__ = ("authTest", "verification", "deviceInfo")
    AUTHTEST_FIELD_NUMBER: _ClassVar[int]
    VERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authTest: AuthTest
    verification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authTest: _Optional[_Union[AuthTest, _Mapping]] = ..., verification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class TestAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class GoogleAuthRequest(_message.Message):
    __slots__ = ("authGoogle", "appVerification", "deviceInfo")
    AUTHGOOGLE_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authGoogle: AuthGoogle
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authGoogle: _Optional[_Union[AuthGoogle, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class GoogleAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class GoogleLinkAuthRequest(_message.Message):
    __slots__ = ("authGoogle",)
    AUTHGOOGLE_FIELD_NUMBER: _ClassVar[int]
    authGoogle: AuthGoogle
    def __init__(self, authGoogle: _Optional[_Union[AuthGoogle, _Mapping]] = ...) -> None: ...

class GoogleLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class GoogleUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GoogleUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GoogleAuthIdTokenRequest(_message.Message):
    __slots__ = ("authGoogle", "appVerification", "deviceInfo")
    AUTHGOOGLE_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authGoogle: AuthGoogleIdToken
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authGoogle: _Optional[_Union[AuthGoogleIdToken, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class GoogleAuthIdTokenResponse(_message.Message):
    __slots__ = ("tickets",)
    TICKETS_FIELD_NUMBER: _ClassVar[int]
    tickets: Tickets
    def __init__(self, tickets: _Optional[_Union[Tickets, _Mapping]] = ...) -> None: ...

class GoogleLinkAuthIdTokenRequest(_message.Message):
    __slots__ = ("authGoogle",)
    AUTHGOOGLE_FIELD_NUMBER: _ClassVar[int]
    authGoogle: AuthGoogleIdToken
    def __init__(self, authGoogle: _Optional[_Union[AuthGoogleIdToken, _Mapping]] = ...) -> None: ...

class GoogleLinkAuthIdTokenResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class VkAuthRequest(_message.Message):
    __slots__ = ("authVk", "appVerification", "deviceInfo")
    AUTHVK_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authVk: AuthVk
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authVk: _Optional[_Union[AuthVk, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class VkAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class VkLinkAuthRequest(_message.Message):
    __slots__ = ("authVk",)
    AUTHVK_FIELD_NUMBER: _ClassVar[int]
    authVk: AuthVk
    def __init__(self, authVk: _Optional[_Union[AuthVk, _Mapping]] = ...) -> None: ...

class VkLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class VkUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VkUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FacebookAuthRequest(_message.Message):
    __slots__ = ("authFacebook", "appVerification", "deviceInfo")
    AUTHFACEBOOK_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authFacebook: AuthFacebook
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authFacebook: _Optional[_Union[AuthFacebook, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class FacebookAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class FacebookLinkAuthRequest(_message.Message):
    __slots__ = ("authFacebook",)
    AUTHFACEBOOK_FIELD_NUMBER: _ClassVar[int]
    authFacebook: AuthFacebook
    def __init__(self, authFacebook: _Optional[_Union[AuthFacebook, _Mapping]] = ...) -> None: ...

class FacebookLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class FacebookUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class FacebookUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GameCenterAuthRequest(_message.Message):
    __slots__ = ("authGameCenter", "appVerification", "deviceInfo")
    AUTHGAMECENTER_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authGameCenter: AuthGameCenter
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authGameCenter: _Optional[_Union[AuthGameCenter, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class GameCenterAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class GameCenterLinkAuthRequest(_message.Message):
    __slots__ = ("authGameCenter",)
    AUTHGAMECENTER_FIELD_NUMBER: _ClassVar[int]
    authGameCenter: AuthGameCenter
    def __init__(self, authGameCenter: _Optional[_Union[AuthGameCenter, _Mapping]] = ...) -> None: ...

class GameCenterLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class GameCenterUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GameCenterUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AppleIdAuthRequest(_message.Message):
    __slots__ = ("authAppleId", "appVerification", "deviceInfo")
    AUTHAPPLEID_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authAppleId: AuthAppleId
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authAppleId: _Optional[_Union[AuthAppleId, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class AppleIdAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class AppleIdLinkAuthRequest(_message.Message):
    __slots__ = ("authAppleId",)
    AUTHAPPLEID_FIELD_NUMBER: _ClassVar[int]
    authAppleId: AuthAppleId
    def __init__(self, authAppleId: _Optional[_Union[AuthAppleId, _Mapping]] = ...) -> None: ...

class AppleIdLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class AppleIdUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AppleIdUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HuaweiAuthRequest(_message.Message):
    __slots__ = ("authHuawei", "appVerification", "deviceInfo")
    AUTHHUAWEI_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authHuawei: AuthHuawei
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authHuawei: _Optional[_Union[AuthHuawei, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class HuaweiAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class HuaweiLinkAuthRequest(_message.Message):
    __slots__ = ("authHuawei",)
    AUTHHUAWEI_FIELD_NUMBER: _ClassVar[int]
    authHuawei: AuthHuawei
    def __init__(self, authHuawei: _Optional[_Union[AuthHuawei, _Mapping]] = ...) -> None: ...

class HuaweiLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class HuaweiUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class HuaweiUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BoltIdAuthRequest(_message.Message):
    __slots__ = ("authBoltId", "appVerification", "deviceInfo")
    AUTHBOLTID_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authBoltId: AuthBoltId
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authBoltId: _Optional[_Union[AuthBoltId, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class BoltIdAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class BoltIdLinkAuthRequest(_message.Message):
    __slots__ = ("authBoltId",)
    AUTHBOLTID_FIELD_NUMBER: _ClassVar[int]
    authBoltId: AuthBoltId
    def __init__(self, authBoltId: _Optional[_Union[AuthBoltId, _Mapping]] = ...) -> None: ...

class BoltIdLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class BoltIdUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BoltIdUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TwitchLinkAuthRequest(_message.Message):
    __slots__ = ("authTwitch",)
    AUTHTWITCH_FIELD_NUMBER: _ClassVar[int]
    authTwitch: AuthTwitch
    def __init__(self, authTwitch: _Optional[_Union[AuthTwitch, _Mapping]] = ...) -> None: ...

class TwitchLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TwitchUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TwitchUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OctAuthRequest(_message.Message):
    __slots__ = ("authOct", "appVerification", "deviceInfo")
    AUTHOCT_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authOct: AuthOct
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authOct: _Optional[_Union[AuthOct, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class OctAuthResponse(_message.Message):
    __slots__ = ("tickets",)
    TICKETS_FIELD_NUMBER: _ClassVar[int]
    tickets: Tickets
    def __init__(self, tickets: _Optional[_Union[Tickets, _Mapping]] = ...) -> None: ...

class Tickets(_message.Message):
    __slots__ = ("ticket", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., playerTicket: _Optional[str] = ...) -> None: ...

class YandexAuthRequest(_message.Message):
    __slots__ = ("authYandex", "appVerification", "deviceInfo")
    AUTHYANDEX_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authYandex: AuthYandex
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authYandex: _Optional[_Union[AuthYandex, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class YandexAuthResponse(_message.Message):
    __slots__ = ("tickets",)
    TICKETS_FIELD_NUMBER: _ClassVar[int]
    tickets: Tickets
    def __init__(self, tickets: _Optional[_Union[Tickets, _Mapping]] = ...) -> None: ...

class YandexLinkAuthRequest(_message.Message):
    __slots__ = ("authYandex",)
    AUTHYANDEX_FIELD_NUMBER: _ClassVar[int]
    authYandex: AuthYandex
    def __init__(self, authYandex: _Optional[_Union[AuthYandex, _Mapping]] = ...) -> None: ...

class YandexLinkAuthResponse(_message.Message):
    __slots__ = ("guestLinking",)
    GUESTLINKING_FIELD_NUMBER: _ClassVar[int]
    guestLinking: bool
    def __init__(self, guestLinking: bool = ...) -> None: ...

class YandexUnLinkAuthRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class YandexUnLinkAuthResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AuthGuest(_message.Message):
    __slots__ = ("gameId", "gameVersion", "platform", "locale", "store", "token")
    GAMEID_FIELD_NUMBER: _ClassVar[int]
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    STORE_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    gameId: str
    gameVersion: str
    platform: _common_message_pb2.Platform
    locale: str
    store: _common_message_pb2.Store
    token: str
    def __init__(self, gameId: _Optional[str] = ..., gameVersion: _Optional[str] = ..., platform: _Optional[_Union[_common_message_pb2.Platform, str]] = ..., locale: _Optional[str] = ..., store: _Optional[_Union[_common_message_pb2.Store, str]] = ..., token: _Optional[str] = ...) -> None: ...

class GuestAuthRequest(_message.Message):
    __slots__ = ("authGuest", "appVerification", "deviceInfo")
    AUTHGUEST_FIELD_NUMBER: _ClassVar[int]
    APPVERIFICATION_FIELD_NUMBER: _ClassVar[int]
    DEVICEINFO_FIELD_NUMBER: _ClassVar[int]
    authGuest: AuthGuest
    appVerification: AppVerification
    deviceInfo: DeviceInfo
    def __init__(self, authGuest: _Optional[_Union[AuthGuest, _Mapping]] = ..., appVerification: _Optional[_Union[AppVerification, _Mapping]] = ..., deviceInfo: _Optional[_Union[DeviceInfo, _Mapping]] = ...) -> None: ...

class GuestAuthResponse(_message.Message):
    __slots__ = ("ticket", "ticketBinary", "playerTicket")
    TICKET_FIELD_NUMBER: _ClassVar[int]
    TICKETBINARY_FIELD_NUMBER: _ClassVar[int]
    PLAYERTICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    ticketBinary: bytes
    playerTicket: str
    def __init__(self, ticket: _Optional[str] = ..., ticketBinary: _Optional[bytes] = ..., playerTicket: _Optional[str] = ...) -> None: ...
