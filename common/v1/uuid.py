# -*- coding: utf-8 -*-
from __future__ import annotations
import uuid as _uuid
import fastuuid7 as _uuid_v7
from pypkg.common.v1 import uuid_pb2

__all__ = ("new_UUID", "from_string", "from_UUID", "as_UUID", "UUID_string")

_MASK64 = (1 << 64) - 1

def new_UUID() -> uuid_pb2.UUID:
    return from_UUID(_uuid_v7.uuid7())

def from_string(s: str) -> uuid_pb2.UUID:
    return from_UUID(_uuid.UUID(s))

def from_UUID(u: _uuid.UUID) -> uuid_pb2.UUID:
    i = u.int
    return uuid_pb2.UUID(hi=i >> 64, lo=i & _MASK64)

def as_UUID(t: uuid_pb2.UUID) -> _uuid.UUID:
    return _uuid.UUID(int=(t.hi << 64) | t.lo)

def UUID_string(t: uuid_pb2.UUID) -> str:
    return str(as_UUID(t))
