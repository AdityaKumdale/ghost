# Contributing

The project is early (M0 — Foundations).

## Local setup

Requires Python 3.12+ and [`uv`](https://docs.astral.sh/uv/):

```bash
uv sync
uv run pre-commit install
```

Run checks manually at any time:

```bash
uv run ruff check
uv run ruff format --check
uv run pytest
uv run pre-commit run --all-files
```

## Ground rules

- Read [AGENTS.md](AGENTS.md). Its architecture rules apply to humans too.
- `src/ghost/core/` must stay pure Python, with no network, audio or vendor imports.
- Every new module comes with tests. Core logic is tested with text and fake providers.
- Never commit secrets. Copy `.env.example` to `.env` locally (`gitleaks` runs via `pre-commit` on every commit).
