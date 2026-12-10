# Contributing

The project is early (M0), so this file is a stub.

Ground rules that already apply:

- Read [AGENTS.md](AGENTS.md). Its architecture rules apply to humans too.
- `src/ghost/core/` must stay pure Python, with no network, audio or vendor imports.
- Every new module comes with tests. Core logic is tested with text and fake providers.
- Never commit secrets. Copy `.env.example` to `.env` locally.

Setup instructions will be added once tooling (uv, ruff, pytest) is in place.
