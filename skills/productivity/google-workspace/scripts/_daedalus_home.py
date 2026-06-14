"""Resolve DAEDALUS_HOME for standalone skill scripts.

Skill scripts may run outside the Daedalus process (e.g. system Python,
nix env, CI) where ``daedalus_constants`` is not importable.  This module
provides the same ``get_daedalus_home()`` and ``display_daedalus_home()``
contracts as ``daedalus_constants`` without requiring it on ``sys.path``.

When ``daedalus_constants`` IS available it is used directly so that any
future enhancements (profile resolution, Docker detection, etc.) are
picked up automatically.  The fallback path replicates the core logic
from ``daedalus_constants.py`` using only the stdlib.

All scripts under ``google-workspace/scripts/`` should import from here
instead of duplicating the ``DAEDALUS_HOME = Path(os.getenv(...))`` pattern.
"""

from __future__ import annotations

import os
from pathlib import Path

try:
    from daedalus_constants import display_daedalus_home as display_daedalus_home
    from daedalus_constants import get_daedalus_home as get_daedalus_home
except (ModuleNotFoundError, ImportError):

    def get_daedalus_home() -> Path:
        """Return the Daedalus home directory (default: ~/.daedalus).

        Mirrors ``daedalus_constants.get_daedalus_home()``."""
        val = os.environ.get("DAEDALUS_HOME", "").strip()
        return Path(val) if val else Path.home() / ".daedalus"

    def display_daedalus_home() -> str:
        """Return a user-friendly ``~/``-shortened display string.

        Mirrors ``daedalus_constants.display_daedalus_home()``."""
        home = get_daedalus_home()
        try:
            return "~/" + str(home.relative_to(Path.home()))
        except ValueError:
            return str(home)
