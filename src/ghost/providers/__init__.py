"""providers: outside services behind core's interfaces.

Each module implements a Protocol from ``ghost.core.interfaces``.
Swapping a vendor means adding one file here and changing one line in ``app.py``.

Planned (M3): ``fakes.py`` first (deterministic, no network, used by tests),
then one real STT, LLM and TTS adapter, each tested on its own.
"""
