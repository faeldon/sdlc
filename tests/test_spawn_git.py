"""The test harness starts git by `posix_spawn` on macOS (396): `conftest.py` wraps
`subprocess.Popen.__init__` so an eligible `git` call takes CPython's spawn path, not fork and
exec, and passes every other call through as it was given."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import conftest
import pytest
from in_process import _Guarded

MACOS = sys.platform == "darwin"
CONFTEST = Path(__file__).with_name("conftest.py")
ON = MACOS and os.environ.get("SDLC_TESTS_FORK_GIT") != "1"
needs_wrapper = pytest.mark.skipif(not ON, reason="the wrapper is on only on macOS, unswitched")


@pytest.fixture
def spawns(monkeypatch) -> list[str]:
    """Each executable `os.posix_spawn` is given, the call still made."""
    seen: list[str] = []
    real = os.posix_spawn

    def record(path, *args, **kwargs):
        seen.append(os.fsdecode(path))
        return real(path, *args, **kwargs)

    monkeypatch.setattr(os, "posix_spawn", record)
    return seen


class _Stop(Exception):
    pass


@pytest.fixture
def given(monkeypatch) -> list[tuple]:
    """Each call the interpreter's own `__init__` is given, as `(args, rest, kwargs)`; it is
    never made, so a call here starts nothing."""
    calls: list[tuple] = []

    def record(self, args, *rest, **kwargs):
        calls.append((args, rest, kwargs))
        raise _Stop

    monkeypatch.setattr(conftest, "_REAL_INIT", record)
    return calls


def _through(given: list[tuple], args, *rest, **kwargs) -> tuple:
    with pytest.raises(_Stop):
        subprocess.Popen(args, *rest, **kwargs)
    return given[-1]


def _fake_git(folder: Path) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    git = folder / "git"
    git.write_text('#!/bin/sh\necho fake git "$@"\n', encoding="utf-8", newline="\n")
    git.chmod(0o755)
    return git


@needs_wrapper
def test_a_plain_git_call_is_spawned(spawns):
    out = subprocess.run(["git", "--version"], capture_output=True, text=True, check=True)
    assert out.stdout.startswith("git version")
    assert spawns == [shutil.which("git")]


@needs_wrapper
def test_a_git_call_under_guarded_is_spawned(spawns):
    proc = _Guarded(["git", "--version"], stdout=subprocess.PIPE, text=True)
    out, _ = proc.communicate()
    assert proc.returncode == 0 and out.startswith("git version")
    assert spawns == [shutil.which("git")]


@needs_wrapper
def test_the_git_spawned_is_the_one_the_call_s_path_finds(tmp_path, spawns):
    git = _fake_git(tmp_path / "bin")
    env = {**os.environ, "PATH": f"{git.parent}{os.pathsep}{os.environ['PATH']}"}
    out = subprocess.run(["git", "x"], env=env, capture_output=True, text=True, check=True)
    assert out.stdout.split() == ["fake", "git", "x"]
    assert spawns == [str(git)]


@needs_wrapper
def test_without_an_env_the_process_s_path_finds_git(tmp_path, monkeypatch, spawns):
    git = _fake_git(tmp_path / "bin")
    monkeypatch.setenv("PATH", f"{git.parent}{os.pathsep}{os.environ['PATH']}")
    out = subprocess.run(["git", "y"], capture_output=True, text=True, check=True)
    assert out.stdout.split() == ["fake", "git", "y"]
    assert spawns == [str(git)]


@needs_wrapper
def test_a_git_added_to_a_folder_already_on_path_is_found(tmp_path, monkeypatch, spawns):
    folder = tmp_path / "bin"
    folder.mkdir()
    monkeypatch.setenv("PATH", f"{folder}{os.pathsep}{os.environ['PATH']}")
    subprocess.run(["git", "--version"], capture_output=True, check=True)
    git = _fake_git(folder)
    out = subprocess.run(["git", "z"], capture_output=True, text=True, check=True)
    assert out.stdout.split() == ["fake", "git", "z"]
    assert len(spawns) == 2 and spawns[0] != str(git) and spawns[1] == str(git)


@needs_wrapper
def test_an_eligible_call_gets_git_s_path_and_close_fds_false(given):
    args, rest, kwargs = _through(given, ["git", "rev-parse"], stdout=subprocess.PIPE)
    assert args == ["git", "rev-parse"] and rest == ()
    assert kwargs == {
        "stdout": subprocess.PIPE,
        "executable": shutil.which("git"),
        "close_fds": False,
    }


@needs_wrapper
def test_a_tuple_argv_is_eligible(given):
    _, _, kwargs = _through(given, ("git", "rev-parse"))
    assert kwargs["executable"] == shutil.which("git")


PASSED_THROUGH = [
    ({"cwd": "."}, "cwd"),
    ({"preexec_fn": lambda: None}, "preexec_fn"),
    ({"pass_fds": (0,)}, "pass_fds"),
    ({"start_new_session": True}, "start_new_session"),
    ({"process_group": 0}, "process_group"),
    ({"user": os.getuid() if hasattr(os, "getuid") else 0}, "user"),
    ({"group": os.getgid() if hasattr(os, "getgid") else 0}, "group"),
    ({"extra_groups": []}, "extra_groups"),
    ({"umask": 0o22}, "umask"),
    ({"shell": False}, "shell"),
    ({"executable": "/usr/bin/git"}, "executable"),
    ({"close_fds": True}, "close_fds"),
    ({"env": {"HOME": "/"}}, "an env with no PATH"),
    ({"env": {"PATH": "/nowhere-at-all"}}, "a PATH with no git"),
]


@needs_wrapper
@pytest.mark.parametrize(
    "kwargs", [k for k, _ in PASSED_THROUGH], ids=[i for _, i in PASSED_THROUGH]
)
def test_a_call_with_an_argument_that_rules_out_spawn_passes_through(given, kwargs):
    assert _through(given, ["git", "rev-parse"], **kwargs) == (["git", "rev-parse"], (), kwargs)


@needs_wrapper
@pytest.mark.parametrize(
    "args",
    ["git rev-parse", b"git", ["/usr/bin/git", "rev-parse"], [b"git"], ["gitx"], [], ["sh", "git"]],
    ids=["a string", "bytes", "a path to git", "bytes git", "another name", "empty", "git second"],
)
def test_an_argv_that_is_not_a_bare_git_passes_through(given, args):
    assert _through(given, args) == (args, (), {})


@needs_wrapper
def test_an_extra_positional_argument_passes_through(given):
    assert _through(given, ["git", "rev-parse"], -1) == (["git", "rev-parse"], (-1,), {})


@needs_wrapper
def test_with_no_path_in_the_process_a_call_passes_through(given, monkeypatch):
    monkeypatch.delenv("PATH")
    assert _through(given, ["git", "rev-parse"]) == (["git", "rev-parse"], (), {})


@needs_wrapper
def test_a_replaced_which_is_never_called(given, monkeypatch):
    git = shutil.which("git")
    monkeypatch.setattr(shutil, "which", lambda name: None)
    _, _, kwargs = _through(given, ["git", "rev-parse"])
    assert kwargs["executable"] == git


@pytest.mark.portable
def test_the_wrapper_is_on_only_on_macos_unswitched():
    wrapped = getattr(subprocess.Popen.__init__, "__wrapped__", None) is not None
    assert wrapped == ON
    real = conftest._REAL_INIT
    assert (real.__module__, real.__qualname__) == ("subprocess", "Popen.__init__")


@pytest.mark.parametrize(
    ("platform", "switch"), [("linux", None), ("win32", None), ("darwin", "1")]
)
def test_install_leaves_popen_alone_off_macos_or_switched(monkeypatch, platform, switch):
    monkeypatch.setattr(subprocess.Popen, "__init__", conftest._REAL_INIT)
    environ = {} if switch is None else {"SDLC_TESTS_FORK_GIT": switch}
    conftest._install(platform, environ)
    assert subprocess.Popen.__init__ is conftest._REAL_INIT


def test_install_wraps_once_on_macos(monkeypatch):
    monkeypatch.setattr(subprocess.Popen, "__init__", conftest._REAL_INIT)
    conftest._install("darwin", {})
    conftest._install("darwin", {"SDLC_TESTS_FORK_GIT": "0"})
    assert subprocess.Popen.__init__ is conftest._spawn_git
    assert subprocess.Popen.__init__.__wrapped__ is conftest._REAL_INIT


SECOND_IMPORT = """\
import importlib.util, subprocess, sys
def load(name):
    spec = importlib.util.spec_from_file_location(name, sys.argv[1])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
first, second = load("first"), load("second")
init = subprocess.Popen.__init__
print(init.__module__, getattr(init, "__wrapped__", init).__module__)
print(second._REAL_INIT is getattr(init, "__wrapped__", init))
"""


@pytest.mark.parametrize(("switch", "module"), [("1", "subprocess"), ("0", "first")])
def test_a_child_importing_conftest_twice_wraps_once_or_not_at_all(switch, module):
    if switch == "0" and not MACOS:
        module = "subprocess"
    env = {**os.environ, "SDLC_TESTS_FORK_GIT": switch}
    out = subprocess.run(
        [sys.executable, "-c", SECOND_IMPORT, str(CONFTEST)],
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    assert out.stdout.split() == [module, "subprocess", "True"]


@needs_wrapper
def test_a_test_standing_in_another_platform_still_spawns_git(monkeypatch, spawns):
    """A test that sets `sys.platform` to `win32` (`test_factory_agent.py`'s) leaves the lookup
    on this machine's own rules: `shutil.which` would take its Windows branch."""
    git = shutil.which("git")
    monkeypatch.setattr(sys, "platform", "win32")
    out = subprocess.run(["git", "--version"], capture_output=True, text=True, check=True)
    assert out.stdout.startswith("git version")
    assert spawns == [git]
