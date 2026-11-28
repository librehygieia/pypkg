# -*- coding: utf-8 -*-
from __future__ import annotations
import uuid as _uuid
import fastuuid7 as _uuid_v7
from pypkg.common.v1 import uuid_pb2

__all__ = ("new_UUID", "from_string", "from_UUID", "as_UUID", "UUID_string")

def new_UUID() -> uuid_pb2.UUID:
    u = uuid_pb2.UUID()
    from_UUID(u, _uuid_v7.uuid7())
    return u

def from_string(s: str) -> uuid_pb2.UUID:
    u = uuid_pb2.UUID()
    from_UUID(u, _uuid.UUID(s))
    return u

def from_UUID(u: uuid_pb2.UUID, v: _uuid.UUID) -> None:
    b = v.bytes
    u.hi = int.from_bytes(b[:8], "big")
    u.lo = int.from_bytes(b[8:], "big")

def as_UUID(t: uuid_pb2.UUID) -> _uuid.UUID:
    return _uuid.UUID(bytes=t.hi.to_bytes(8, "big") + t.lo.to_bytes(8, "big"))

def UUID_string(t: uuid_pb2.UUID) -> str:
    return str(as_UUID(t))