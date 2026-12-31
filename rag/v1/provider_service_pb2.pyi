from common.v1 import pagination_pb2 as _pagination_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from rag.v1 import provider_pb2 as _provider_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CreateProviderRequest(_message.Message):
    __slots__ = ("enabled", "type", "name", "key", "endpoint", "model")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    ENDPOINT_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    type: _provider_pb2.ProviderType
    name: str
    key: str
    endpoint: str
    model: _containers.RepeatedCompositeFieldContainer[_provider_pb2.Model]
    def __init__(self, enabled: _Optional[bool] = ..., type: _Optional[_Union[_provider_pb2.ProviderType, str]] = ..., name: _Optional[str] = ..., key: _Optional[str] = ..., endpoint: _Optional[str] = ..., model: _Optional[_Iterable[_Union[_provider_pb2.Model, _Mapping]]] = ...) -> None: ...

class CreateProviderResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateProviderRequest(_message.Message):
    __slots__ = ("id", "enabled", "type", "name", "key", "endpoint", "model")
    ID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    ENDPOINT_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    enabled: bool
    type: _provider_pb2.ProviderType
    name: str
    key: str
    endpoint: str
    model: _containers.RepeatedCompositeFieldContainer[_provider_pb2.Model]
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., enabled: _Optional[bool] = ..., type: _Optional[_Union[_provider_pb2.ProviderType, str]] = ..., name: _Optional[str] = ..., key: _Optional[str] = ..., endpoint: _Optional[str] = ..., model: _Optional[_Iterable[_Union[_provider_pb2.Model, _Mapping]]] = ...) -> None: ...

class UpdateProviderResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteProviderRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class DeleteProviderResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListProviderRequest(_message.Message):
    __slots__ = ("pagination", "id", "type", "enabled", "name")
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    pagination: _pagination_pb2.Pagination
    id: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    type: _provider_pb2.ProviderType
    enabled: bool
    name: str
    def __init__(self, pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ..., id: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ..., type: _Optional[_Union[_provider_pb2.ProviderType, str]] = ..., enabled: _Optional[bool] = ..., name: _Optional[str] = ...) -> None: ...

class ListProviderResponse(_message.Message):
    __slots__ = ("count", "data")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    count: int
    data: _containers.RepeatedCompositeFieldContainer[_provider_pb2.Provider]
    def __init__(self, count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[_provider_pb2.Provider, _Mapping]]] = ...) -> None: ...
