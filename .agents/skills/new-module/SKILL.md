---
name: new-module
description: Use when adding any new module or black box to ghost (a core component, a provider adapter, or room code). It enforces this order - interface, then fake, then tests, then the real implementation - and checks the dependency rule.
---

# new-module

## Steps

1. **Place it.** Decide the layer: `core/`, `providers/`, `room/` or `app.py`. If
   it's unclear, ask. If it belongs to a later milestone, stop and suggest parking it
   in `../ghost-notes/plan/expansion-ideas.md`.
2. **Explain the black box** in 3-5 plain bullets: what it does, its inputs, its
   outputs, why it exists, and which layer it's in. Wait for "go".
3. **Interface first.** If it wraps an outside capability, add or extend a `Protocol`
   in `src/ghost/core/interfaces.py`. Keep it as small as possible, with the
   fewest methods that work. Aim for a *deep module*: a simple interface that hides
   a lot of complexity.
4. **Fake next.** Add a deterministic fake to `src/ghost/providers/fakes.py`,
   with no network and no randomness, so core can be tested without vendors.
5. **Tests.** Propose the test list as plain sentences ("when two people overlap,
   the floor stays with the first speaker"). The human approves or edits it, then
   tests are written. For core, the human may write them.
6. **Real implementation.**
   - `core/`: the human writes it, and you review it with the `review-my-code` skill.
   - `providers/` and `room/`: you write it in small pieces after checking the
     *current* vendor docs, and explain each vendor-specific line.
7. **Dependency check.** This must print nothing:
   ```bash
   grep -rnE "^\s*(import|from)\s+(livekit|groq|faster_whisper|piper|kokoro|ollama|silero|numpy|torch|httpx|requests|ghost\.(providers|room))" src/ghost/core
   ```
8. **Stop.** Summarize what exists now, run the tests, and suggest `log-learning`.

## Checklist

- [ ] The layer is correct and the work is within the current milestone
- [ ] The interface is small and lives in `core/interfaces.py` (if it's an external capability)
- [ ] A fake exists and the tests use it
- [ ] Tests pass and need no network or keys (except tests explicitly marked as provider tests)
- [ ] The dependency check is clean
