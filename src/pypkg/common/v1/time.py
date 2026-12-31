from datetime import datetime, timedelta, timezone
from common.v1.time_pb import Time

def now() -> Time:
    return from_time(datetime.now())

def from_time(t: datetime) -> Time:
    return Time(
        seconds=int(t.timestamp()),
        # NOTE: Python do not support the nano second, use the micro second as well
        nanos=t.microsecond * 1000,
    )


def set_time(t: Time, v: datetime) -> Time:
    timestamp = v.timestamp()
    seconds = int(timestamp)

    t.seconds = seconds
    t.nanos = v.microsecond * 1000
    return t


def as_time(t: Time) -> datetime:
    return datetime.fromtimestamp(
        t.seconds,
        tz=timezone.utc,
    ) + timedelta(microseconds=t.nanos // 1000)
