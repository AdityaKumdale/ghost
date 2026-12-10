# tests/

Unit tests, run with `pytest` (tooling arrives in M0).

- Core tests use plain text events and fakes from `providers/fakes.py`. They need no
  audio, no network and no API keys, and should run in under a second.
- Mirror the source layout: `tests/core/test_transcript.py` tests
  `src/ghost/core/transcript.py`.
- Provider tests that need a real service or model are marked, so they can be skipped in CI.
