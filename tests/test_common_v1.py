# -*- coding: utf-8 -*-
"""Tests for the handwritten helpers in pypkg.common.v1 (time.py, uuid.py)."""

import datetime as dt
import time
import uuid as std_uuid

import pytest

from pypkg.common.v1 import time_pb2, uuid_pb2
from pypkg.common.v1.time import AsTime, FromDatetime, Now
from pypkg.common.v1.uuid import (
    AsUUID,
    FromString,
    FromUUID,
    NewUUID,
    UUIDString,
)

UTC = dt.timezone.utc


# ---------------------------------------------------------------- time


class TestTime:
    @pytest.mark.parametrize(
        "v",
        [
            # post-epoch with microseconds
            dt.datetime(2026, 11, 21, 12, 34, 56, 789123, tzinfo=UTC),
            # pre-epoch: seconds must come out negative, nanos in [0, 1e9)
            dt.datetime(1969, 12, 31, 23, 59, 59, 500000, tzinfo=UTC),
            # the epoch itself
            dt.datetime(1970, 1, 1, 0, 0, 0, tzinfo=UTC),
        ],
    )
    def test_roundtrip(self, v):
        p = FromDatetime(v)
        assert isinstance(p, time_pb2.Time)
        assert AsTime(p) == v

    def test_pre_epoch_seconds_and_nanos(self):
        p = FromDatetime(dt.datetime(1969, 12, 31, 23, 59, 59, 500000, tzinfo=UTC))
        assert p.seconds == -1
        assert p.nanos == 500000000

    def test_naive_treated_as_utc(self):
        p = FromDatetime(dt.datetime(2026, 11, 21, 12, 0, 0))
        assert AsTime(p) == dt.datetime(2026, 11, 21, 12, 0, 0, tzinfo=UTC)

    def test_tz_normalized_to_utc(self):
        tz8 = dt.timezone(dt.timedelta(hours=8))
        p = FromDatetime(dt.datetime(2026, 11, 21, 20, 0, 0, tzinfo=tz8))
        assert AsTime(p) == dt.datetime(2026, 11, 21, 12, 0, 0, tzinfo=UTC)
        assert p.seconds == 1795262400  # 2026-11-21 12:00:00 UTC

    def test_as_datetime_truncates_sub_microsecond_nanos(self):
        p = time_pb2.Time(seconds=1_795_264_496, nanos=789_123_456)
        assert AsTime(p) == dt.datetime(2026, 11, 21, 12, 34, 56, 789123, tzinfo=UTC)

    def test_as_datetime_tolerates_malformed_negative_nanos(self):
        p = time_pb2.Time(seconds=5, nanos=-1)  # outside proto spec, be defensive
        assert AsTime(p) == dt.datetime(1970, 1, 1, 0, 0, 4, 999999, tzinfo=UTC)

    def test_now_is_current_and_utc(self):
        before = dt.datetime.now(UTC)
        p = Now()
        after = dt.datetime.now(UTC)
        got = AsTime(p)
        assert got.tzinfo is not None and got.utcoffset() == dt.timedelta(0)
        assert before <= got <= after


# ---------------------------------------------------------------- uuid


class TestUUID:
    def test_cross_language_fixture_matches_go(self):
        # Locked against the Go side:
        #   binary.BigEndian.Uint64(v[:8]) / binary.BigEndian.Uint64(v[8:])
        p = FromString("123e4567-e89b-12d3-a456-426614174000")
        assert p.hi == 0x123E4567E89B12D3
        assert p.lo == 0xA456426614174000

    def test_string_roundtrip_canonical(self):
        s = "123e4567-e89b-12d3-a456-426614174000"
        assert UUIDString(FromString(s)) == s

    def test_new_uuid_is_v7_with_current_timestamp(self):
        p = NewUUID()
        assert isinstance(p, uuid_pb2.UUID)
        u = AsUUID(p)
        assert u.version == 7
        # final RFC 9562 layout: unix_ts_ms in the top 48 bits — same as the
        # Go side (google/uuid NewV7), so timestamp extraction is portable.
        ms = (u.int >> 80) & ((1 << 48) - 1)
        assert abs(ms - int(time.time() * 1000)) < 1000

    def test_roundtrip_extremes(self):
        for u in [std_uuid.UUID(int=0), std_uuid.UUID(int=(1 << 128) - 1)]:
            assert AsUUID(FromUUID(u)) == u

    def test_hi_lo_bit_layout(self):
        assert FromUUID(std_uuid.UUID(int=1)).hi == 0
        assert FromUUID(std_uuid.UUID(int=1)).lo == 1
        assert FromUUID(std_uuid.UUID(int=1 << 64)).hi == 1
        assert FromUUID(std_uuid.UUID(int=1 << 64)).lo == 0

    def test_parse_rejects_malformed(self):
        with pytest.raises(ValueError):
            FromString("not-a-uuid")
