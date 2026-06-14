"""Regression tests for _apply_profile_override DAEDALUS_HOME guard (issue #22502).

When DAEDALUS_HOME is set to the daedalus root (e.g. systemd hardcodes
DAEDALUS_HOME=/root/.daedalus), _apply_profile_override must still read
active_profile and update DAEDALUS_HOME to the profile directory.

When DAEDALUS_HOME is already a profile directory (.../profiles/<name>),
_apply_profile_override must trust it and return without re-reading
active_profile (child-process inheritance contract).
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from types import SimpleNamespace



def _run_apply_profile_override(
    tmp_path, monkeypatch, *, daedalus_home: str | None, active_profile: str | None,
    argv: list[str] | None = None,
):
    """Run _apply_profile_override in isolation.

    Returns the value of os.environ["DAEDALUS_HOME"] after the call,
    or None if unset.
    """
    daedalus_root = tmp_path / ".daedalus"
    daedalus_root.mkdir(parents=True, exist_ok=True)

    if active_profile is not None:
        (daedalus_root / "active_profile").write_text(active_profile)

    if active_profile and active_profile != "default":
        (daedalus_root / "profiles" / active_profile).mkdir(parents=True, exist_ok=True)

    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    if daedalus_home is not None:
        monkeypatch.setenv("DAEDALUS_HOME", daedalus_home)
    else:
        monkeypatch.delenv("DAEDALUS_HOME", raising=False)

    monkeypatch.setattr(sys, "argv", argv or ["daedalus", "gateway", "start"])

    from daedalus_cli.main import _apply_profile_override
    _apply_profile_override()

    return os.environ.get("DAEDALUS_HOME")


class TestApplyProfileOverrideDaedalusHomeGuard:
    """Regression guard for issue #22502.

    Verifies that DAEDALUS_HOME pointing to the daedalus root does NOT suppress
    the active_profile check, while DAEDALUS_HOME already pointing to a
    profile directory IS trusted as-is.
    """

    def test_daedalus_home_at_root_with_active_profile_is_redirected(
        self, tmp_path, monkeypatch
    ):
        """DAEDALUS_HOME=/root/.daedalus + active_profile=coder must redirect
        DAEDALUS_HOME to .../profiles/coder.

        Bug scenario from #22502: systemd sets DAEDALUS_HOME to the daedalus root
        and the user switches to a profile via `daedalus profile use`.
        Before the fix, the guard returned early and active_profile was ignored.
        """
        daedalus_root = tmp_path / ".daedalus"
        daedalus_root.mkdir(parents=True, exist_ok=True)

        result = _run_apply_profile_override(
            tmp_path,
            monkeypatch,
            daedalus_home=str(daedalus_root),
            active_profile="coder",
        )

        assert result is not None, "DAEDALUS_HOME must be set after profile redirect"
        assert "profiles" in result, (
            f"Expected DAEDALUS_HOME to point into profiles/ dir, got: {result!r}"
        )
        assert result.endswith("coder"), (
            f"Expected DAEDALUS_HOME to end with 'coder', got: {result!r}"
        )

    def test_daedalus_home_already_profile_dir_is_trusted(self, tmp_path, monkeypatch):
        """DAEDALUS_HOME=.../profiles/coder must not be overridden even when
        active_profile says something different.

        Preserves the child-process inheritance contract: a subprocess spawned
        with DAEDALUS_HOME already set to a specific profile must stay in that
        profile.
        """
        daedalus_root = tmp_path / ".daedalus"
        profile_dir = daedalus_root / "profiles" / "coder"
        profile_dir.mkdir(parents=True, exist_ok=True)

        (daedalus_root / "active_profile").write_text("other")

        monkeypatch.setattr(Path, "home", lambda: tmp_path)
        monkeypatch.setenv("DAEDALUS_HOME", str(profile_dir))
        monkeypatch.setattr(sys, "argv", ["daedalus", "gateway", "start"])

        from daedalus_cli.main import _apply_profile_override
        _apply_profile_override()

        assert os.environ.get("DAEDALUS_HOME") == str(profile_dir), (
            "DAEDALUS_HOME must remain unchanged when already pointing to a profile dir"
        )

    def test_daedalus_home_unset_reads_active_profile(self, tmp_path, monkeypatch):
        """Classic case: DAEDALUS_HOME unset + active_profile=coder must set
        DAEDALUS_HOME to the profile directory (existing behaviour must not regress).
        """
        result = _run_apply_profile_override(
            tmp_path,
            monkeypatch,
            daedalus_home=None,
            active_profile="coder",
        )

        assert result is not None
        assert "coder" in result

    def test_sudo_explicit_profile_resolves_invoking_users_profile(self, tmp_path, monkeypatch):
        """sudo elias ... should resolve `-p elias` under SUDO_USER, not root."""
        root_home = tmp_path / "root"
        user_home = tmp_path / "home" / "daedalus"
        profile_dir = user_home / ".daedalus" / "profiles" / "elias"
        profile_dir.mkdir(parents=True, exist_ok=True)
        (root_home / ".daedalus").mkdir(parents=True, exist_ok=True)

        monkeypatch.setattr(Path, "home", lambda: root_home)
        monkeypatch.setenv("SUDO_USER", "daedalus")
        monkeypatch.delenv("DAEDALUS_HOME", raising=False)
        monkeypatch.setattr(os, "geteuid", lambda: 0, raising=False)
        monkeypatch.setattr(sys, "argv", ["daedalus", "-p", "elias", "gateway", "install", "--system"])

        import pwd

        monkeypatch.setattr(pwd, "getpwnam", lambda name: SimpleNamespace(pw_dir=str(user_home)))

        from daedalus_cli.main import _apply_profile_override
        _apply_profile_override()

        assert os.environ.get("DAEDALUS_HOME") == str(profile_dir)
        assert sys.argv == ["daedalus", "gateway", "install", "--system"]

    def test_daedalus_home_unset_default_profile_no_redirect(self, tmp_path, monkeypatch):
        """active_profile=default must not redirect DAEDALUS_HOME."""
        daedalus_root = tmp_path / ".daedalus"
        daedalus_root.mkdir(parents=True, exist_ok=True)

        monkeypatch.setattr(Path, "home", lambda: tmp_path)
        monkeypatch.delenv("DAEDALUS_HOME", raising=False)
        monkeypatch.setattr(sys, "argv", ["daedalus", "gateway", "start"])
        (daedalus_root / "active_profile").write_text("default")

        from daedalus_cli.main import _apply_profile_override
        _apply_profile_override()

        assert os.environ.get("DAEDALUS_HOME") is None

    def test_subcommand_profile_flag_is_not_consumed(self, tmp_path, monkeypatch):
        """Command argv flags named --profile must stay with that command.

        Docker Desktop's MCP Toolkit uses `docker mcp gateway run --profile ...`.
        When that argv is passed through `daedalus mcp add --args`, the early
        profile pre-parser must not interpret the Docker profile as a Daedalus
        profile.
        """
        daedalus_root = tmp_path / ".daedalus"
        daedalus_root.mkdir(parents=True, exist_ok=True)
        argv = [
            "daedalus",
            "mcp",
            "add",
            "docker-research",
            "--command",
            "docker",
            "--args",
            "mcp",
            "gateway",
            "run",
            "--profile",
            "research",
        ]

        monkeypatch.setattr(Path, "home", lambda: tmp_path)
        monkeypatch.delenv("DAEDALUS_HOME", raising=False)
        monkeypatch.setattr(sys, "argv", list(argv))

        from daedalus_cli.main import _apply_profile_override
        _apply_profile_override()

        assert os.environ.get("DAEDALUS_HOME") is None
        assert sys.argv == argv

    def test_profile_after_chat_subcommand_is_still_consumed(self, tmp_path, monkeypatch):
        """Profile flags historically work after normal Daedalus subcommands."""
        result = _run_apply_profile_override(
            tmp_path,
            monkeypatch,
            daedalus_home=None,
            active_profile="coder",
            argv=["daedalus", "chat", "-p", "coder", "-q", "hello"],
        )

        assert result is not None
        assert result.endswith("coder")
        assert sys.argv == ["daedalus", "chat", "-q", "hello"]

    def test_top_level_profile_after_value_flag_is_consumed(self, tmp_path, monkeypatch):
        """Top-level --profile still works after other top-level value flags."""
        result = _run_apply_profile_override(
            tmp_path,
            monkeypatch,
            daedalus_home=None,
            active_profile="coder",
            argv=["daedalus", "-m", "gpt-5", "--profile", "coder", "chat"],
        )

        assert result is not None
        assert result.endswith("coder")
        assert sys.argv == ["daedalus", "-m", "gpt-5", "chat"]

    def test_top_level_profile_after_continue_flag_is_consumed(self, tmp_path, monkeypatch):
        """--continue has an optional value, so a following --profile is a flag."""
        result = _run_apply_profile_override(
            tmp_path,
            monkeypatch,
            daedalus_home=None,
            active_profile="coder",
            argv=["daedalus", "--continue", "--profile", "coder"],
        )

        assert result is not None
        assert result.endswith("coder")
        assert sys.argv == ["daedalus", "--continue"]
