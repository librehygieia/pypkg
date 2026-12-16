from common.v1 import pagination_pb2 as _pagination_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from rag.v1 import chat_pb2 as _chat_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ChatRequest(_message.Message):
    __slots__ = ("msg",)
    MSG_FIELD_NUMBER: _ClassVar[int]
    msg: _chat_pb2.Message
    def __init__(self, msg: _Optional[_Union[_chat_pb2.Message, _Mapping]] = ...) -> None: ...

class ChatResponse(_message.Message):
    __slots__ = ("msg",)
    MSG_FIELD_NUMBER: _ClassVar[int]
    msg: _chat_pb2.Message
    def __init__(self, msg: _Optional[_Union[_chat_pb2.Message, _Mapping]] = ...) -> None: ...

class CreateChatRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CreateChatResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteChatRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ...) -> None: ...

class DeleteChatResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListChatRequest(_message.Message):
    __slots__ = ("pagination", "id")
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    pagination: _pagination_pb2.Pagination
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ..., id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class ListChatResponse(_message.Message):
    __slots__ = ("count", "data")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    count: int
    data: _containers.RepeatedCompositeFieldContainer[_chat_pb2.Chat]
    def __init__(self, count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[_chat_pb2.Chat, _Mapping]]] = ...) -> None: ...
