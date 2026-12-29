"""Rolling, speaker-labeled transcript buffer for Ghost's pure core."""

from bisect import insort

from ghost.core.events import RoomEvent, TranscriptFinal


class RollingTranscript:
    """Bounded, clock-free buffer of finalized speaker utterances."""

    def __init__(self, *, max_entries: int = 50, max_age_ms: int | None = None) -> None:
        if max_entries <= 0:
            raise ValueError(f"max_entries must be > 0, got {max_entries}")
        if max_age_ms is not None and max_age_ms <= 0:
            raise ValueError(f"max_age_ms must be > 0, got {max_age_ms}")

        self._max_entries = max_entries
        self._max_age_ms = max_age_ms
        self._entries: list[TranscriptFinal] = []

    def append(self, event: TranscriptFinal) -> None:
        """Insert a finalized utterance in chronological order and evict stale entries."""
        insort(self._entries, event, key=lambda item: item.t_ms)

        if self._max_age_ms is not None:
            cutoff_ms = self._entries[-1].t_ms - self._max_age_ms
            self._entries = [item for item in self._entries if item.t_ms >= cutoff_ms]

        if len(self._entries) > self._max_entries:
            self._entries = self._entries[-self._max_entries :]

    def on_event(self, event: RoomEvent) -> None:
        """Consume any RoomEvent, recording finalized transcripts and ignoring VAD events."""
        if isinstance(event, TranscriptFinal):
            self.append(event)

    def entries(self) -> tuple[TranscriptFinal, ...]:
        """Return an immutable snapshot of buffered utterances in chronological order."""
        return tuple(self._entries)

    @property
    def last(self) -> TranscriptFinal | None:
        """Return the most recent utterance, or None when empty."""
        return self._entries[-1] if self._entries else None

    def format(self) -> str:
        """Render buffered utterances as newline-separated 'speaker_id: text' lines."""
        return "\n".join(
            f"{item.speaker_id.strip()}: {item.text.strip()}" for item in self._entries
        )

    def __len__(self) -> int:
        return len(self._entries)
