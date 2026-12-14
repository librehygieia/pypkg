from common.v1 import pagination_pb2 as _pagination_pb2
from common.v1 import time_pb2 as _time_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DocumentStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DOCUMENT_STATUS_UNSPECIFIED: _ClassVar[DocumentStatus]
    DOCUMENT_STATUS_PENDING: _ClassVar[DocumentStatus]
    DOCUMENT_STATUS_PROCESSING: _ClassVar[DocumentStatus]
    DOCUMENT_STATUS_READY: _ClassVar[DocumentStatus]
    DOCUMENT_STATUS_FAILED: _ClassVar[DocumentStatus]
DOCUMENT_STATUS_UNSPECIFIED: DocumentStatus
DOCUMENT_STATUS_PENDING: DocumentStatus
DOCUMENT_STATUS_PROCESSING: DocumentStatus
DOCUMENT_STATUS_READY: DocumentStatus
DOCUMENT_STATUS_FAILED: DocumentStatus

class DocumentInfo(_message.Message):
    __slots__ = ("id", "file_name", "file_size", "status", "chunk_count", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_SIZE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CHUNK_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: _uuid_pb2.UUID
    file_name: str
    file_size: int
    status: DocumentStatus
    chunk_count: int
    created_at: _time_pb2.Time
    def __init__(self, id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., file_name: _Optional[str] = ..., file_size: _Optional[int] = ..., status: _Optional[_Union[DocumentStatus, str]] = ..., chunk_count: _Optional[int] = ..., created_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ...) -> None: ...

class ChunkMatch(_message.Message):
    __slots__ = ("document_id", "file_name", "chunk_id", "content", "score")
    DOCUMENT_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    CHUNK_ID_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    document_id: _uuid_pb2.UUID
    file_name: str
    chunk_id: str
    content: str
    score: float
    def __init__(self, document_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., file_name: _Optional[str] = ..., chunk_id: _Optional[str] = ..., content: _Optional[str] = ..., score: _Optional[float] = ...) -> None: ...

class UploadDocumentMeta(_message.Message):
    __slots__ = ("file_name", "file_size")
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_SIZE_FIELD_NUMBER: _ClassVar[int]
    file_name: str
    file_size: int
    def __init__(self, file_name: _Optional[str] = ..., file_size: _Optional[int] = ...) -> None: ...

class UploadDocumentRequest(_message.Message):
    __slots__ = ("meta", "chunk_data")
    META_FIELD_NUMBER: _ClassVar[int]
    CHUNK_DATA_FIELD_NUMBER: _ClassVar[int]
    meta: UploadDocumentMeta
    chunk_data: bytes
    def __init__(self, meta: _Optional[_Union[UploadDocumentMeta, _Mapping]] = ..., chunk_data: _Optional[bytes] = ...) -> None: ...

class UploadDocumentResponse(_message.Message):
    __slots__ = ("document",)
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    document: DocumentInfo
    def __init__(self, document: _Optional[_Union[DocumentInfo, _Mapping]] = ...) -> None: ...

class DeleteDocumentsRequest(_message.Message):
    __slots__ = ("document_ids",)
    DOCUMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    document_ids: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    def __init__(self, document_ids: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ...) -> None: ...

class DeleteDocumentsResponse(_message.Message):
    __slots__ = ("success", "deleted_count")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    DELETED_COUNT_FIELD_NUMBER: _ClassVar[int]
    success: bool
    deleted_count: int
    def __init__(self, success: _Optional[bool] = ..., deleted_count: _Optional[int] = ...) -> None: ...

class ListDocumentsRequest(_message.Message):
    __slots__ = ("pagination",)
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    pagination: _pagination_pb2.Pagination
    def __init__(self, pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ...) -> None: ...

class ListDocumentsResponse(_message.Message):
    __slots__ = ("count", "documents")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTS_FIELD_NUMBER: _ClassVar[int]
    count: int
    documents: _containers.RepeatedCompositeFieldContainer[DocumentInfo]
    def __init__(self, count: _Optional[int] = ..., documents: _Optional[_Iterable[_Union[DocumentInfo, _Mapping]]] = ...) -> None: ...

class QueryChunksRequest(_message.Message):
    __slots__ = ("query", "document_ids", "top_k", "pagination")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    TOP_K_FIELD_NUMBER: _ClassVar[int]
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    query: str
    document_ids: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    top_k: int
    pagination: _pagination_pb2.Pagination
    def __init__(self, query: _Optional[str] = ..., document_ids: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ..., top_k: _Optional[int] = ..., pagination: _Optional[_Union[_pagination_pb2.Pagination, _Mapping]] = ...) -> None: ...

class QueryChunksResponse(_message.Message):
    __slots__ = ("count", "matches")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    MATCHES_FIELD_NUMBER: _ClassVar[int]
    count: int
    matches: _containers.RepeatedCompositeFieldContainer[ChunkMatch]
    def __init__(self, count: _Optional[int] = ..., matches: _Optional[_Iterable[_Union[ChunkMatch, _Mapping]]] = ...) -> None: ...
