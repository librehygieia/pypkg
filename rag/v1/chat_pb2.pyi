from common.v1 import time_pb2 as _time_pb2
from common.v1 import uuid_pb2 as _uuid_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Citation(_message.Message):
    __slots__ = ("document_id", "document_name", "chunk_id", "snippet", "score")
    DOCUMENT_ID_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_NAME_FIELD_NUMBER: _ClassVar[int]
    CHUNK_ID_FIELD_NUMBER: _ClassVar[int]
    SNIPPET_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    document_id: _uuid_pb2.UUID
    document_name: str
    chunk_id: str
    snippet: str
    score: float
    def __init__(self, document_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., document_name: _Optional[str] = ..., chunk_id: _Optional[str] = ..., snippet: _Optional[str] = ..., score: _Optional[float] = ...) -> None: ...

class AgentStep(_message.Message):
    __slots__ = ("step_name", "detail")
    STEP_NAME_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    step_name: str
    detail: str
    def __init__(self, step_name: _Optional[str] = ..., detail: _Optional[str] = ...) -> None: ...

class ChatRequest(_message.Message):
    __slots__ = ("conversation_id", "query", "document_ids", "top_k", "enable_agent_steps")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    TOP_K_FIELD_NUMBER: _ClassVar[int]
    ENABLE_AGENT_STEPS_FIELD_NUMBER: _ClassVar[int]
    conversation_id: _uuid_pb2.UUID
    query: str
    document_ids: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    top_k: int
    enable_agent_steps: bool
    def __init__(self, conversation_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., query: _Optional[str] = ..., document_ids: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ..., top_k: _Optional[int] = ..., enable_agent_steps: _Optional[bool] = ...) -> None: ...

class ChatResponse(_message.Message):
    __slots__ = ("message_id", "answer", "citations", "steps", "created_at")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    CITATIONS_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    message_id: _uuid_pb2.UUID
    answer: str
    citations: _containers.RepeatedCompositeFieldContainer[Citation]
    steps: _containers.RepeatedCompositeFieldContainer[AgentStep]
    created_at: _time_pb2.Time
    def __init__(self, message_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., answer: _Optional[str] = ..., citations: _Optional[_Iterable[_Union[Citation, _Mapping]]] = ..., steps: _Optional[_Iterable[_Union[AgentStep, _Mapping]]] = ..., created_at: _Optional[_Union[_time_pb2.Time, _Mapping]] = ...) -> None: ...

class ChatStreamRequest(_message.Message):
    __slots__ = ("conversation_id", "query", "document_ids", "top_k", "enable_agent_steps")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    TOP_K_FIELD_NUMBER: _ClassVar[int]
    ENABLE_AGENT_STEPS_FIELD_NUMBER: _ClassVar[int]
    conversation_id: _uuid_pb2.UUID
    query: str
    document_ids: _containers.RepeatedCompositeFieldContainer[_uuid_pb2.UUID]
    top_k: int
    enable_agent_steps: bool
    def __init__(self, conversation_id: _Optional[_Union[_uuid_pb2.UUID, _Mapping]] = ..., query: _Optional[str] = ..., document_ids: _Optional[_Iterable[_Union[_uuid_pb2.UUID, _Mapping]]] = ..., top_k: _Optional[int] = ..., enable_agent_steps: _Optional[bool] = ...) -> None: ...

class ChatStreamResponse(_message.Message):
    __slots__ = ("step", "delta_answer", "citation", "final_response")
    STEP_FIELD_NUMBER: _ClassVar[int]
    DELTA_ANSWER_FIELD_NUMBER: _ClassVar[int]
    CITATION_FIELD_NUMBER: _ClassVar[int]
    FINAL_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    step: AgentStep
    delta_answer: str
    citation: Citation
    final_response: ChatResponse
    def __init__(self, step: _Optional[_Union[AgentStep, _Mapping]] = ..., delta_answer: _Optional[str] = ..., citation: _Optional[_Union[Citation, _Mapping]] = ..., final_response: _Optional[_Union[ChatResponse, _Mapping]] = ...) -> None: ...
