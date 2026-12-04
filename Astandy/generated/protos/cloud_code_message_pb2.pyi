from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ScriptExecutionState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCRIPT_EXECUTION_STATE_UNSPECIFIED: _ClassVar[ScriptExecutionState]
    SCRIPT_EXECUTION_STATE_CREATED: _ClassVar[ScriptExecutionState]
    SCRIPT_EXECUTION_STATE_RUNNING: _ClassVar[ScriptExecutionState]
    SCRIPT_EXECUTION_STATE_FINISHED: _ClassVar[ScriptExecutionState]
    SCRIPT_EXECUTION_STATE_FAILED: _ClassVar[ScriptExecutionState]
    SCRIPT_EXECUTION_STATE_TIMED_OUT: _ClassVar[ScriptExecutionState]
SCRIPT_EXECUTION_STATE_UNSPECIFIED: ScriptExecutionState
SCRIPT_EXECUTION_STATE_CREATED: ScriptExecutionState
SCRIPT_EXECUTION_STATE_RUNNING: ScriptExecutionState
SCRIPT_EXECUTION_STATE_FINISHED: ScriptExecutionState
SCRIPT_EXECUTION_STATE_FAILED: ScriptExecutionState
SCRIPT_EXECUTION_STATE_TIMED_OUT: ScriptExecutionState

class RunScriptRequest(_message.Message):
    __slots__ = ("scriptName", "request_id", "requestData")
    SCRIPTNAME_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTDATA_FIELD_NUMBER: _ClassVar[int]
    scriptName: str
    request_id: str
    requestData: ScriptJsonObject
    def __init__(self, scriptName: _Optional[str] = ..., request_id: _Optional[str] = ..., requestData: _Optional[_Union[ScriptJsonObject, _Mapping]] = ...) -> None: ...

class RunScriptResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: ScriptExecutionResult
    def __init__(self, result: _Optional[_Union[ScriptExecutionResult, _Mapping]] = ...) -> None: ...

class GetScriptExecutionRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetScriptExecutionResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: ScriptExecutionResult
    def __init__(self, result: _Optional[_Union[ScriptExecutionResult, _Mapping]] = ...) -> None: ...

class ScriptJsonObject(_message.Message):
    __slots__ = ("fields",)
    class FieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: ScriptJsonValue
        def __init__(self, key: _Optional[str] = ..., value: _Optional[_Union[ScriptJsonValue, _Mapping]] = ...) -> None: ...
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    fields: _containers.MessageMap[str, ScriptJsonValue]
    def __init__(self, fields: _Optional[_Mapping[str, ScriptJsonValue]] = ...) -> None: ...

class ScriptJsonValue(_message.Message):
    __slots__ = ("double_value", "int_value", "bool_value", "string_value", "object_value", "list_value")
    DOUBLE_VALUE_FIELD_NUMBER: _ClassVar[int]
    INT_VALUE_FIELD_NUMBER: _ClassVar[int]
    BOOL_VALUE_FIELD_NUMBER: _ClassVar[int]
    STRING_VALUE_FIELD_NUMBER: _ClassVar[int]
    OBJECT_VALUE_FIELD_NUMBER: _ClassVar[int]
    LIST_VALUE_FIELD_NUMBER: _ClassVar[int]
    double_value: float
    int_value: int
    bool_value: bool
    string_value: str
    object_value: ScriptJsonObject
    list_value: ScriptJsonList
    def __init__(self, double_value: _Optional[float] = ..., int_value: _Optional[int] = ..., bool_value: bool = ..., string_value: _Optional[str] = ..., object_value: _Optional[_Union[ScriptJsonObject, _Mapping]] = ..., list_value: _Optional[_Union[ScriptJsonList, _Mapping]] = ...) -> None: ...

class ScriptJsonList(_message.Message):
    __slots__ = ("values",)
    VALUES_FIELD_NUMBER: _ClassVar[int]
    values: _containers.RepeatedCompositeFieldContainer[ScriptJsonValue]
    def __init__(self, values: _Optional[_Iterable[_Union[ScriptJsonValue, _Mapping]]] = ...) -> None: ...

class ScriptExecutionResult(_message.Message):
    __slots__ = ("state", "responseStatus", "response")
    STATE_FIELD_NUMBER: _ClassVar[int]
    RESPONSESTATUS_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    state: ScriptExecutionState
    responseStatus: int
    response: ScriptJsonObject
    def __init__(self, state: _Optional[_Union[ScriptExecutionState, str]] = ..., responseStatus: _Optional[int] = ..., response: _Optional[_Union[ScriptJsonObject, _Mapping]] = ...) -> None: ...

class OnCustomPlayerEvent(_message.Message):
    __slots__ = ("name", "data")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    name: str
    data: ScriptJsonObject
    def __init__(self, name: _Optional[str] = ..., data: _Optional[_Union[ScriptJsonObject, _Mapping]] = ...) -> None: ...
