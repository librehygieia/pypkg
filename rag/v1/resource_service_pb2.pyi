from common.v1 import pagination_pb2 as _pagination_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from rag.v1 import resource_pb2 as _resource_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CreateResourceRequest(_message.Message):
    __slots__ = ("name", "type", "data")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    name: str
    type: _resource_pb2.ResourceType
    data: _resource_pb2.ResourceData
    def __init__(self, name: _Optional[str] = ..., type: _Optional[_Union[_resource_pb2.ResourceType, str]] = ..., data: _Optional[_Union[_resource_pb2.ResourceData, _Mapping]] = ...) -> None: ...

class CreateResourceResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteResourceRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class DeleteResourceResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListResourceRequest(_message.Message):
    __slots__ = ("pagination", "id", "name", "type")
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    pagination: _pagination_pb2.Pagination
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    name: str
    type: _resource_pb2.ResourceType
    def __init__(self, pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ..., id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ..., name: _Optional[str] = ..., type: _Optional[_Union[_resource_pb2.ResourceType, str]] = ...) -> None: ...

class ListResourceResponse(_message.Message):
    __slots__ = ("count", "data")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    count: int
    data: _containers.RepeatedCompositeFieldContainer[_resource_pb2.Resource]
    def __init__(self, count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[_resource_pb2.Resource, _Mapping]]] = ...) -> None: ...

class UpdateResourceRequest(_message.Message):
    __slots__ = ("id", "name", "data")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    name: str
    data: _resource_pb2.ResourceData
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., name: _Optional[str] = ..., data: _Optional[_Union[_resource_pb2.ResourceData, _Mapping]] = ...) -> None: ...

class UpdateResourceResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
