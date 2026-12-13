"""Smoke test verifying the src/ package layout and pure-core import."""

import ghost
import ghost.core


def test_package_imports_cleanly() -> None:
    assert ghost.__name__ == "ghost"
    assert ghost.core.__name__ == "ghost.core"
