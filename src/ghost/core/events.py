"""Immutable, clock-free event types for Ghost's pure core."""

from dataclasses import dataclass
from enum import StrEnum


def _require_non_negative_ms(t_ms: int) -> None:
    if t_ms < 0:
        raise ValueError(f"t_ms must be >= 0, got {t_ms}")


def _require_non_empty(value: str, field_name: str) -> None:
    if not value.strip():
        raise ValueError(f"{field_name} must not be empty")


class TurnAction(StrEnum):
    """Whether Ghost should speak now or stay silent."""

    SPEAK = "SPEAK"
    WAIT = "WAIT"


@dataclass(frozen=True, slots=True)
class SpeechStarted:
    """VAD detected that a participant started speaking."""

    speaker_id: str
    t_ms: int

    def __post_init__(self) -> None:
        _require_non_empty(self.speaker_id, "speaker_id")
        _require_non_negative_ms(self.t_ms)


@dataclass(frozen=True, slots=True)
class SpeechEnded:
    """VAD detected that a participant stopped speaking."""

    speaker_id: str
    t_ms: int

    def __post_init__(self) -> None:
        _require_non_empty(self.speaker_id, "speaker_id")
        _require_non_negative_ms(self.t_ms)


@dataclass(frozen=True, slots=True)
class TranscriptFinal:
    """STT finalized an utterance spoken by a participant."""

    speaker_id: str
    text: str
    t_ms: int

    def __post_init__(self) -> None:
        _require_non_empty(self.speaker_id, "speaker_id")
        _require_non_empty(self.text, "text")
        _require_non_negative_ms(self.t_ms)


@dataclass(frozen=True, slots=True)
class TurnDecision:
    """Output of Ghost's turn-taking engine."""

    action: TurnAction
    reason: str
    t_ms: int

    def __post_init__(self) -> None:
        _require_non_empty(self.reason, "reason")
        _require_non_negative_ms(self.t_ms)


# Plain union assignment (not `type RoomEvent = ...`) so `isinstance` works at runtime.
RoomEvent = SpeechStarted | SpeechEnded | TranscriptFinal
