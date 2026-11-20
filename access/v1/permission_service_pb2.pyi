from access.v1 import permission_pb2 as _permission_pb2
from common.v1 import pagination_pb2 as _pagination_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ListPermissionRequest(_message.Message):
    __slots__ = ("pagination", "id")
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    pagination: _pagination_pb2.Pagination
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ..., id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class ListPermissionResponse(_message.Message):
    __slots__ = ("count", "data")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    count: int
    data: _containers.RepeatedCompositeFieldContainer[_permission_pb2.Permission]
    def __init__(self, count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[_permission_pb2.Permission, _Mapping]]] = ...) -> None: ...

class CreatePermissionRequest(_message.Message):
    __slots__ = ("resource", "action")
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    resource: str
    action: str
    def __init__(self, resource: _Optional[str] = ..., action: _Optional[str] = ...) -> None: ...

class CreatePermissionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdatePermissionRequest(_message.Message):
    __slots__ = ("id", "resource", "action")
    ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    resource: str
    action: str
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., resource: _Optional[str] = ..., action: _Optional[str] = ...) -> None: ...

class UpdatePermissionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeletePermissionRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class DeletePermissionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
