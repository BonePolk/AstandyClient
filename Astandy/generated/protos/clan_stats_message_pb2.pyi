import stats_message_pb2 as _stats_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ClanStat(_message.Message):
    __slots__ = ("type", "intValue", "floatValue", "longValue", "statId")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INTVALUE_FIELD_NUMBER: _ClassVar[int]
    FLOATVALUE_FIELD_NUMBER: _ClassVar[int]
    LONGVALUE_FIELD_NUMBER: _ClassVar[int]
    STATID_FIELD_NUMBER: _ClassVar[int]
    type: _stats_message_pb2.StatDefType
    intValue: int
    floatValue: float
    longValue: int
    statId: str
    def __init__(self, type: _Optional[_Union[_stats_message_pb2.StatDefType, str]] = ..., intValue: _Optional[int] = ..., floatValue: _Optional[float] = ..., longValue: _Optional[int] = ..., statId: _Optional[str] = ...) -> None: ...

class ClanMemberStat(_message.Message):
    __slots__ = ("statId", "type", "intValue", "floatValue", "longValue")
    STATID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INTVALUE_FIELD_NUMBER: _ClassVar[int]
    FLOATVALUE_FIELD_NUMBER: _ClassVar[int]
    LONGVALUE_FIELD_NUMBER: _ClassVar[int]
    statId: str
    type: _stats_message_pb2.StatDefType
    intValue: int
    floatValue: float
    longValue: int
    def __init__(self, statId: _Optional[str] = ..., type: _Optional[_Union[_stats_message_pb2.StatDefType, str]] = ..., intValue: _Optional[int] = ..., floatValue: _Optional[float] = ..., longValue: _Optional[int] = ...) -> None: ...

class ClanStats(_message.Message):
    __slots__ = ("clanId", "stats", "seasonId")
    CLANID_FIELD_NUMBER: _ClassVar[int]
    STATS_FIELD_NUMBER: _ClassVar[int]
    SEASONID_FIELD_NUMBER: _ClassVar[int]
    clanId: str
    stats: _containers.RepeatedCompositeFieldContainer[ClanStat]
    seasonId: str
    def __init__(self, clanId: _Optional[str] = ..., stats: _Optional[_Iterable[_Union[ClanStat, _Mapping]]] = ..., seasonId: _Optional[str] = ...) -> None: ...

class ClanMemberStats(_message.Message):
    __slots__ = ("gpid", "stats", "version")
    GPID_FIELD_NUMBER: _ClassVar[int]
    STATS_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    stats: _containers.RepeatedCompositeFieldContainer[ClanMemberStat]
    version: int
    def __init__(self, gpid: _Optional[str] = ..., stats: _Optional[_Iterable[_Union[ClanMemberStat, _Mapping]]] = ..., version: _Optional[int] = ...) -> None: ...

class ClanStatsMap(_message.Message):
    __slots__ = ("stats",)
    class StatsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: ClanStat
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[ClanStat, _Mapping]] = ...) -> None: ...
    STATS_FIELD_NUMBER: _ClassVar[int]
    stats: _containers.MessageMap[str, ClanStat]
    def __init__(self, stats: _Optional[_Mapping[str, ClanStat]] = ...) -> None: ...

class GetCurrentClanStatsRequest(_message.Message):
    __slots__ = ("addLeaderboardStats",)
    ADDLEADERBOARDSTATS_FIELD_NUMBER: _ClassVar[int]
    addLeaderboardStats: bool
    def __init__(self, addLeaderboardStats: bool = ...) -> None: ...

class GetCurrentClanStatsResponse(_message.Message):
    __slots__ = ("clanId", "stats", "clanStats", "clanMemberStats")
    CLANID_FIELD_NUMBER: _ClassVar[int]
    STATS_FIELD_NUMBER: _ClassVar[int]
    CLANSTATS_FIELD_NUMBER: _ClassVar[int]
    CLANMEMBERSTATS_FIELD_NUMBER: _ClassVar[int]
    clanId: str
    stats: ClanStatsMap
    clanStats: ClanStats
    clanMemberStats: _containers.RepeatedCompositeFieldContainer[ClanMemberStats]
    def __init__(self, clanId: _Optional[str] = ..., stats: _Optional[_Union[ClanStatsMap, _Mapping]] = ..., clanStats: _Optional[_Union[ClanStats, _Mapping]] = ..., clanMemberStats: _Optional[_Iterable[_Union[ClanMemberStats, _Mapping]]] = ...) -> None: ...

class GetClanStatsRequest(_message.Message):
    __slots__ = ("clanId", "addLeaderboardStats")
    CLANID_FIELD_NUMBER: _ClassVar[int]
    ADDLEADERBOARDSTATS_FIELD_NUMBER: _ClassVar[int]
    clanId: str
    addLeaderboardStats: bool
    def __init__(self, clanId: _Optional[str] = ..., addLeaderboardStats: bool = ...) -> None: ...

class GetClanStatsResponse(_message.Message):
    __slots__ = ("clanId", "stats", "clanStats", "clanMemberStats")
    CLANID_FIELD_NUMBER: _ClassVar[int]
    STATS_FIELD_NUMBER: _ClassVar[int]
    CLANSTATS_FIELD_NUMBER: _ClassVar[int]
    CLANMEMBERSTATS_FIELD_NUMBER: _ClassVar[int]
    clanId: str
    stats: ClanStatsMap
    clanStats: ClanStats
    clanMemberStats: _containers.RepeatedCompositeFieldContainer[ClanMemberStats]
    def __init__(self, clanId: _Optional[str] = ..., stats: _Optional[_Union[ClanStatsMap, _Mapping]] = ..., clanStats: _Optional[_Union[ClanStats, _Mapping]] = ..., clanMemberStats: _Optional[_Iterable[_Union[ClanMemberStats, _Mapping]]] = ...) -> None: ...

class OnClanStatsUpdatedEvent(_message.Message):
    __slots__ = ("clanStats", "clanMemberStats")
    CLANSTATS_FIELD_NUMBER: _ClassVar[int]
    CLANMEMBERSTATS_FIELD_NUMBER: _ClassVar[int]
    clanStats: ClanStats
    clanMemberStats: _containers.RepeatedCompositeFieldContainer[ClanMemberStats]
    def __init__(self, clanStats: _Optional[_Union[ClanStats, _Mapping]] = ..., clanMemberStats: _Optional[_Iterable[_Union[ClanMemberStats, _Mapping]]] = ...) -> None: ...
