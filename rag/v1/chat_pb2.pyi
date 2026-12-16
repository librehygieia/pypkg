from common.v1 import time_pb2 as _time_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from tagger import tagger_pb2 as _tagger_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Chat(_message.Message):
    __slots__ = ("id", "name", "data", "created_at", "updated_at", "deleted_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    DELETED_AT_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    name: str
    data: _struct_pb2.Value
    created_at: _time_pb2.Time
    updated_at: _time_pb2.Time
    deleted_at: _time_pb2.Time
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., name: _Optional[str] = ..., data: _Optional[_Union[_struct_pb2.Value, _Mapping]] = ..., created_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., updated_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., deleted_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ...) -> None: ...

class ChatData(_message.Message):
    __slots__ = ("resource_id",)
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    resource_id: _uuid_pb2.UUID
    def __init__(self, resource_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ...) -> None: ...

class Message(_message.Message):
    __slots__ = ("id", "chat_id", "role", "content", "top_k", "created_at", "updated_at", "deleted_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CHAT_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    TOP_K_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    DELETED_AT_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    chat_id: _uuid_pb2.UUID
    role: str
    content: str
    top_k: int
    created_at: _time_pb2.Time
    updated_at: _time_pb2.Time
    deleted_at: _time_pb2.Time
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., chat_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., role: _Optional[str] = ..., content: _Optional[str] = ..., top_k: _Optional[int] = ..., created_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., updated_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., deleted_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ...) -> None: ...
