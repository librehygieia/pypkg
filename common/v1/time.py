# -*- coding: utf-8 -*-
from __future__ import annotations
import datetime as _dt
from pypkg.common.v1 import time_pb2

__all__ = ("Now", "FromDatetime", "AsTime")

_UTC = _dt.timezone.utc
_EPOCH = _dt.datetime(1970, 1, 1, tzinfo=_UTC)

def Now() -> time_pb2.Time:
    return FromDatetime(_dt.datetime.now(_UTC))

def FromDatetime(v: _dt.datetime) -> time_pb2.Time:
    if v.tzinfo is None:
        v = v.replace(tzinfo=_UTC)
    else:
        v = v.astimezone(_UTC)
    delta = v - _EPOCH
    return time_pb2.Time(
        seconds=delta.days * 86400 + delta.seconds,
        nanos=delta.microseconds * 1000,
    )

def AsTime(t: time_pb2.Time) -> _dt.datetime:
    return _EPOCH + _dt.timedelta(seconds=t.seconds, 
                                  microseconds=t.nanos // 1000)
