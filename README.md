# ghost

> **Status: M0 - foundations. Nothing works yet.**

An open-source turn-taking and interruption engine that lets an AI voice agent take part
in a **group call** (built on [LiveKit](https://livekit.io), WebRTC) like a natural
participant. It speaks when it's addressed or has something worth saying, stays quiet
otherwise, and handles overlap and interruptions.

## Why

1-on-1 voice bots take about 20 lines with today's frameworks. Group conversations are
the unsolved part: knowing *whether you are being addressed*, *whether to speak at all*,
and *what to do when several people talk at once*.

## Principles

- Runs entirely on **free tools**, with no paid APIs and no GPU.
- A **pure core**: the decision logic is plain Python with no audio, network or vendor
  code, so it can be tested with text alone.
- **Swappable providers**: STT, LLM and TTS sit behind small interfaces.
- **Numbers, not just a demo**: false-interruption rate, response latency, and
  addressed-detection precision/recall on labeled multi-person conversations.

## Layout

```
src/ghost/
  core/        pure logic: events, transcript, floor tracking, SPEAK/WAIT decision
  providers/   STT / LLM / TTS adapters + fakes for tests
  room/        LiveKit-only code: tracks in, audio out
tests/         unit tests
eval/          labeled conversations + metrics runner
bots/          scripted test participants
docs/          architecture overview, decision records
```

See [docs/architecture.md](docs/architecture.md).

## License

TBD (MIT or Apache-2.0).
