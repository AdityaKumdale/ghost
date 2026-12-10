# Architecture

> Living document. Only settled decisions appear here; drafts stay in the private notes.

## Layers

```mermaid
flowchart TD
    app["app.py (wiring only)"]
    room["room/ (LiveKit: tracks in, audio out)"]
    core["core/ (pure logic + interfaces)"]
    providers["providers/ (STT, LLM, TTS adapters + fakes)"]
    app --> room
    app --> core
    app --> providers
    room --> core
    providers --> core
```

Arrows mean "imports / depends on". **Core depends on nothing.** It defines the
interfaces (Python `Protocol`s), and the outer layers implement or call them. This is
*dependency inversion*: the business logic owns the contracts, and vendors plug in.

| Layer | Knows about | Never knows about |
|---|---|---|
| `core/` | events, transcript, floor, decisions | LiveKit, audio, HTTP, vendors |
| `providers/` | one vendor each + core interfaces | LiveKit, other providers |
| `room/` | LiveKit SDK + core events | turn-taking rules |
| `app.py` | everything (to wire it) | nothing to decide; no logic |

## Planned data flow

```mermaid
flowchart LR
    tracks["Per-participant audio tracks"] --> vad["VAD"] --> stt["STT"]
    stt --> events["core events"] --> floor["transcript + floor"] --> decision{"SPEAK / WAIT"}
    decision -- SPEAK --> llm["LLM"] --> tts["TTS"] --> out["Agent audio track"]
    tracks -. "human starts talking" .-> bargein["barge-in: cancel TTS"]
```

Built as thin vertical slices, one milestone at a time (see the roadmap in the private
notes). Decision records: [decisions/](decisions/).
