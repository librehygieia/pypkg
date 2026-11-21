# -*- coding: utf-8 -*-

from __future__ import annotations

import os as _os
import time as _time
import uuid as _uuid
import fastuuid7 as _uuid_v7
from pypkg.common.v1 import uuid_pb2

__all__ = ("NewUUID", "FromString", "FromUUID", "AsUUID", "UUIDString")

_MASK64 = (1 << 64) - 1

def NewUUID() -> uuid_pb2.UUID:
    return FromUUID(_uuid_v7.uuid7())


def FromString(s: str) -> uuid_pb2.UUID:
    return FromUUID(_uuid.UUID(s))


def FromUUID(u: _uuid.UUID) -> uuid_pb2.UUID:
    i = u.int
    return uuid_pb2.UUID(hi=i >> 64, lo=i & _MASK64)


def AsUUID(t: uuid_pb2.UUID) -> _uuid.UUID:
    return _uuid.UUID(int=(t.hi << 64) | t.lo)


def UUIDString(t: uuid_pb2.UUID) -> str:
    return str(AsUUID(t))
