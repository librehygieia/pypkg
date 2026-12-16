from common.v1 import time_pb2 as _time_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from tagger import tagger_pb2 as _tagger_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CredentialType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CREDENTIAL_TYPE_UNSPECIFIED: _ClassVar[CredentialType]
    CREDENTIAL_TYPE_PASSWORD: _ClassVar[CredentialType]
CREDENTIAL_TYPE_UNSPECIFIED: CredentialType
CREDENTIAL_TYPE_PASSWORD: CredentialType

class User(_message.Message):
    __slots__ = ("id", "name", "created_at", "updated_at", "deleted_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    DELETED_AT_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    name: str
    created_at: _time_pb2.Time
    updated_at: _time_pb2.Time
    deleted_at: _time_pb2.Time
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., name: _Optional[str] = ..., created_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., updated_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., deleted_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ...) -> None: ...

class UserCredential(_message.Message):
    __slots__ = ("user_id", "type", "data", "created_at", "updated_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: _uuid_pb2.UUID
    type: CredentialType
    data: _struct_pb2.Value
    created_at: _time_pb2.Time
    updated_at: _time_pb2.Time
    def __init__(self, user_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., type: _Optional[_Union[CredentialType, str]] = ..., data: _Optional[_Union[_struct_pb2.Value, _Mapping]] = ..., created_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ..., updated_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ...) -> None: ...

class UserDetail(_message.Message):
    __slots__ = ("user", "user_credential")
    USER_FIELD_NUMBER: _ClassVar[int]
    USER_CREDENTIAL_FIELD_NUMBER: _ClassVar[int]
    user: User
    user_credential: _containers.RepeatedCompositeFieldContainer[UserCredential]
    def __init__(self, user: _Optional[_Union[User, _Mapping]] = ..., user_credential: _Optional[_Iterable[_Union[UserCredential, _Mapping]]] = ...) -> None: ...
