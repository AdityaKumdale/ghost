# AGENTS.md - ghost

Rules for any AI coding agent working in this repository. Read all of it before acting.

## What this project is

An open-source **turn-taking and interruption engine**: an AI voice participant that
joins a group call on LiveKit (e.g. a 5-6 person standup) and decides *when* to speak.
1-on-1 voice bots are a solved problem. Group dynamics are the point:

1. Is the agent being addressed?
2. Does it have something worth saying?
3. How should it handle overlap and interruptions across many speakers?

In a LiveKit room every participant publishes their own audio track, so "who spoke" is
mostly free. Diarization is out of scope until a Zoom/Meet bridge (expansion pack).

## Hard constraints

- **Free tools only.** No paid APIs, no GPU. Prefer local tools (LiveKit server,
  Silero VAD, faster-whisper, Piper/Kokoro, Ollama). Free cloud tiers (Groq, LiveKit
  Cloud) are fallbacks only, because their limits change and run out.
- **Python** (managed with `uv`). TypeScript only later, for an optional dashboard.
- **No real meeting audio goes to third-party APIs.** Use synthetic conversations.

## How we work (the human is learning, which matters more than speed)

1. **One small step at a time.** Before acting, state the goal, the files you will touch
   and why. Then wait for the human to say "go".
2. **1-2 files per step at most.** Don't dump large amounts of code, and don't scaffold
   ahead of the current milestone.
3. **Division of labour:**
   - The agent writes scaffolding, config, tests, boilerplate and provider/room
     adapters, explaining each one.
   - The human writes the logic in `src/ghost/core/`. For core work: explain
     the concept, propose a list of tests, then review what the human wrote. Don't
     hand over finished core code unless explicitly asked.
4. **Before writing a file**, explain it in 3-5 plain bullets: what this black box
   does, what goes in, what comes out, and why it exists.
5. **After each step, stop.** Ask the human to explain it back in their own words,
   then use the `log-learning` skill (in the notes repo).
6. **Real choices** (a library, structure or algorithm) go through the `record-decision` skill.

## Architecture (strict)

```
            app.py  (wiring only: builds objects, plugs them together)
           /   |   \
          v    v    v
     room/   core/   providers/
   (LiveKit) (brain) (STT/LLM/TTS vendors + fakes)
       \       ^       /
        `------+------'
     both depend on core; core depends on nothing
```

- `core/` is **pure Python**: standard library and typing only. No network, audio,
  file I/O or vendor imports (`livekit`, `groq`, `faster_whisper`, `piper`, `ollama`,
  `numpy`...). Core never imports `providers/` or `room/`.
- `core/interfaces.py` defines the contracts (`typing.Protocol`s for STT, LLM, TTS,
  and so on). These are the "USB ports". `providers/` implements them.
- `room/` is the **only** place that imports `livekit`. It turns tracks into core
  events and core decisions into outgoing audio.
- `app.py` only wires things together. It contains no logic.
- Core takes time as data (timestamps on events) and never reads the clock itself.
  This keeps it deterministic and testable without audio.
- **If a change would break one of these rules, stop and say so.**

## Bare minimum

Not in v1: auth, database, saved history, UI themes, voice cloning, GPU models,
Zoom/Meet bridging, dashboard. New ideas go to
`../ghost-notes/plan/expansion-ideas.md`, not into the code.

## Current milestone

**M0 - Foundations** (no voice code). Update this line when the milestone changes.
Full roadmap: `../ghost-notes/plan/roadmap.md`.

## Research and library APIs

- Never guess SDK APIs from memory, because LiveKit changes fast. Check the current
  docs (the LiveKit Docs MCP if it's configured) and cite the source.
- Save findings with source links in `../ghost-notes/research/`.
  Facts go in `research/` and opinions in `povs/`.

## Two-repo boundary

- This repo is **public**. It holds only code, tests, eval, bots, this file, skills
  and polished docs.
- Raw research, opinions, learnings and experiments live only in
  `../ghost-notes/`.
- A settled decision can be promoted as a clean one-page record to `docs/decisions/`.

## Safety and ethics

- Never commit secrets. `.env` is gitignored, and `.env.example` lists variable names only.
- Whenever the agent speaks on behalf of a person, it must announce that it is an AI.

## Skills

- Here: `new-module` (interface, then fake, then tests, then real code) and
  `review-my-code` (review without rewriting).
- Notes repo: `log-learning` and `record-decision`.
