"""Times are timezone-aware UTC everywhere; stored as ISO 8601 text."""

from datetime import UTC, datetime


def utc_now() -> datetime:
    return datetime.now(UTC)


def to_text(moment: datetime) -> str:
    if moment.tzinfo is None:
        raise ValueError("naive datetime: use timezone-aware UTC times")
    return moment.astimezone(UTC).isoformat()


def from_text(text: str) -> datetime:
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is None:
        raise ValueError(f"stored time without a timezone: {text}")
    return moment
