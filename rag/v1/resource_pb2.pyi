from common.v1 import time_pb2 as _time_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from tagger import tagger_pb2 as _tagger_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ResourceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RESOURCE_TYPE_UNSPECIFIED: _ClassVar[ResourceType]
    RESOURCE_TYPE_SNIPPET: _ClassVar[ResourceType]
    RESOURCE_TYPE_DOCUMENT: _ClassVar[ResourceType]
RESOURCE_TYPE_UNSPECIFIED: ResourceType
RESOURCE_TYPE_SNIPPET: ResourceType
RESOURCE_TYPE_DOCUMENT: ResourceType

class Resource(_message.Message):
    __slots__ = ("id", "name", "type", "data", "created_at", "updated_at", "deleted_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    DELETED_AT_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    name: str
    type: ResourceType
    data: ResourceData
    created_at: _time_pb2.Time
    updated_at: _time_pb2.Time
    deleted_at: _time_pb2.Time
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., name: _Optional[str] = ..., type: _Optional[_Union[ResourceType, str]] = ..., data: _Optional[_Union[ResourceData, _Mapping]] = ..., created_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., updated_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., deleted_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ...) -> None: ...

class ResourceData(_message.Message):
    __slots__ = ("key", "content")
    KEY_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    key: str
    content: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, key: _Optional[str] = ..., content: _Optional[_Iterable[str]] = ...) -> None: ...
