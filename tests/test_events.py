"""Tests for deterministic core event types (src/ghost/core/events.py)."""

from dataclasses import FrozenInstanceError

import pytest

from ghost.core.events import (
    RoomEvent,
    SpeechEnded,
    SpeechStarted,
    TranscriptFinal,
    TurnAction,
    TurnDecision,
)


def test_valid_events_store_fields_and_allow_zero_timestamp() -> None:
    started = SpeechStarted(speaker_id="rohan", t_ms=0)
    ended = SpeechEnded(speaker_id="rohan", t_ms=1250)
    transcript = TranscriptFinal(speaker_id="priya", text="Hey Ghost, what's next?", t_ms=2400)
    decision = TurnDecision(action=TurnAction.SPEAK, reason="addressed by name", t_ms=2500)

    assert started.speaker_id == "rohan"
    assert started.t_ms == 0

    assert ended.speaker_id == "rohan"
    assert ended.t_ms == 1250

    assert transcript.speaker_id == "priya"
    assert transcript.text == "Hey Ghost, what's next?"
    assert transcript.t_ms == 2400

    assert decision.action is TurnAction.SPEAK
    assert decision.reason == "addressed by name"
    assert decision.t_ms == 2500


def test_events_are_immutable() -> None:
    events = [
        SpeechStarted(speaker_id="rohan", t_ms=100),
        SpeechEnded(speaker_id="rohan", t_ms=200),
        TranscriptFinal(speaker_id="priya", text="hello", t_ms=300),
        TurnDecision(action=TurnAction.WAIT, reason="human still talking", t_ms=400),
    ]
    for event in events:
        with pytest.raises(FrozenInstanceError):
            event.t_ms = 999  # type: ignore[misc]


def test_negative_timestamp_raises_value_error() -> None:
    with pytest.raises(ValueError):
        SpeechStarted(speaker_id="rohan", t_ms=-1)
    with pytest.raises(ValueError):
        SpeechEnded(speaker_id="rohan", t_ms=-10)
    with pytest.raises(ValueError):
        TranscriptFinal(speaker_id="priya", text="hello", t_ms=-1)
    with pytest.raises(ValueError):
        TurnDecision(action=TurnAction.WAIT, reason="overlap", t_ms=-5)


@pytest.mark.parametrize("bad_speaker", ["", "   ", "\t\n"])
def test_blank_speaker_id_raises_value_error(bad_speaker: str) -> None:
    with pytest.raises(ValueError):
        SpeechStarted(speaker_id=bad_speaker, t_ms=100)
    with pytest.raises(ValueError):
        SpeechEnded(speaker_id=bad_speaker, t_ms=100)
    with pytest.raises(ValueError):
        TranscriptFinal(speaker_id=bad_speaker, text="hello", t_ms=100)


@pytest.mark.parametrize("bad_text", ["", "   ", "\n"])
def test_blank_transcript_text_raises_value_error(bad_text: str) -> None:
    with pytest.raises(ValueError):
        TranscriptFinal(speaker_id="priya", text=bad_text, t_ms=300)


@pytest.mark.parametrize("bad_reason", ["", "   ", "\t"])
def test_blank_decision_reason_raises_value_error(bad_reason: str) -> None:
    with pytest.raises(ValueError):
        TurnDecision(action=TurnAction.SPEAK, reason=bad_reason, t_ms=400)


def test_turn_action_values_and_room_event_union() -> None:
    assert TurnAction.SPEAK == "SPEAK"
    assert TurnAction.WAIT == "WAIT"

    started = SpeechStarted(speaker_id="rohan", t_ms=10)
    ended = SpeechEnded(speaker_id="rohan", t_ms=20)
    transcript = TranscriptFinal(speaker_id="priya", text="hi", t_ms=30)
    decision = TurnDecision(action=TurnAction.WAIT, reason="floor busy", t_ms=40)

    assert isinstance(started, RoomEvent)
    assert isinstance(ended, RoomEvent)
    assert isinstance(transcript, RoomEvent)
    assert not isinstance(decision, RoomEvent)
