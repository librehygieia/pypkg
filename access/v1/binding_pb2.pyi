from common.v1 import uuid_pb2 as _uuid_pb2
from tagger import tagger_pb2 as _tagger_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Binding(_message.Message):
    __slots__ = ("id", "user_id", "role_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    user_id: _uuid_pb2.UUID
    role_id: _uuid_pb2.UUID
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., user_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., role_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ...) -> None: ...
