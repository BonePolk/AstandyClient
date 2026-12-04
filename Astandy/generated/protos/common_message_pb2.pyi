from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Comparison(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EQUAL_TO_OR_LESS_THAN: _ClassVar[Comparison]
    LESS_THAN: _ClassVar[Comparison]
    EQUAL: _ClassVar[Comparison]
    GREATER_THAN: _ClassVar[Comparison]
    EQUAL_TO_OR_GREATER_THAN: _ClassVar[Comparison]
    NOT_EQUAL: _ClassVar[Comparison]
    START_WITH: _ClassVar[Comparison]
    IN: _ClassVar[Comparison]
    IN_OR_NULL: _ClassVar[Comparison]

class Platform(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Unknown: _ClassVar[Platform]
    Android: _ClassVar[Platform]
    IOS: _ClassVar[Platform]

class Store(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GooglePlay: _ClassVar[Store]
    AppStore: _ClassVar[Store]
    AppGallery: _ClassVar[Store]
    Amazon: _ClassVar[Store]
    Dev: _ClassVar[Store]
    Yoo: _ClassVar[Store]
    GetApps: _ClassVar[Store]
    Oct: _ClassVar[Store]

class PropertyType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INT: _ClassVar[PropertyType]
    FLOAT: _ClassVar[PropertyType]
    STRING: _ClassVar[PropertyType]
    BOOLEAN: _ClassVar[PropertyType]
    LONG: _ClassVar[PropertyType]
    ITEM_ID: _ClassVar[PropertyType]
    RESOURCE_URL: _ClassVar[PropertyType]
    JSON: _ClassVar[PropertyType]
    RANDOM_UNIFORM: _ClassVar[PropertyType]
    DATE: _ClassVar[PropertyType]
    COUNTER_VALUE: _ClassVar[PropertyType]

class SettingType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    String: _ClassVar[SettingType]
    Integer: _ClassVar[SettingType]
    Float: _ClassVar[SettingType]
    Bool: _ClassVar[SettingType]
    Long: _ClassVar[SettingType]
EQUAL_TO_OR_LESS_THAN: Comparison
LESS_THAN: Comparison
EQUAL: Comparison
GREATER_THAN: Comparison
EQUAL_TO_OR_GREATER_THAN: Comparison
NOT_EQUAL: Comparison
START_WITH: Comparison
IN: Comparison
IN_OR_NULL: Comparison
Unknown: Platform
Android: Platform
IOS: Platform
GooglePlay: Store
AppStore: Store
AppGallery: Store
Amazon: Store
Dev: Store
Yoo: Store
GetApps: Store
Oct: Store
INT: PropertyType
FLOAT: PropertyType
STRING: PropertyType
BOOLEAN: PropertyType
LONG: PropertyType
ITEM_ID: PropertyType
RESOURCE_URL: PropertyType
JSON: PropertyType
RANDOM_UNIFORM: PropertyType
DATE: PropertyType
COUNTER_VALUE: PropertyType
String: SettingType
Integer: SettingType
Float: SettingType
Bool: SettingType
Long: SettingType

class Banned(_message.Message):
    __slots__ = ("banned", "untilDate")
    BANNED_FIELD_NUMBER: _ClassVar[int]
    UNTILDATE_FIELD_NUMBER: _ClassVar[int]
    banned: bool
    untilDate: int
    def __init__(self, banned: bool = ..., untilDate: _Optional[int] = ...) -> None: ...

class Property(_message.Message):
    __slots__ = ("name", "type", "intValue", "floatValue", "longValue", "stringValue", "booleanValue")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INTVALUE_FIELD_NUMBER: _ClassVar[int]
    FLOATVALUE_FIELD_NUMBER: _ClassVar[int]
    LONGVALUE_FIELD_NUMBER: _ClassVar[int]
    STRINGVALUE_FIELD_NUMBER: _ClassVar[int]
    BOOLEANVALUE_FIELD_NUMBER: _ClassVar[int]
    name: str
    type: PropertyType
    intValue: int
    floatValue: float
    longValue: int
    stringValue: str
    booleanValue: bool
    def __init__(self, name: _Optional[str] = ..., type: _Optional[_Union[PropertyType, str]] = ..., intValue: _Optional[int] = ..., floatValue: _Optional[float] = ..., longValue: _Optional[int] = ..., stringValue: _Optional[str] = ..., booleanValue: bool = ...) -> None: ...

class BoltSetting(_message.Message):
    __slots__ = ("key", "type", "stringValue", "intValue", "floatValue", "booleanValue", "longValue")
    KEY_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    STRINGVALUE_FIELD_NUMBER: _ClassVar[int]
    INTVALUE_FIELD_NUMBER: _ClassVar[int]
    FLOATVALUE_FIELD_NUMBER: _ClassVar[int]
    BOOLEANVALUE_FIELD_NUMBER: _ClassVar[int]
    LONGVALUE_FIELD_NUMBER: _ClassVar[int]
    key: str
    type: SettingType
    stringValue: str
    intValue: int
    floatValue: float
    booleanValue: bool
    longValue: int
    def __init__(self, key: _Optional[str] = ..., type: _Optional[_Union[SettingType, str]] = ..., stringValue: _Optional[str] = ..., intValue: _Optional[int] = ..., floatValue: _Optional[float] = ..., booleanValue: bool = ..., longValue: _Optional[int] = ...) -> None: ...

class Dictionary(_message.Message):
    __slots__ = ("content",)
    class ContentEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    content: _containers.ScalarMap[str, str]
    def __init__(self, content: _Optional[_Mapping[str, str]] = ...) -> None: ...

class Page(_message.Message):
    __slots__ = ("page", "size")
    PAGE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    page: int
    size: int
    def __init__(self, page: _Optional[int] = ..., size: _Optional[int] = ...) -> None: ...

class Offset(_message.Message):
    __slots__ = ("offset", "length")
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    offset: int
    length: int
    def __init__(self, offset: _Optional[int] = ..., length: _Optional[int] = ...) -> None: ...

class ContinuationToken(_message.Message):
    __slots__ = ("length", "token")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    length: int
    token: str
    def __init__(self, length: _Optional[int] = ..., token: _Optional[str] = ...) -> None: ...

class Range(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: int
    def __init__(self, to: _Optional[int] = ..., **kwargs) -> None: ...

class Filter(_message.Message):
    __slots__ = ("name", "comparison", "intValue", "floatValue", "stringValue", "strings")
    NAME_FIELD_NUMBER: _ClassVar[int]
    COMPARISON_FIELD_NUMBER: _ClassVar[int]
    INTVALUE_FIELD_NUMBER: _ClassVar[int]
    FLOATVALUE_FIELD_NUMBER: _ClassVar[int]
    STRINGVALUE_FIELD_NUMBER: _ClassVar[int]
    STRINGS_FIELD_NUMBER: _ClassVar[int]
    name: str
    comparison: Comparison
    intValue: int
    floatValue: float
    stringValue: str
    strings: Strings
    def __init__(self, name: _Optional[str] = ..., comparison: _Optional[_Union[Comparison, str]] = ..., intValue: _Optional[int] = ..., floatValue: _Optional[float] = ..., stringValue: _Optional[str] = ..., strings: _Optional[_Union[Strings, _Mapping]] = ...) -> None: ...

class Strings(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, value: _Optional[_Iterable[str]] = ...) -> None: ...

class AvatarBinary(_message.Message):
    __slots__ = ("id", "avatar")
    ID_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FIELD_NUMBER: _ClassVar[int]
    id: str
    avatar: bytes
    def __init__(self, id: _Optional[str] = ..., avatar: _Optional[bytes] = ...) -> None: ...

class UserConfigBinary(_message.Message):
    __slots__ = ("config",)
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    config: bytes
    def __init__(self, config: _Optional[bytes] = ...) -> None: ...

class GameServer(_message.Message):
    __slots__ = ("id", "ip", "port")
    ID_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    PORT_FIELD_NUMBER: _ClassVar[int]
    id: str
    ip: str
    port: int
    def __init__(self, id: _Optional[str] = ..., ip: _Optional[str] = ..., port: _Optional[int] = ...) -> None: ...

class PhotonGame(_message.Message):
    __slots__ = ("region", "roomId", "appVersion", "customProperties")
    class CustomPropertiesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    REGION_FIELD_NUMBER: _ClassVar[int]
    ROOMID_FIELD_NUMBER: _ClassVar[int]
    APPVERSION_FIELD_NUMBER: _ClassVar[int]
    CUSTOMPROPERTIES_FIELD_NUMBER: _ClassVar[int]
    region: str
    roomId: str
    appVersion: str
    customProperties: _containers.ScalarMap[str, str]
    def __init__(self, region: _Optional[str] = ..., roomId: _Optional[str] = ..., appVersion: _Optional[str] = ..., customProperties: _Optional[_Mapping[str, str]] = ...) -> None: ...

class LocalizedTitle(_message.Message):
    __slots__ = ("name", "description", "resourceUrl")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    RESOURCEURL_FIELD_NUMBER: _ClassVar[int]
    name: str
    description: str
    resourceUrl: str
    def __init__(self, name: _Optional[str] = ..., description: _Optional[str] = ..., resourceUrl: _Optional[str] = ...) -> None: ...

class DayRange(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: int
    def __init__(self, to: _Optional[int] = ..., **kwargs) -> None: ...

class DateRange(_message.Message):
    __slots__ = ("to",)
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    to: int
    def __init__(self, to: _Optional[int] = ..., **kwargs) -> None: ...

class GetAvatarsRequest(_message.Message):
    __slots__ = ("avatarIds",)
    AVATARIDS_FIELD_NUMBER: _ClassVar[int]
    avatarIds: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, avatarIds: _Optional[_Iterable[str]] = ...) -> None: ...

class GetAvatarsResponse(_message.Message):
    __slots__ = ("avatarBinaries",)
    AVATARBINARIES_FIELD_NUMBER: _ClassVar[int]
    avatarBinaries: _containers.RepeatedCompositeFieldContainer[AvatarBinary]
    def __init__(self, avatarBinaries: _Optional[_Iterable[_Union[AvatarBinary, _Mapping]]] = ...) -> None: ...

class SubscribeRequest(_message.Message):
    __slots__ = ("topic",)
    TOPIC_FIELD_NUMBER: _ClassVar[int]
    topic: str
    def __init__(self, topic: _Optional[str] = ...) -> None: ...

class SubscribeResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UnsubscribeRequest(_message.Message):
    __slots__ = ("topic",)
    TOPIC_FIELD_NUMBER: _ClassVar[int]
    topic: str
    def __init__(self, topic: _Optional[str] = ...) -> None: ...

class UnsubscribeResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetPhotonGameRequest(_message.Message):
    __slots__ = ("gpid", "photonGame")
    GPID_FIELD_NUMBER: _ClassVar[int]
    PHOTONGAME_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    photonGame: PhotonGame
    def __init__(self, gpid: _Optional[str] = ..., photonGame: _Optional[_Union[PhotonGame, _Mapping]] = ...) -> None: ...

class SetPhotonGameResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BanGamePlayerRequest(_message.Message):
    __slots__ = ("gpid", "code", "tag", "description")
    GPID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    code: int
    tag: str
    description: str
    def __init__(self, gpid: _Optional[str] = ..., code: _Optional[int] = ..., tag: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class BanGamePlayerCustomRequest(_message.Message):
    __slots__ = ("gpid", "code", "message", "until", "tag", "description")
    GPID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    UNTIL_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    code: int
    message: str
    until: int
    tag: str
    description: str
    def __init__(self, gpid: _Optional[str] = ..., code: _Optional[int] = ..., message: _Optional[str] = ..., until: _Optional[int] = ..., tag: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class BanGamePlayerResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CheckBanGamePlayerRequest(_message.Message):
    __slots__ = ("gpid",)
    GPID_FIELD_NUMBER: _ClassVar[int]
    gpid: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, gpid: _Optional[_Iterable[str]] = ...) -> None: ...

class CheckBanResult(_message.Message):
    __slots__ = ("gpid", "code", "scope")
    GPID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    code: int
    scope: int
    def __init__(self, gpid: _Optional[str] = ..., code: _Optional[int] = ..., scope: _Optional[int] = ...) -> None: ...

class CheckBanGamePlayerResponse(_message.Message):
    __slots__ = ("ban",)
    BAN_FIELD_NUMBER: _ClassVar[int]
    ban: _containers.RepeatedCompositeFieldContainer[CheckBanResult]
    def __init__(self, ban: _Optional[_Iterable[_Union[CheckBanResult, _Mapping]]] = ...) -> None: ...

class EnvironmentInfo(_message.Message):
    __slots__ = ("version", "environment")
    VERSION_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    version: int
    environment: bytes
    def __init__(self, version: _Optional[int] = ..., environment: _Optional[bytes] = ...) -> None: ...
