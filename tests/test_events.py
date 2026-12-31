import pytest
from orbistats_examples.events import InMemoryIdempotentConsumer, synthetic_event_key


@pytest.fixture
def event():
    return {
        "synthetic": True,
        "event_id": "SYNTH-EVENT-001",
        "event_type": "score.changed",
        "occurred_at": "2026-01-01T12:00:00Z",
        "payload": {"home_score": 1, "away_score": 0},
    }


def test_key_is_deterministic_and_order_independent(event):
    assert synthetic_event_key(event) == synthetic_event_key(dict(reversed(list(event.items()))))


def test_duplicate_is_not_applied_twice(event):
    consumer = InMemoryIdempotentConsumer()
    first = consumer.process(event)
    second = consumer.process(event)
    assert first.accepted is True
    assert second.accepted is False
    assert second.reason == "duplicate"


def test_empty_event_is_rejected():
    with pytest.raises(ValueError):
        InMemoryIdempotentConsumer().process({})
