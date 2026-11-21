import uuid
from common.v1.uuid_pb import UUID

def new_uuid() -> UUID:
    u = UUID()
    from_uuid(u, uuid.uuid7())
    return u

def from_uuid(u: UUID, v: uuid.UUID) -> None:
    b = v.bytes
    u.hi = int.from_bytes(b[:8], "big")
    u.lo = int.from_bytes(b[8:], "big")
