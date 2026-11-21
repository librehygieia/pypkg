# -*- coding: utf-8 -*-
from __future__ import annotations
import datetime as _dt
from pypkg.common.v1 import time_pb2

__all__ = ("now", "from_datetime", "as_time")

_EPOCH = _dt.datetime(1970, 1, 1)

def now() -> time_pb2.Time:
    return from_datetime(_dt.datetime.now())

def from_datetime(v: _dt.datetime) -> time_pb2.Time:
    delta = v - _EPOCH
    return time_pb2.Time(
        seconds=delta.days * 86400 + delta.seconds,
        nanos=delta.microseconds * 1000,
    )

def as_time(t: time_pb2.Time) -> _dt.datetime:
    return _EPOCH + _dt.timedelta(seconds=t.seconds, microseconds=t.nanos // 1000)