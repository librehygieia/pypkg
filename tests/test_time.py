# -*- coding: utf-8 -*-
"""Tests for pypkg.common.v1.time (local-time semantics)."""

import datetime as dt

import pytest

from pypkg.common.v1 import time_pb2
from pypkg.common.v1.time import as_time, from_datetime, now


# ---------------------------------------------------------------- time


class TestTime:
    @pytest.mark.parametrize(
        "v",
        [
            # post-epoch with microseconds
            dt.datetime(2026, 11, 22, 12, 34, 56, 789123),
            # pre-epoch: seconds must come out negative, nanos in [0, 1e9)
            dt.datetime(1969, 12, 31, 23, 59, 59, 500000),
            # the epoch itself
            dt.datetime(1970, 1, 1, 0, 0, 0),
        ],
    )
    def test_roundtrip_naive(self, v):
        p = from_datetime(v)
        assert isinstance(p, time_pb2.Time)
        assert as_time(p) == v

    def test_pre_epoch_seconds_and_nanos(self):
        p = from_datetime(dt.datetime(1969, 12, 31, 23, 59, 59, 500000))
        assert p.seconds == -1
        assert p.nanos == 500000000

    def test_aware_converted_to_local_naive(self):
        # Machine-timezone-agnostic: compare against .astimezone() itself.
        tz8 = dt.timezone(dt.timedelta(hours=8))
        v = dt.datetime(2026, 11, 22, 20, 0, 0, tzinfo=tz8)
        expected = v.astimezone().replace(tzinfo=None)  # local naive
        p = from_datetime(v)
        got = as_time(p)
        assert got == expected
        assert got.tzinfo is None
        delta = expected - dt.datetime(1970, 1, 1)
        assert p.seconds == delta.days * 86400 + delta.seconds

    def test_as_time_truncates_sub_microsecond_nanos(self):
        p = time_pb2.Time(seconds=1_795_264_496, nanos=789_123_456)
        assert as_time(p) == dt.datetime(2026, 11, 21, 12, 34, 56, 789123)

    def test_as_time_tolerates_malformed_negative_nanos(self):
        p = time_pb2.Time(seconds=5, nanos=-1) 
        assert as_time(p) == dt.datetime(1970, 1, 1, 0, 0, 4, 999999)

    def test_now_is_current_local_naive(self):
        before = dt.datetime.now()
        got = as_time(now())
        after = dt.datetime.now()
        assert got.tzinfo is None
        assert before <= got <= after
