# -*- coding: utf-8 -*-
"""Tests for the handwritten helpers in pypkg.common.v1 (time.py, uuid.py)."""

import time
import uuid as std_uuid

import pytest

from pypkg.common.v1 import uuid_pb2
from pypkg.common.v1.uuid import (
    as_UUID,
    from_string,
    from_UUID,
    new_UUID,
    UUID_string,
)

# ---------------------------------------------------------------- uuid

class TestUUID:
    def test_cross_language_fixture_matches_go(self):
        # Locked against the Go side:
        #   binary.BigEndian.Uint64(v[:8]) / binary.BigEndian.Uint64(v[8:])
        p = from_string("123e4567-e89b-12d3-a456-426614174000")
        assert p.hi == 0x123E4567E89B12D3
        assert p.lo == 0xA456426614174000

    def test_string_roundtrip_canonical(self):
        s = "123e4567-e89b-12d3-a456-426614174000"
        assert UUID_string(from_string(s)) == s

    def test_new_uuid_is_v7_with_current_timestamp(self):
        p = new_UUID()
        assert isinstance(p, uuid_pb2.UUID)
        u = as_UUID(p)
        assert u.version == 7
        # final RFC 9562 layout: unix_ts_ms in the top 48 bits — same as the
        # Go side (google/uuid NewV7), so timestamp extraction is portable.
        ms = (u.int >> 80) & ((1 << 48) - 1)
        assert abs(ms - int(time.time() * 1000)) < 1000

    def test_roundtrip_extremes(self):
        for u in [std_uuid.UUID(int=0), std_uuid.UUID(int=(1 << 128) - 1)]:
            p = uuid_pb2.UUID()
            from_UUID(p, u)
            assert as_UUID(p) == u

    def test_hi_lo_bit_layout(self):
        p = uuid_pb2.UUID()
        from_UUID(p, std_uuid.UUID(int=1))
        assert p.hi == 0 and p.lo == 1
        from_UUID(p, std_uuid.UUID(int=1 << 64))
        assert p.hi == 1 and p.lo == 0

    def test_parse_rejects_malformed(self):
        with pytest.raises(ValueError):
            from_string("not-a-uuid")
