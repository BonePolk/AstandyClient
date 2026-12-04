from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MatchmakingFailCause(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Unknown: _ClassVar[MatchmakingFailCause]
    GroupWaitTimeout: _ClassVar[MatchmakingFailCause]
    GroupMemberDisconnected: _ClassVar[MatchmakingFailCause]
    GroupMemberNotConfirmed: _ClassVar[MatchmakingFailCause]
    GroupMemberIsNotOneClan: _ClassVar[MatchmakingFailCause]
    GroupMembersMmrDifferenceTooBig: _ClassVar[MatchmakingFailCause]
Unknown: MatchmakingFailCause
GroupWaitTimeout: MatchmakingFailCause
GroupMemberDisconnected: MatchmakingFailCause
GroupMemberNotConfirmed: MatchmakingFailCause
GroupMemberIsNotOneClan: MatchmakingFailCause
GroupMembersMmrDifferenceTooBig: MatchmakingFailCause

class HandshakeMessage(_message.Message):
    __slots__ = ("ticket",)
    TICKET_FIELD_NUMBER: _ClassVar[int]
    ticket: str
    def __init__(self, ticket: _Optional[str] = ...) -> None: ...

class HandshakeResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MatchmakingRequest(_message.Message):
    __slots__ = ("gameMode", "region", "filter", "groupId", "groupSize")
    GAMEMODE_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    GROUPID_FIELD_NUMBER: _ClassVar[int]
    GROUPSIZE_FIELD_NUMBER: _ClassVar[int]
    gameMode: str
    region: _containers.RepeatedScalarFieldContainer[str]
    filter: Filter
    groupId: str
    groupSize: int
    def __init__(self, gameMode: _Optional[str] = ..., region: _Optional[_Iterable[str]] = ..., filter: _Optional[_Union[Filter, _Mapping]] = ..., groupId: _Optional[str] = ..., groupSize: _Optional[int] = ...) -> None: ...

class Filter(_message.Message):
    __slots__ = ("conditions",)
    CONDITIONS_FIELD_NUMBER: _ClassVar[int]
    conditions: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, conditions: _Optional[_Iterable[str]] = ...) -> None: ...

class OnMatchmakingFailEvent(_message.Message):
    __slots__ = ("cause", "message", "group")
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    cause: MatchmakingFailCause
    message: str
    group: Group
    def __init__(self, cause: _Optional[_Union[MatchmakingFailCause, str]] = ..., message: _Optional[str] = ..., group: _Optional[_Union[Group, _Mapping]] = ...) -> None: ...

class OnPlayersConfirmedEvent(_message.Message):
    __slots__ = ("matchGroup", "newConfirmedPlayers")
    MATCHGROUP_FIELD_NUMBER: _ClassVar[int]
    NEWCONFIRMEDPLAYERS_FIELD_NUMBER: _ClassVar[int]
    matchGroup: MatchGroup
    newConfirmedPlayers: _containers.RepeatedCompositeFieldContainer[Player]
    def __init__(self, matchGroup: _Optional[_Union[MatchGroup, _Mapping]] = ..., newConfirmedPlayers: _Optional[_Iterable[_Union[Player, _Mapping]]] = ...) -> None: ...

class OnMatchmakingProgressEvent(_message.Message):
    __slots__ = ("taskId", "matchGroup")
    TASKID_FIELD_NUMBER: _ClassVar[int]
    MATCHGROUP_FIELD_NUMBER: _ClassVar[int]
    taskId: int
    matchGroup: MatchGroup
    def __init__(self, taskId: _Optional[int] = ..., matchGroup: _Optional[_Union[MatchGroup, _Mapping]] = ...) -> None: ...

class OnMatchmakingDoneEvent(_message.Message):
    __slots__ = ("id", "matchGroup")
    ID_FIELD_NUMBER: _ClassVar[int]
    MATCHGROUP_FIELD_NUMBER: _ClassVar[int]
    id: str
    matchGroup: MatchGroup
    def __init__(self, id: _Optional[str] = ..., matchGroup: _Optional[_Union[MatchGroup, _Mapping]] = ...) -> None: ...

class MatchGroup(_message.Message):
    __slots__ = ("teams", "filterCondition", "region")
    TEAMS_FIELD_NUMBER: _ClassVar[int]
    FILTERCONDITION_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    teams: _containers.RepeatedCompositeFieldContainer[TeamGroup]
    filterCondition: str
    region: str
    def __init__(self, teams: _Optional[_Iterable[_Union[TeamGroup, _Mapping]]] = ..., filterCondition: _Optional[str] = ..., region: _Optional[str] = ...) -> None: ...

class TeamGroup(_message.Message):
    __slots__ = ("groups",)
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[Group]
    def __init__(self, groups: _Optional[_Iterable[_Union[Group, _Mapping]]] = ...) -> None: ...

class Group(_message.Message):
    __slots__ = ("players",)
    PLAYERS_FIELD_NUMBER: _ClassVar[int]
    players: _containers.RepeatedCompositeFieldContainer[Player]
    def __init__(self, players: _Optional[_Iterable[_Union[Player, _Mapping]]] = ...) -> None: ...

class Player(_message.Message):
    __slots__ = ("id", "name", "online", "confirmed", "clanId")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ONLINE_FIELD_NUMBER: _ClassVar[int]
    CONFIRMED_FIELD_NUMBER: _ClassVar[int]
    CLANID_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    online: bool
    confirmed: bool
    clanId: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., online: bool = ..., confirmed: bool = ..., clanId: _Optional[str] = ...) -> None: ...
