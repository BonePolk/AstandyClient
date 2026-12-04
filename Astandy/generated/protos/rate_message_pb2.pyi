import inventory_message_pb2 as _inventory_message_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RateContext(_message.Message):
    __slots__ = ("id", "data")
    ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    id: str
    data: str
    def __init__(self, id: _Optional[str] = ..., data: _Optional[str] = ...) -> None: ...

class GetLastRateGameRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetLastRateGameResponse(_message.Message):
    __slots__ = ("rate", "message", "internalData", "context", "timestampAskLater", "dontAskLater", "timestamp", "rateContexts", "reward")
    RATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    INTERNALDATA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMPASKLATER_FIELD_NUMBER: _ClassVar[int]
    DONTASKLATER_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    RATECONTEXTS_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    rate: int
    message: str
    internalData: str
    context: str
    timestampAskLater: int
    dontAskLater: bool
    timestamp: int
    rateContexts: _containers.RepeatedCompositeFieldContainer[RateContext]
    reward: _inventory_message_pb2.RewardInfo
    def __init__(self, rate: _Optional[int] = ..., message: _Optional[str] = ..., internalData: _Optional[str] = ..., context: _Optional[str] = ..., timestampAskLater: _Optional[int] = ..., dontAskLater: bool = ..., timestamp: _Optional[int] = ..., rateContexts: _Optional[_Iterable[_Union[RateContext, _Mapping]]] = ..., reward: _Optional[_Union[_inventory_message_pb2.RewardInfo, _Mapping]] = ...) -> None: ...

class RateGameRequest(_message.Message):
    __slots__ = ("rate", "message", "internalData", "context")
    RATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    INTERNALDATA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    rate: int
    message: str
    internalData: str
    context: str
    def __init__(self, rate: _Optional[int] = ..., message: _Optional[str] = ..., internalData: _Optional[str] = ..., context: _Optional[str] = ...) -> None: ...

class RateGameResponse(_message.Message):
    __slots__ = ("rate", "message", "internalData", "context", "timestamp", "reward")
    RATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    INTERNALDATA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    REWARD_FIELD_NUMBER: _ClassVar[int]
    rate: int
    message: str
    internalData: str
    context: str
    timestamp: int
    reward: _inventory_message_pb2.GivenReward
    def __init__(self, rate: _Optional[int] = ..., message: _Optional[str] = ..., internalData: _Optional[str] = ..., context: _Optional[str] = ..., timestamp: _Optional[int] = ..., reward: _Optional[_Union[_inventory_message_pb2.GivenReward, _Mapping]] = ...) -> None: ...

class AskLaterRequest(_message.Message):
    __slots__ = ("timestampAskLater", "internalData", "context")
    TIMESTAMPASKLATER_FIELD_NUMBER: _ClassVar[int]
    INTERNALDATA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    timestampAskLater: int
    internalData: str
    context: str
    def __init__(self, timestampAskLater: _Optional[int] = ..., internalData: _Optional[str] = ..., context: _Optional[str] = ...) -> None: ...

class AskLaterResponse(_message.Message):
    __slots__ = ("timestampAskLater", "internalData", "context", "timestamp")
    TIMESTAMPASKLATER_FIELD_NUMBER: _ClassVar[int]
    INTERNALDATA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    timestampAskLater: int
    internalData: str
    context: str
    timestamp: int
    def __init__(self, timestampAskLater: _Optional[int] = ..., internalData: _Optional[str] = ..., context: _Optional[str] = ..., timestamp: _Optional[int] = ...) -> None: ...

class DontAskLaterRequest(_message.Message):
    __slots__ = ("internalData", "context")
    INTERNALDATA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    internalData: str
    context: str
    def __init__(self, internalData: _Optional[str] = ..., context: _Optional[str] = ...) -> None: ...

class DontAskLaterResponse(_message.Message):
    __slots__ = ("dontAskLater", "internalData", "context", "timestamp")
    DONTASKLATER_FIELD_NUMBER: _ClassVar[int]
    INTERNALDATA_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    dontAskLater: bool
    internalData: str
    context: str
    timestamp: int
    def __init__(self, dontAskLater: bool = ..., internalData: _Optional[str] = ..., context: _Optional[str] = ..., timestamp: _Optional[int] = ...) -> None: ...
