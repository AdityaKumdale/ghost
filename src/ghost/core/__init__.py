"""core: the brain. Pure Python only.

RULES: standard library and typing only. No network, audio, file I/O or vendor
imports. Never import from ``providers`` or ``room``. Time arrives as data
(timestamps on events); core never reads the clock.

Planned modules (each is written by the human, at its milestone):

- ``events.py``      (M1) SpeechStarted, SpeechEnded, TranscriptChunk, ...
- ``transcript.py``  (M2) rolling, speaker-labeled transcript
- ``floor.py``       (M2) who holds the floor, overlap detection
- ``interfaces.py``  (M3) Protocols for STT / LLM / TTS (the "USB ports")
- ``decision.py``    (M6) SPEAK / WAIT, the heart of the project
"""
