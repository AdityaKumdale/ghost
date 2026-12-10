"""ghost: a turn-taking engine for AI voice agents in group calls.

Layers (see AGENTS.md for the strict rules):

- ``core/``      pure logic, no vendor imports; defines the interfaces.
- ``providers/`` STT / LLM / TTS adapters that implement core's interfaces, plus fakes.
- ``room/``      LiveKit-only code.
- ``app.py``     wiring only (added in M4).
"""
