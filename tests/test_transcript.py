"""Tests for Ghost's rolling speaker-labeled transcript (src/ghost/core/transcript.py)."""

import pytest

from ghost.core.events import RoomEvent, SpeechEnded, SpeechStarted, TranscriptFinal
from ghost.core.transcript import RollingTranscript


def test_empty_initial_state() -> None:
    transcript = RollingTranscript()

    assert len(transcript) == 0
    assert not bool(transcript)
    assert transcript.last is None
    assert transcript.entries() == ()
    assert transcript.format() == ""


@pytest.mark.parametrize("bad_max_entries", [0, -1, -50])
def test_non_positive_max_entries_raises_value_error(bad_max_entries: int) -> None:
    with pytest.raises(ValueError):
        RollingTranscript(max_entries=bad_max_entries)


@pytest.mark.parametrize("bad_max_age_ms", [0, -1, -1000])
def test_non_positive_max_age_ms_raises_value_error(bad_max_age_ms: int) -> None:
    with pytest.raises(ValueError):
        RollingTranscript(max_age_ms=bad_max_age_ms)


def test_in_order_utterances_update_len_last_and_entries() -> None:
    transcript = RollingTranscript()
    first = TranscriptFinal(speaker_id="rohan", text="Auth PR is merged.", t_ms=1000)
    second = TranscriptFinal(speaker_id="priya", text="Nice, any blockers?", t_ms=2500)

    transcript.append(first)
    assert len(transcript) == 1
    assert bool(transcript)
    assert transcript.last == first

    transcript.append(second)
    assert len(transcript) == 2
    assert transcript.last == second
    assert transcript.entries() == (first, second)


def test_on_event_records_transcript_final_and_ignores_vad_events() -> None:
    transcript = RollingTranscript()
    utterance = TranscriptFinal(speaker_id="priya", text="Hey Ghost, status?", t_ms=1800)
    stream: list[RoomEvent] = [
        SpeechStarted(speaker_id="priya", t_ms=500),
        SpeechEnded(speaker_id="priya", t_ms=1700),
        utterance,
        SpeechStarted(speaker_id="rohan", t_ms=2000),
    ]

    for event in stream:
        transcript.on_event(event)

    assert transcript.entries() == (utterance,)
    assert transcript.last == utterance


def test_out_of_order_stt_jitter_sorted_by_timestamp_and_ties_keep_arrival_order() -> None:
    transcript = RollingTranscript()
    later = TranscriptFinal(speaker_id="rohan", text="Right.", t_ms=2100)
    earlier = TranscriptFinal(speaker_id="priya", text="Longer sentence finishing STT.", t_ms=1950)
    tie_first = TranscriptFinal(speaker_id="ananya", text="First at 2100.", t_ms=2100)
    tie_second = TranscriptFinal(speaker_id="dev", text="Second at 2100.", t_ms=2100)

    transcript.append(later)
    transcript.append(earlier)
    transcript.append(tie_first)
    transcript.append(tie_second)

    assert transcript.entries() == (earlier, later, tie_first, tie_second)
    assert transcript.last == tie_second


def test_count_based_rolling_eviction_keeps_newest_max_entries() -> None:
    transcript = RollingTranscript(max_entries=3)
    e1 = TranscriptFinal(speaker_id="rohan", text="one", t_ms=100)
    e2 = TranscriptFinal(speaker_id="priya", text="two", t_ms=200)
    e3 = TranscriptFinal(speaker_id="ananya", text="three", t_ms=300)
    e4 = TranscriptFinal(speaker_id="dev", text="four", t_ms=400)

    for event in (e1, e2, e3, e4):
        transcript.append(event)

    assert len(transcript) == 3
    assert transcript.entries() == (e2, e3, e4)


def test_time_based_rolling_eviction_and_expired_straggler() -> None:
    transcript = RollingTranscript(max_entries=10, max_age_ms=5000)
    too_old = TranscriptFinal(speaker_id="rohan", text="dropped", t_ms=1999)
    on_boundary = TranscriptFinal(speaker_id="priya", text="kept at exact cutoff", t_ms=2000)
    newest = TranscriptFinal(speaker_id="ananya", text="latest", t_ms=7000)
    expired_straggler = TranscriptFinal(speaker_id="dev", text="late stale STT", t_ms=1500)

    transcript.append(too_old)
    transcript.append(on_boundary)
    transcript.append(newest)
    assert transcript.entries() == (on_boundary, newest)

    # Straggler older than 7000 - 5000 = 2000 is dropped and does not pull horizon back.
    transcript.append(expired_straggler)
    assert transcript.entries() == (on_boundary, newest)
    assert transcript.last == newest


def test_entries_returns_immutable_tuple_snapshot() -> None:
    transcript = RollingTranscript()
    first = TranscriptFinal(speaker_id="rohan", text="hello", t_ms=100)
    second = TranscriptFinal(speaker_id="priya", text="hi", t_ms=200)

    transcript.append(first)
    snapshot = transcript.entries()
    assert isinstance(snapshot, tuple)

    transcript.append(second)
    assert snapshot == (first,)
    assert transcript.entries() == (first, second)


def test_format_renders_trimmed_speaker_labeled_lines() -> None:
    transcript = RollingTranscript()
    transcript.append(
        TranscriptFinal(speaker_id="  rohan ", text="  Finished the auth PR. \n", t_ms=1000)
    )
    transcript.append(
        TranscriptFinal(speaker_id="priya", text="Hey Ghost, any blockers?", t_ms=2200)
    )

    assert transcript.format() == "rohan: Finished the auth PR.\npriya: Hey Ghost, any blockers?"
