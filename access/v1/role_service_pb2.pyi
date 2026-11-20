from access.v1 import role_pb2 as _role_pb2
from common.v1 import pagination_pb2 as _pagination_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ListRoleRequest(_message.Message):
    __slots__ = ("pagination", "id")
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    pagination: _pagination_pb2.Pagination
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ..., id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class ListRoleResponse(_message.Message):
    __slots__ = ("count", "data")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    count: int
    data: _containers.RepeatedCompositeFieldContainer[_role_pb2.Role]
    def __init__(self, count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[_role_pb2.Role, _Mapping]]] = ...) -> None: ...

class CreateRoleRequest(_message.Message):
    __slots__ = ("name", "permission_ids")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PERMISSION_IDS_FIELD_NUMBER: _ClassVar[int]
    name: str
    permission_ids: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, name: _Optional[str] = ..., permission_ids: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class CreateRoleResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateRoleRequest(_message.Message):
    __slots__ = ("id", "name", "permission_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PERMISSION_IDS_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    name: str
    permission_ids: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., name: _Optional[str] = ..., permission_ids: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class UpdateRoleResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteRoleRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class DeleteRoleResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
