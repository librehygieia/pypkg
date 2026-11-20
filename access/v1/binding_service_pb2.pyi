from access.v1 import binding_pb2 as _binding_pb2
from common.v1 import pagination_pb2 as _pagination_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ListBindingRequest(_message.Message):
    __slots__ = ("pagination", "id")
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    pagination: _pagination_pb2.Pagination
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ..., id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class ListBindingResponse(_message.Message):
    __slots__ = ("count", "data")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    count: int
    data: _containers.RepeatedCompositeFieldContainer[_binding_pb2.Binding]
    def __init__(self, count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[_binding_pb2.Binding, _Mapping]]] = ...) -> None: ...

class CreateBindingRequest(_message.Message):
    __slots__ = ("user_id", "role_id")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.UUID
    role_id: _uuid_pb2.UUID
    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., role_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ...) -> None: ...

class CreateBindingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateBindingRequest(_message.Message):
    __slots__ = ("id", "user_id", "role_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    user_id: _uuid_pb2.UUID
    role_id: _uuid_pb2.UUID
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., user_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., role_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ...) -> None: ...

class UpdateBindingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteBindingRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class DeleteBindingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
