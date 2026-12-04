import common_message_pb2 as _common_message_pb2
import player_stats_message_pb2 as _player_stats_message_pb2
import clan_stats_message_pb2 as _clan_stats_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MatchState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FINISHED: _ClassVar[MatchState]
    CANCELED: _ClassVar[MatchState]
    ANNULLED: _ClassVar[MatchState]

class MatchType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REGULAR: _ClassVar[MatchType]
    CLAN_BATTLE: _ClassVar[MatchType]
FINISHED: MatchState
CANCELED: MatchState
ANNULLED: MatchState
REGULAR: MatchType
CLAN_BATTLE: MatchType

class MatchPlayerReward(_message.Message):
    __slots__ = ("stats",)
    STATS_FIELD_NUMBER: _ClassVar[int]
    stats: _containers.RepeatedCompositeFieldContainer[_player_stats_message_pb2.PlayerStat]
    def __init__(self, stats: _Optional[_Iterable[_Union[_player_stats_message_pb2.PlayerStat, _Mapping]]] = ...) -> None: ...

class MatchClanReward(_message.Message):
    __slots__ = ("stats",)
    STATS_FIELD_NUMBER: _ClassVar[int]
    stats: _clan_stats_message_pb2.ClanStats
    def __init__(self, stats: _Optional[_Union[_clan_stats_message_pb2.ClanStats, _Mapping]] = ...) -> None: ...

class MatchPlayer(_message.Message):
    __slots__ = ("gpid", "uid", "name", "avatarId", "properties", "reward", "deleted")
    GPID_FIELD_NUMBER: _ClassVar[int]
    UID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    uid: str
    name: str
    avatarId: str
    properties: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.Property]
    reward: MatchPlayerReward
    deleted: bool
    def __init__(self, gpid: _Optional[str] = ..., uid: _Optional[str] = ..., name: _Optional[str] = ..., avatarId: _Optional[str] = ..., properties: _Optional[_Iterable[_Union[_common_message_pb2.Property, _Mapping]]] = ..., reward: _Optional[_Union[MatchPlayerReward, _Mapping]] = ..., deleted: bool = ...) -> None: ...

class MatchClan(_message.Message):
    __slots__ = ("clanId", "clanName", "clanTag", "avatarId", "players", "properties", "reward")
    CLANID_FIELD_NUMBER: _ClassVar[int]
    CLANNAME_FIELD_NUMBER: _ClassVar[int]
    CLANTAG_FIELD_NUMBER: _ClassVar[int]
    AVATARID_FIELD_NUMBER: _ClassVar[int]
    PLAYERS_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    clanId: str
    clanName: str
    clanTag: str
    avatarId: str
    players: _containers.RepeatedCompositeFieldContainer[MatchPlayer]
    properties: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.Property]
    reward: MatchClanReward
    def __init__(self, clanId: _Optional[str] = ..., clanName: _Optional[str] = ..., clanTag: _Optional[str] = ..., avatarId: _Optional[str] = ..., players: _Optional[_Iterable[_Union[MatchPlayer, _Mapping]]] = ..., properties: _Optional[_Iterable[_Union[_common_message_pb2.Property, _Mapping]]] = ..., reward: _Optional[_Union[MatchClanReward, _Mapping]] = ...) -> None: ...

class FinishedMatch(_message.Message):
    __slots__ = ("matchId", "matchType", "creatorGpid", "region", "version", "startDate", "finishDate", "seasonId", "state", "properties", "players", "clans")
    MATCHID_FIELD_NUMBER: _ClassVar[int]
    MATCHTYPE_FIELD_NUMBER: _ClassVar[int]
    CREATORGPID_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    STARTDATE_FIELD_NUMBER: _ClassVar[int]
    FINISHDATE_FIELD_NUMBER: _ClassVar[int]
    SEASONID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    PLAYERS_FIELD_NUMBER: _ClassVar[int]
    CLANS_FIELD_NUMBER: _ClassVar[int]
    matchId: str
    matchType: MatchType
    creatorGpid: str
    region: str
    version: str
    startDate: int
    finishDate: int
    seasonId: str
    state: MatchState
    properties: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.Property]
    players: _containers.RepeatedCompositeFieldContainer[MatchPlayer]
    clans: _containers.RepeatedCompositeFieldContainer[MatchClan]
    def __init__(self, matchId: _Optional[str] = ..., matchType: _Optional[_Union[MatchType, str]] = ..., creatorGpid: _Optional[str] = ..., region: _Optional[str] = ..., version: _Optional[str] = ..., startDate: _Optional[int] = ..., finishDate: _Optional[int] = ..., seasonId: _Optional[str] = ..., state: _Optional[_Union[MatchState, str]] = ..., properties: _Optional[_Iterable[_Union[_common_message_pb2.Property, _Mapping]]] = ..., players: _Optional[_Iterable[_Union[MatchPlayer, _Mapping]]] = ..., clans: _Optional[_Iterable[_Union[MatchClan, _Mapping]]] = ...) -> None: ...

class GetMatchRequest(_message.Message):
    __slots__ = ("matchId",)
    MATCHID_FIELD_NUMBER: _ClassVar[int]
    matchId: str
    def __init__(self, matchId: _Optional[str] = ...) -> None: ...

class GetMatchResponse(_message.Message):
    __slots__ = ("match",)
    MATCH_FIELD_NUMBER: _ClassVar[int]
    match: FinishedMatch
    def __init__(self, match: _Optional[_Union[FinishedMatch, _Mapping]] = ...) -> None: ...

class GetCurrentPlayerLastMatchRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetCurrentPlayerLastMatchResponse(_message.Message):
    __slots__ = ("playerMatch", "clanMatch")
    PLAYERMATCH_FIELD_NUMBER: _ClassVar[int]
    CLANMATCH_FIELD_NUMBER: _ClassVar[int]
    playerMatch: FinishedMatch
    clanMatch: FinishedMatch
    def __init__(self, playerMatch: _Optional[_Union[FinishedMatch, _Mapping]] = ..., clanMatch: _Optional[_Union[FinishedMatch, _Mapping]] = ...) -> None: ...

class GetPlayerLastMatchRequest(_message.Message):
    __slots__ = ("gpid",)
    GPID_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    def __init__(self, gpid: _Optional[str] = ...) -> None: ...

class GetPlayerLastMatchResponse(_message.Message):
    __slots__ = ("match",)
    MATCH_FIELD_NUMBER: _ClassVar[int]
    match: FinishedMatch
    def __init__(self, match: _Optional[_Union[FinishedMatch, _Mapping]] = ...) -> None: ...

class GetPlayerMatchesRequest(_message.Message):
    __slots__ = ("gpid", "offset", "filterProperties")
    GPID_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    FILTERPROPERTIES_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    offset: _common_message_pb2.Offset
    filterProperties: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.Property]
    def __init__(self, gpid: _Optional[str] = ..., offset: _Optional[_Union[_common_message_pb2.Offset, _Mapping]] = ..., filterProperties: _Optional[_Iterable[_Union[_common_message_pb2.Property, _Mapping]]] = ...) -> None: ...

class GetPlayerMatchesResponse(_message.Message):
    __slots__ = ("matches",)
    MATCHES_FIELD_NUMBER: _ClassVar[int]
    matches: _containers.RepeatedCompositeFieldContainer[FinishedMatch]
    def __init__(self, matches: _Optional[_Iterable[_Union[FinishedMatch, _Mapping]]] = ...) -> None: ...

class GetClanMatchesRequest(_message.Message):
    __slots__ = ("clanId", "offset", "filterProperties")
    CLANID_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    FILTERPROPERTIES_FIELD_NUMBER: _ClassVar[int]
    clanId: str
    offset: _common_message_pb2.Offset
    filterProperties: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.Property]
    def __init__(self, clanId: _Optional[str] = ..., offset: _Optional[_Union[_common_message_pb2.Offset, _Mapping]] = ..., filterProperties: _Optional[_Iterable[_Union[_common_message_pb2.Property, _Mapping]]] = ...) -> None: ...

class GetClanMatchesResponse(_message.Message):
    __slots__ = ("matches",)
    MATCHES_FIELD_NUMBER: _ClassVar[int]
    matches: _containers.RepeatedCompositeFieldContainer[FinishedMatch]
    def __init__(self, matches: _Optional[_Iterable[_Union[FinishedMatch, _Mapping]]] = ...) -> None: ...

class FinishMatchRequest(_message.Message):
    __slots__ = ("match", "idempotencyKey")
    MATCH_FIELD_NUMBER: _ClassVar[int]
    IDEMPOTENCYKEY_FIELD_NUMBER: _ClassVar[int]
    match: FinishedMatch
    idempotencyKey: str
    def __init__(self, match: _Optional[_Union[FinishedMatch, _Mapping]] = ..., idempotencyKey: _Optional[str] = ...) -> None: ...

class FinishMatchResponse(_message.Message):
    __slots__ = ("matchId",)
    MATCHID_FIELD_NUMBER: _ClassVar[int]
    matchId: str
    def __init__(self, matchId: _Optional[str] = ...) -> None: ...

class OnMatchFinishedEvent(_message.Message):
    __slots__ = ("match",)
    MATCH_FIELD_NUMBER: _ClassVar[int]
    match: FinishedMatch
    def __init__(self, match: _Optional[_Union[FinishedMatch, _Mapping]] = ...) -> None: ...
