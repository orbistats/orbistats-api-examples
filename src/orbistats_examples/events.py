from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from typing import Any


@dataclass(frozen=True)
class ProcessResult:
    accepted: bool
    event_key: str
    reason: str


def synthetic_event_key(event: dict[str, Any]) -> str:
    """Stable digest for local examples only; not an Orbistats event identifier."""
    canonical = json.dumps(event, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256(canonical.encode("utf-8")).hexdigest()


class InMemoryIdempotentConsumer:
    """Educational duplicate guard; replace with durable storage in production."""

    def __init__(self) -> None:
        self._processed: set[str] = set()

    def process(self, event: dict[str, Any]) -> ProcessResult:
        if not isinstance(event, dict) or not event:
            raise ValueError("event must be a non-empty object")
        key = synthetic_event_key(event)
        if key in self._processed:
            return ProcessResult(False, key, "duplicate")
        self._processed.add(key)
        return ProcessResult(True, key, "accepted")
