import common_message_pb2 as _common_message_pb2
import inventory_message_pb2 as _inventory_message_pb2
import challenges_message_pb2 as _challenges_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProgressGameEventType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Unspecified: _ClassVar[ProgressGameEventType]
    GamePassBought: _ClassVar[ProgressGameEventType]
    EventPointsBought: _ClassVar[ProgressGameEventType]
    GamePassAndEventPointsBought: _ClassVar[ProgressGameEventType]
    ReferralPointsReceived: _ClassVar[ProgressGameEventType]
Unspecified: ProgressGameEventType
GamePassBought: ProgressGameEventType
EventPointsBought: ProgressGameEventType
GamePassAndEventPointsBought: ProgressGameEventType
ReferralPointsReceived: ProgressGameEventType

class GamePass(_message.Message):
    __slots__ = ("id", "code", "keyItemDefinitionId", "levels", "currentLevel", "levelsToClaimReward")
    ID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    KEYITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    CURRENTLEVEL_FIELD_NUMBER: _ClassVar[int]
    LEVELSTOCLAIMREWARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    code: str
    keyItemDefinitionId: int
    levels: _containers.RepeatedCompositeFieldContainer[GamePassLevel]
    currentLevel: int
    levelsToClaimReward: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, id: _Optional[str] = ..., code: _Optional[str] = ..., keyItemDefinitionId: _Optional[int] = ..., levels: _Optional[_Iterable[_Union[GamePassLevel, _Mapping]]] = ..., currentLevel: _Optional[int] = ..., levelsToClaimReward: _Optional[_Iterable[int]] = ...) -> None: ...

class GamePassDefinition(_message.Message):
    __slots__ = ("id", "code", "keyItemDefinitionId", "levels")
    ID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    KEYITEMDEFINITIONID_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    id: str
    code: str
    keyItemDefinitionId: int
    levels: _containers.RepeatedCompositeFieldContainer[GamePassLevel]
    def __init__(self, id: _Optional[str] = ..., code: _Optional[str] = ..., keyItemDefinitionId: _Optional[int] = ..., levels: _Optional[_Iterable[_Union[GamePassLevel, _Mapping]]] = ...) -> None: ...

class GamePassLevel(_message.Message):
    __slots__ = ("level", "minPoints", "reward", "reoccurringPoints")
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    MINPOINTS_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    REOCCURRINGPOINTS_FIELD_NUMBER: _ClassVar[int]
    level: int
    minPoints: int
    reward: _inventory_message_pb2.RewardInfo
    reoccurringPoints: int
    def __init__(self, level: _Optional[int] = ..., minPoints: _Optional[int] = ..., reward: _Optional[_Union[_inventory_message_pb2.RewardInfo, _Mapping]] = ..., reoccurringPoints: _Optional[int] = ...) -> None: ...

class GamePassProgress(_message.Message):
    __slots__ = ("id", "currentLevel", "levelsToClaimReward")
    ID_FIELD_NUMBER: _ClassVar[int]
    CURRENTLEVEL_FIELD_NUMBER: _ClassVar[int]
    LEVELSTOCLAIMREWARD_FIELD_NUMBER: _ClassVar[int]
    id: str
    currentLevel: int
    levelsToClaimReward: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, id: _Optional[str] = ..., currentLevel: _Optional[int] = ..., levelsToClaimReward: _Optional[_Iterable[int]] = ...) -> None: ...

class CurrentGameEvent(_message.Message):
    __slots__ = ("id", "code", "dateSince", "dateUntil", "durationDays", "gamePasses", "points", "currentDay", "settings", "title", "action", "isProgressShared")
    ID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    DATESINCE_FIELD_NUMBER: _ClassVar[int]
    DATEUNTIL_FIELD_NUMBER: _ClassVar[int]
    DURATIONDAYS_FIELD_NUMBER: _ClassVar[int]
    GAMEPASSES_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    CURRENTDAY_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    ISPROGRESSSHARED_FIELD_NUMBER: _ClassVar[int]
    id: str
    code: str
    dateSince: int
    dateUntil: int
    durationDays: int
    gamePasses: _containers.RepeatedCompositeFieldContainer[GamePass]
    points: int
    currentDay: int
    settings: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.Property]
    title: _common_message_pb2.LocalizedTitle
    action: str
    isProgressShared: bool
    def __init__(self, id: _Optional[str] = ..., code: _Optional[str] = ..., dateSince: _Optional[int] = ..., dateUntil: _Optional[int] = ..., durationDays: _Optional[int] = ..., gamePasses: _Optional[_Iterable[_Union[GamePass, _Mapping]]] = ..., points: _Optional[int] = ..., currentDay: _Optional[int] = ..., settings: _Optional[_Iterable[_Union[_common_message_pb2.Property, _Mapping]]] = ..., title: _Optional[_Union[_common_message_pb2.LocalizedTitle, _Mapping]] = ..., action: _Optional[str] = ..., isProgressShared: bool = ...) -> None: ...

class GameEventDefinition(_message.Message):
    __slots__ = ("id", "code", "dateSince", "dateUntil", "durationDays", "gamePasses", "challenges", "settings", "title", "action", "isProgressShared")
    ID_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    DATESINCE_FIELD_NUMBER: _ClassVar[int]
    DATEUNTIL_FIELD_NUMBER: _ClassVar[int]
    DURATIONDAYS_FIELD_NUMBER: _ClassVar[int]
    GAMEPASSES_FIELD_NUMBER: _ClassVar[int]
    CHALLENGES_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    ISPROGRESSSHARED_FIELD_NUMBER: _ClassVar[int]
    id: str
    code: str
    dateSince: int
    dateUntil: int
    durationDays: int
    gamePasses: _containers.RepeatedCompositeFieldContainer[GamePassDefinition]
    challenges: _containers.RepeatedCompositeFieldContainer[_challenges_message_pb2.ChallengeDefinition]
    settings: _containers.RepeatedCompositeFieldContainer[_common_message_pb2.Property]
    title: _common_message_pb2.LocalizedTitle
    action: str
    isProgressShared: bool
    def __init__(self, id: _Optional[str] = ..., code: _Optional[str] = ..., dateSince: _Optional[int] = ..., dateUntil: _Optional[int] = ..., durationDays: _Optional[int] = ..., gamePasses: _Optional[_Iterable[_Union[GamePassDefinition, _Mapping]]] = ..., challenges: _Optional[_Iterable[_Union[_challenges_message_pb2.ChallengeDefinition, _Mapping]]] = ..., settings: _Optional[_Iterable[_Union[_common_message_pb2.Property, _Mapping]]] = ..., title: _Optional[_Union[_common_message_pb2.LocalizedTitle, _Mapping]] = ..., action: _Optional[str] = ..., isProgressShared: bool = ...) -> None: ...

class GameEventProgress(_message.Message):
    __slots__ = ("id", "points", "gamePassProgresses", "challengeProgresses", "currentDay")
    ID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    GAMEPASSPROGRESSES_FIELD_NUMBER: _ClassVar[int]
    CHALLENGEPROGRESSES_FIELD_NUMBER: _ClassVar[int]
    CURRENTDAY_FIELD_NUMBER: _ClassVar[int]
    id: str
    points: int
    gamePassProgresses: _containers.RepeatedCompositeFieldContainer[GamePassProgress]
    challengeProgresses: _containers.RepeatedCompositeFieldContainer[_challenges_message_pb2.ChallengeProgress]
    currentDay: int
    def __init__(self, id: _Optional[str] = ..., points: _Optional[int] = ..., gamePassProgresses: _Optional[_Iterable[_Union[GamePassProgress, _Mapping]]] = ..., challengeProgresses: _Optional[_Iterable[_Union[_challenges_message_pb2.ChallengeProgress, _Mapping]]] = ..., currentDay: _Optional[int] = ...) -> None: ...

class GetCachedPlayerGameEventsRequest(_message.Message):
    __slots__ = ("lastUpdated",)
    LASTUPDATED_FIELD_NUMBER: _ClassVar[int]
    lastUpdated: str
    def __init__(self, lastUpdated: _Optional[str] = ...) -> None: ...

class GetCachedPlayerGameEventsResponse(_message.Message):
    __slots__ = ("gameEvents", "lastUpdated", "msUntilRefresh")
    GAMEEVENTS_FIELD_NUMBER: _ClassVar[int]
    LASTUPDATED_FIELD_NUMBER: _ClassVar[int]
    MSUNTILREFRESH_FIELD_NUMBER: _ClassVar[int]
    gameEvents: _containers.RepeatedCompositeFieldContainer[GameEventDefinition]
    lastUpdated: str
    msUntilRefresh: int
    def __init__(self, gameEvents: _Optional[_Iterable[_Union[GameEventDefinition, _Mapping]]] = ..., lastUpdated: _Optional[str] = ..., msUntilRefresh: _Optional[int] = ...) -> None: ...

class GetPlayerGameEventsProgressesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPlayerGameEventsProgressesResponse(_message.Message):
    __slots__ = ("gameEventsProgresses",)
    GAMEEVENTSPROGRESSES_FIELD_NUMBER: _ClassVar[int]
    gameEventsProgresses: _containers.RepeatedCompositeFieldContainer[GameEventProgress]
    def __init__(self, gameEventsProgresses: _Optional[_Iterable[_Union[GameEventProgress, _Mapping]]] = ...) -> None: ...

class GetPlayerGameEventProgressRequest(_message.Message):
    __slots__ = ("gameEventId",)
    GAMEEVENTID_FIELD_NUMBER: _ClassVar[int]
    gameEventId: str
    def __init__(self, gameEventId: _Optional[str] = ...) -> None: ...

class GetPlayerGameEventProgressResponse(_message.Message):
    __slots__ = ("gameEventsProgress",)
    GAMEEVENTSPROGRESS_FIELD_NUMBER: _ClassVar[int]
    gameEventsProgress: GameEventProgress
    def __init__(self, gameEventsProgress: _Optional[_Union[GameEventProgress, _Mapping]] = ...) -> None: ...

class GetCurrentGameEventsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetCurrentGameEventsResponse(_message.Message):
    __slots__ = ("gameEvents",)
    GAMEEVENTS_FIELD_NUMBER: _ClassVar[int]
    gameEvents: _containers.RepeatedCompositeFieldContainer[CurrentGameEvent]
    def __init__(self, gameEvents: _Optional[_Iterable[_Union[CurrentGameEvent, _Mapping]]] = ...) -> None: ...

class GetCurrentGameEventsByServerRequest(_message.Message):
    __slots__ = ("gameVersion",)
    GAMEVERSION_FIELD_NUMBER: _ClassVar[int]
    gameVersion: str
    def __init__(self, gameVersion: _Optional[str] = ...) -> None: ...

class GetCurrentGameEventsByServerResponse(_message.Message):
    __slots__ = ("gameEvents",)
    GAMEEVENTS_FIELD_NUMBER: _ClassVar[int]
    gameEvents: _containers.RepeatedCompositeFieldContainer[CurrentGameEvent]
    def __init__(self, gameEvents: _Optional[_Iterable[_Union[CurrentGameEvent, _Mapping]]] = ...) -> None: ...

class GetPlayerCurrentGameEventsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetPlayerCurrentGameEventsResponse(_message.Message):
    __slots__ = ("gameEvents", "msUntilRefresh")
    GAMEEVENTS_FIELD_NUMBER: _ClassVar[int]
    MSUNTILREFRESH_FIELD_NUMBER: _ClassVar[int]
    gameEvents: _containers.RepeatedCompositeFieldContainer[CurrentGameEvent]
    msUntilRefresh: int
    def __init__(self, gameEvents: _Optional[_Iterable[_Union[CurrentGameEvent, _Mapping]]] = ..., msUntilRefresh: _Optional[int] = ...) -> None: ...

class GetAllChallengesByServerRequest(_message.Message):
    __slots__ = ("gameEventIds",)
    GAMEEVENTIDS_FIELD_NUMBER: _ClassVar[int]
    gameEventIds: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, gameEventIds: _Optional[_Iterable[str]] = ...) -> None: ...

class GetAllChallengesByServerResponse(_message.Message):
    __slots__ = ("challenges",)
    CHALLENGES_FIELD_NUMBER: _ClassVar[int]
    challenges: _containers.RepeatedCompositeFieldContainer[_challenges_message_pb2.CurrentChallenge]
    def __init__(self, challenges: _Optional[_Iterable[_Union[_challenges_message_pb2.CurrentChallenge, _Mapping]]] = ...) -> None: ...

class ProgressGameEventRequest(_message.Message):
    __slots__ = ("gameEventId", "points")
    GAMEEVENTID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    gameEventId: str
    points: int
    def __init__(self, gameEventId: _Optional[str] = ..., points: _Optional[int] = ...) -> None: ...

class ClaimSpecificLevelRewardRequest(_message.Message):
    __slots__ = ("gameEventId", "passId", "level")
    GAMEEVENTID_FIELD_NUMBER: _ClassVar[int]
    PASSID_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    gameEventId: str
    passId: str
    level: int
    def __init__(self, gameEventId: _Optional[str] = ..., passId: _Optional[str] = ..., level: _Optional[int] = ...) -> None: ...

class ClaimAllRewardsOfSpecificPasses(_message.Message):
    __slots__ = ("gameEventId", "passId")
    GAMEEVENTID_FIELD_NUMBER: _ClassVar[int]
    PASSID_FIELD_NUMBER: _ClassVar[int]
    gameEventId: str
    passId: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, gameEventId: _Optional[str] = ..., passId: _Optional[_Iterable[str]] = ...) -> None: ...

class ClaimRewardsResponse(_message.Message):
    __slots__ = ("reward",)
    REWARD_FIELD_NUMBER: _ClassVar[int]
    reward: _inventory_message_pb2.GivenReward
    def __init__(self, reward: _Optional[_Union[_inventory_message_pb2.GivenReward, _Mapping]] = ...) -> None: ...

class ProgressGameEventResponse(_message.Message):
    __slots__ = ("points", "levels", "reward")
    class LevelsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    POINTS_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    points: int
    levels: _containers.ScalarMap[str, int]
    reward: _inventory_message_pb2.GivenReward
    def __init__(self, points: _Optional[int] = ..., levels: _Optional[_Mapping[str, int]] = ..., reward: _Optional[_Union[_inventory_message_pb2.GivenReward, _Mapping]] = ...) -> None: ...

class ProgressGameEventByServerRequest(_message.Message):
    __slots__ = ("gpid", "gameEventId", "points")
    GPID_FIELD_NUMBER: _ClassVar[int]
    GAMEEVENTID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    gameEventId: str
    points: int
    def __init__(self, gpid: _Optional[str] = ..., gameEventId: _Optional[str] = ..., points: _Optional[int] = ...) -> None: ...

class ProgressGameEventByServerResponse(_message.Message):
    __slots__ = ("points", "levels", "reward")
    class LevelsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    POINTS_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    points: int
    levels: _containers.ScalarMap[str, int]
    reward: _inventory_message_pb2.GivenReward
    def __init__(self, points: _Optional[int] = ..., levels: _Optional[_Mapping[str, int]] = ..., reward: _Optional[_Union[_inventory_message_pb2.GivenReward, _Mapping]] = ...) -> None: ...

class ProgressGameEventsByServerRequest(_message.Message):
    __slots__ = ("requests",)
    REQUESTS_FIELD_NUMBER: _ClassVar[int]
    requests: _containers.RepeatedCompositeFieldContainer[ProgressGameEventByServerRequest]
    def __init__(self, requests: _Optional[_Iterable[_Union[ProgressGameEventByServerRequest, _Mapping]]] = ...) -> None: ...

class ProgressGameEventsByServerResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[ProgressGameEventsByServerResult]
    def __init__(self, results: _Optional[_Iterable[_Union[ProgressGameEventsByServerResult, _Mapping]]] = ...) -> None: ...

class ProgressGameEventsByServerResult(_message.Message):
    __slots__ = ("gpid", "success", "result")
    GPID_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    gpid: str
    success: bool
    result: ProgressGameEventByServerResponse
    def __init__(self, gpid: _Optional[str] = ..., success: bool = ..., result: _Optional[_Union[ProgressGameEventByServerResponse, _Mapping]] = ...) -> None: ...

class OnGamePassChangedEvent(_message.Message):
    __slots__ = ("eventId", "points", "levels", "reward", "levelsToClaimReward")
    class LevelsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    class LevelsToClaimRewardEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: _challenges_message_pb2.ListOfLevelsToClaimReward
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[_challenges_message_pb2.ListOfLevelsToClaimReward, _Mapping]] = ...) -> None: ...
    EVENTID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    LEVELSTOCLAIMREWARD_FIELD_NUMBER: _ClassVar[int]
    eventId: str
    points: int
    levels: _containers.ScalarMap[str, int]
    reward: _inventory_message_pb2.GivenReward
    levelsToClaimReward: _containers.MessageMap[str, _challenges_message_pb2.ListOfLevelsToClaimReward]
    def __init__(self, eventId: _Optional[str] = ..., points: _Optional[int] = ..., levels: _Optional[_Mapping[str, int]] = ..., reward: _Optional[_Union[_inventory_message_pb2.GivenReward, _Mapping]] = ..., levelsToClaimReward: _Optional[_Mapping[str, _challenges_message_pb2.ListOfLevelsToClaimReward]] = ...) -> None: ...

class OnProgressGameEvent(_message.Message):
    __slots__ = ("eventId", "points", "levels", "reward", "context", "levelsToClaimReward")
    class LevelsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    class LevelsToClaimRewardEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: _challenges_message_pb2.ListOfLevelsToClaimReward
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[_challenges_message_pb2.ListOfLevelsToClaimReward, _Mapping]] = ...) -> None: ...
    EVENTID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    LEVELSTOCLAIMREWARD_FIELD_NUMBER: _ClassVar[int]
    eventId: str
    points: int
    levels: _containers.ScalarMap[str, int]
    reward: _inventory_message_pb2.GivenReward
    context: ProgressGameEventContext
    levelsToClaimReward: _containers.MessageMap[str, _challenges_message_pb2.ListOfLevelsToClaimReward]
    def __init__(self, eventId: _Optional[str] = ..., points: _Optional[int] = ..., levels: _Optional[_Mapping[str, int]] = ..., reward: _Optional[_Union[_inventory_message_pb2.GivenReward, _Mapping]] = ..., context: _Optional[_Union[ProgressGameEventContext, _Mapping]] = ..., levelsToClaimReward: _Optional[_Mapping[str, _challenges_message_pb2.ListOfLevelsToClaimReward]] = ...) -> None: ...

class OnProgressSharedGameEvent(_message.Message):
    __slots__ = ("eventId", "points")
    EVENTID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    eventId: str
    points: int
    def __init__(self, eventId: _Optional[str] = ..., points: _Optional[int] = ...) -> None: ...

class OnSharedGameEventLevelAchieved(_message.Message):
    __slots__ = ("eventId", "points", "levels", "levelsToClaimReward")
    class LevelsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    class LevelsToClaimRewardEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: _challenges_message_pb2.ListOfLevelsToClaimReward
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[_challenges_message_pb2.ListOfLevelsToClaimReward, _Mapping]] = ...) -> None: ...
    EVENTID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    LEVELS_FIELD_NUMBER: _ClassVar[int]
    LEVELSTOCLAIMREWARD_FIELD_NUMBER: _ClassVar[int]
    eventId: str
    points: int
    levels: _containers.ScalarMap[str, int]
    levelsToClaimReward: _containers.MessageMap[str, _challenges_message_pb2.ListOfLevelsToClaimReward]
    def __init__(self, eventId: _Optional[str] = ..., points: _Optional[int] = ..., levels: _Optional[_Mapping[str, int]] = ..., levelsToClaimReward: _Optional[_Mapping[str, _challenges_message_pb2.ListOfLevelsToClaimReward]] = ...) -> None: ...

class ProgressGameEventContext(_message.Message):
    __slots__ = ("type",)
    TYPE_FIELD_NUMBER: _ClassVar[int]
    type: ProgressGameEventType
    def __init__(self, type: _Optional[_Union[ProgressGameEventType, str]] = ...) -> None: ...
