import common_message_pb2 as _common_message_pb2
import player_message_pb2 as _player_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LeaderboardEntry(_message.Message):
    __slots__ = ("rank", "score")
    RANK_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    rank: int
    score: float
    def __init__(self, rank: _Optional[int] = ..., score: _Optional[float] = ...) -> None: ...

class PlayerLeaderboardEntry(_message.Message):
    __slots__ = ("entry", "player")
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    PLAYER_FIELD_NUMBER: _ClassVar[int]
    entry: LeaderboardEntry
    player: _player_message_pb2.Player
    def __init__(self, entry: _Optional[_Union[LeaderboardEntry, _Mapping]] = ..., player: _Optional[_Union[_player_message_pb2.Player, _Mapping]] = ...) -> None: ...

class GetCurrentPlayerRankRequest(_message.Message):
    __slots__ = ("leaderboardCode",)
    LEADERBOARDCODE_FIELD_NUMBER: _ClassVar[int]
    leaderboardCode: str
    def __init__(self, leaderboardCode: _Optional[str] = ...) -> None: ...

class GetCurrentPlayerRankResponse(_message.Message):
    __slots__ = ("entry",)
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    entry: LeaderboardEntry
    def __init__(self, entry: _Optional[_Union[LeaderboardEntry, _Mapping]] = ...) -> None: ...

class GetPlayersLeaderboardRequest(_message.Message):
    __slots__ = ("leaderboardCode", "offset")
    LEADERBOARDCODE_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    leaderboardCode: str
    offset: _common_message_pb2.Offset
    def __init__(self, leaderboardCode: _Optional[str] = ..., offset: _Optional[_Union[_common_message_pb2.Offset, _Mapping]] = ...) -> None: ...

class GetPlayersLeaderboardResponse(_message.Message):
    __slots__ = ("entries", "totalCount")
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    TOTALCOUNT_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[PlayerLeaderboardEntry]
    totalCount: int
    def __init__(self, entries: _Optional[_Iterable[_Union[PlayerLeaderboardEntry, _Mapping]]] = ..., totalCount: _Optional[int] = ...) -> None: ...
