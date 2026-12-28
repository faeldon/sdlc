"""What every test shares."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

# Git started by `posix_spawn` on macOS (396). The suite starts git about 200,000 times, nearly
# all from inside a worker, and on macOS fork and exec is where a gate's time goes. CPython takes
# its `posix_spawn` path only for a call whose `executable` has a directory part and whose
# `close_fds` is false, with none of the arguments in `_FORKS` that rule it out; the scripts call a
# bare `git` with the default `close_fds=True`, so every start forks. `_spawn_git()` gives an
# eligible call the `git` its own `PATH` finds and `close_fds=False` (every descriptor Python opens
# is non-inheritable, PEP 446, so git is handed none it didn't get before), and passes every other
# call through as given. It replaces `Popen.__init__` on the class, so it reaches every subclass and
# every reference taken earlier (`in_process._Guarded`). `SDLC_TESTS_FORK_GIT=1` turns it off.
# The shipped scripts are untouched: a script run as a process forks its own git, as a host's does.
_INIT = subprocess.Popen.__init__
_REAL_INIT = getattr(_INIT, "__wrapped__", _INIT)
_FORKS = frozenset(
    {
        "preexec_fn",
        "pass_fds",
        "cwd",
        "start_new_session",
        "process_group",
        "user",
        "group",
        "extra_groups",
        "umask",
        "shell",
        "executable",
        "close_fds",
    }
)


def _find_git(path: str) -> str | None:
    """The first `git` on `path` that is an executable file, by POSIX's rules whatever a test
    stands in for `sys.platform` or `shutil.which`; None for none, or one with no folder. Looked
    up on every call: a test may add a fake `git` to a folder already on `PATH`."""
    for folder in path.split(os.pathsep):
        git = os.path.join(folder, "git")
        if folder and os.path.isfile(git) and os.access(git, os.X_OK):
            return git
    return None


def _spawn_git(self, args, *rest, **kwargs) -> None:
    """`Popen.__init__`, giving a bare `git` call with nothing that rules out `posix_spawn` the
    `git` on the call's `PATH` and `close_fds=False`; any other call goes through as given."""
    if (
        not rest
        and isinstance(args, (list, tuple))
        and args
        and args[0] == "git"
        and type(args[0]) is str
        and _FORKS.isdisjoint(kwargs)
    ):
        env = kwargs.get("env")
        path = (os.environ if env is None else env).get("PATH")
        git = _find_git(path) if isinstance(path, str) else None
        if git:
            kwargs = {**kwargs, "executable": git, "close_fds": False}
    _REAL_INIT(self, args, *rest, **kwargs)


_spawn_git.__wrapped__ = _REAL_INIT


def _install(platform: str, environ) -> None:
    """Wrap `Popen.__init__` on macOS unless `SDLC_TESTS_FORK_GIT=1`, once however often the
    module is imported; anywhere else it stays the interpreter's own."""
    if platform != "darwin" or environ.get("SDLC_TESTS_FORK_GIT") == "1":
        return
    if getattr(subprocess.Popen.__init__, "__wrapped__", None) is None:
        subprocess.Popen.__init__ = _spawn_git


_install(sys.platform, os.environ)


def pytest_addoption(parser) -> None:
    """`--round`, which `./check.sh --round` passes, a factory build round's gate (445); and
    `--rest`, which `./check.sh --rest` passes, a landing's run of what that round left out
    (484); and `--failed`, which `./check.sh --failed` passes, a bisected landing prefix's run of
    the tests the red tip's gate record names (564); and `--static`, which `./check.sh` passes
    first, only the static tests `static_gate.STATIC` names (646)."""
    parser.addoption(
        "--static",
        action="store_true",
        help="the static tests check.sh runs first: only those static_gate.py names",
    )
    parser.addoption(
        "--round",
        action="store_true",
        help="a build round's gate: leave out the slow tests round_gate.py names unless "
        "SDLC_CHANGED holds one of their triggers, and, with a current impact map, every test "
        "none of whose reads SDLC_CHANGED holds (impact_gate.py)",
    )
    parser.addoption(
        "--rest",
        action="store_true",
        help="a landing's remainder: only the tests --round leaves out for the same SDLC_CHANGED",
    )
    parser.addoption(
        "--failed",
        action="store_true",
        help="a bisected landing prefix: only the tests the red gate record in SDLC_RED_GATE "
        "(attempt SDLC_RED_ATTEMPT) names as failed, or every test when it names none",
    )


def _failed_ids() -> list[str] | None:
    """The ids `failed_gate.IDS_ENV` holds, one a line, when it is set, as a remote bisect's
    runner sets it (572 R12), None when it holds none; else the ids the red gate record names
    (`failed_gate.named()`, the reader `check.sh --failed` runs), or None."""
    import failed_gate

    if (told := os.environ.get(failed_gate.IDS_ENV)) is not None:
        return [line.strip() for line in told.splitlines() if line.strip()] or None
    return failed_gate.named(
        os.environ.get(failed_gate.GATE_ENV), os.environ.get(failed_gate.ATTEMPT_ENV)
    )[0]


def pytest_collection_modifyitems(config, items) -> None:
    """Under `--round`, the tests `round_gate.deselect()` leaves out for the round's changed paths
    in `SDLC_CHANGED` are deselected, and counted as pytest counts any, and then those the
    impact map cuts (`_narrow()`, 657); under `--rest`, every test but `round_gate.deselect()`'s
    leave-out is, never narrowed by the map (484 R8, 657 R4); with neither, every test runs,
    whatever `SDLC_CHANGED` holds. Under `--failed` (564 R12), every test but those the red gate
    record names is deselected; a record that names none deselects nothing, so the whole suite
    runs.
    Under `--static` (646), every test but those `static_gate.STATIC` names is; an id it names
    that isn't collected, or a test of the set that takes a fixture, is a usage error."""
    rest = config.getoption("rest")
    if config.getoption("static"):
        if rest or config.getoption("round") or config.getoption("failed"):
            raise pytest.UsageError("--static picks its own tests: never with --round, --rest "
                                    "or --failed")  # fmt: skip
        _keep_static(config, items)
        return
    if config.getoption("failed"):
        if rest or config.getoption("round"):
            raise pytest.UsageError("--failed bisects a landing: never with --round or --rest")
        if (ids := _failed_ids()) is not None:
            named = set(ids)
            dropped = [i for i in items if i.nodeid not in named]
            if dropped:
                config.hook.pytest_deselected(items=dropped)
                items[:] = [i for i in items if i.nodeid in named]
        return
    if not config.getoption("round") and not rest:
        return
    if rest and config.getoption("round"):
        raise pytest.UsageError("--round and --rest split the suite: give one")
    import round_gate

    kept, dropped = round_gate.deselect(items, os.environ.get("SDLC_CHANGED"), config.rootpath)
    if rest:
        kept, dropped = dropped, kept
    else:
        kept, cut = _narrow(config, kept)
        dropped = [*dropped, *cut]
    if dropped:
        config.hook.pytest_deselected(items=dropped)
        items[:] = kept


# Set when a round's map cut at least one test and left none (657 R6), on `config.stash`, and
# handed from an xdist worker to the controller, which collects nothing, in its `workeroutput`.
_EMPTIED = pytest.StashKey[bool]()
_EMPTIED_KEY = "sdlc_impact_emptied"


def _narrow(config, items: list) -> tuple[list, list]:
    """Under `--round`, `items` split into those the map keeps and those it cuts
    (`impact_gate.narrow()`, 657), or all kept when `impact_gate.ruling()` gives no map."""
    import impact_gate

    m, _ = impact_gate.ruling(os.environ, config.rootpath)
    if m is None:
        return items, []
    kept, cut = impact_gate.narrow(items, m, impact_gate.changed_of(os.environ) or [])
    if cut and not kept:
        config.stash[_EMPTIED] = True
        if hasattr(config, "workeroutput"):
            config.workeroutput[_EMPTIED_KEY] = True
    return kept, cut


@pytest.hookimpl(optionalhook=True)
def pytest_testnodedown(node, error) -> None:
    """An xdist worker's word that the map emptied its round, kept where the controller's
    `pytest_sessionfinish` reads it."""
    if getattr(node, "workeroutput", {}).get(_EMPTIED_KEY):
        node.config.stash[_EMPTIED] = True


def pytest_ignore_collect(collection_path, config) -> bool | None:
    """Under `--static`, a test file the set names no test of is never collected, so the step
    costs the set's own files alone; otherwise pytest decides."""
    if not config.getoption("static") or not collection_path.is_file():
        return None
    import static_gate

    rel = collection_path.relative_to(config.rootpath) if collection_path.is_relative_to(
        config.rootpath) else None  # fmt: skip
    return None if rel is not None and rel.as_posix() in static_gate.files() else True


def _keep_static(config, items) -> None:
    """`items` cut to `static_gate.STATIC`, the rest deselected; refused, as a usage error, when
    an id the set names isn't collected or a test kept takes a fixture."""
    import static_gate

    if gone := static_gate.missing(items):
        raise pytest.UsageError(f"--static names tests not collected: {', '.join(gone)}")
    kept, dropped = static_gate.keep(items)
    if bad := static_gate.offenders(kept):
        raise pytest.UsageError(f"--static's tests stay static; each takes a fixture: "
                                f"{', '.join(bad)}")  # fmt: skip
    if dropped:
        config.hook.pytest_deselected(items=dropped)
        items[:] = kept


def pytest_sessionfinish(session, exitstatus) -> None:
    """Under `--rest`, a round that left nothing out leaves nothing to run: pytest's exit 5 (no
    tests) is then a pass, and only then (484 R8). Under `--failed`, exit 5 is a pass when the red
    record named ids, none of which exists here: the tests that failed at the tip aren't in this
    prefix's tree, so none of them fails here (564 R12). Under `--round`, exit 5 is a pass when
    the map cut at least one test and left none, and only then (657 R6): a shard whose files it
    cut entirely. A plain run keeps no tolerance for it."""
    if exitstatus == 5 and session.config.getoption("failed") and _failed_ids() is not None:
        session.exitstatus = 0
        return
    if exitstatus == 5 and session.config.getoption("round"):
        if session.config.stash.get(_EMPTIED, False):
            session.exitstatus = 0
        return
    if exitstatus != 5 or not session.config.getoption("rest"):
        return
    import round_gate

    if not round_gate.left_out(os.environ.get("SDLC_CHANGED")):
        session.exitstatus = 0


@pytest.fixture(scope="session", autouse=True)
def git_identity(tmp_path_factory):
    """`close` commits on main, so the git it runs needs an author, as a host's git has one. And
    git, in every test and in every child it starts, reads no global or system config (353): a
    person's `commit.gpgsign` or `init.defaultBranch` never reaches a test, and a test that needs
    a setting sets it itself. Set once a session on a `MonkeyPatch` of its own, so a test's own
    `monkeypatch.undo()` never takes any of it away; a test's own patch still lasts that test.
    Nor does git's default global ignore or attributes file, which it reads whatever config it
    is given (413): the config names empty ones. Nor does a scratch repo run git's automatic gc or
    maintenance (420), which detaches after a commit and repacks while the test's next git call
    reads `HEAD`."""
    folder = tmp_path_factory.mktemp("git")
    for name in ("ignore", "attributes"):
        (folder / name).write_text("", encoding="utf-8", newline="\n")
    path = folder / "gitconfig"
    path.write_text(
        f"[core]\n\texcludesFile = {(folder / 'ignore').as_posix()}\n"
        f"\tattributesFile = {(folder / 'attributes').as_posix()}\n"
        "[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n",
        encoding="utf-8",
        newline="\n",
    )
    with pytest.MonkeyPatch.context() as patched:
        patched.setenv("GIT_CONFIG_GLOBAL", str(path))
        patched.setenv("GIT_CONFIG_NOSYSTEM", "1")
        for role in ("AUTHOR", "COMMITTER"):
            patched.setenv(f"GIT_{role}_NAME", "t")
            patched.setenv(f"GIT_{role}_EMAIL", "t@t")
        yield


@pytest.fixture(scope="session", autouse=True)
def empty_git_template(tmp_path_factory):
    """Every repo the suite inits, in a test's process or any child it starts, is made from an
    empty template (467): git's default copies 16 sample hooks, `description` and `info/exclude`
    into each, which no test reads, and a full run makes thousands of repos. The template holds
    only the empty `hooks/` and `info/` folders, which git copies too, so a test or script that
    writes a hook or `info/exclude` finds its folder as before. Set once a session on a
    `MonkeyPatch` of its own, as `git_identity` sets git's config, so a test's own
    `monkeypatch.undo()` never takes it away; only the suite sets it, never a real gate."""
    folder = tmp_path_factory.mktemp("git-template")
    for name in ("hooks", "info"):
        (folder / name).mkdir()
    with pytest.MonkeyPatch.context() as patched:
        patched.setenv("GIT_TEMPLATE_DIR", str(folder))
        yield


@pytest.fixture(scope="session", autouse=True)
def no_memory_reading_beneath():
    """The suite's memory switch, `SDLC_NO_MEMORY_READING=1`, set once a session on a
    `MonkeyPatch` of its own, as `git_identity` sets git's config (458): a test's own
    `monkeypatch.undo()` takes `no_memory_reading`'s stub away, and with it the switch, so a gate
    it runs after would read this machine's memory and wait in `machine_slots()` under pressure.
    Beneath the test's patches, `memory_pressure()` still gives no reading; a `real_memory` test
    still removes it on its own monkeypatch."""
    with pytest.MonkeyPatch.context() as patched:
        patched.setenv("SDLC_NO_MEMORY_READING", "1")
        yield


@pytest.fixture(scope="session", autouse=True)
def no_impact_map():
    """No map for any `pytest --round` a test starts (657 R5): `SDLC_IMPACT_MAP` empty, which
    `impact_gate.where()` reads as none, so a test's child never narrows by this machine's map
    unless the test names one. Set once a session on a `MonkeyPatch` of its own, as
    `no_memory_reading_beneath` sets its switch."""
    with pytest.MonkeyPatch.context() as patched:
        patched.setenv("SDLC_IMPACT_MAP", "")
        yield


def _said(output) -> str:
    """A process's captured output as text: bytes decoded, None as empty."""
    if isinstance(output, bytes):
        return output.decode("utf-8", errors="replace")
    return output or ""


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """A test failing on a `CalledProcessError` shows what the command said (420): its captured
    stderr, else its stdout, as a section of the report, which pytest otherwise leaves at the
    command and its exit. It only adds a section; the outcome is pytest's."""
    report = yield
    error = call.excinfo.value if call.excinfo else None
    if isinstance(error, subprocess.CalledProcessError):
        said = _said(error.stderr).strip() or _said(error.stdout).strip()
        cmd = error.cmd
        shown = " ".join(map(str, cmd)) if isinstance(cmd, (list, tuple)) else str(cmd)
        if said:
            report.sections.append((f"output of `{shown}`", said))
    return report


@pytest.fixture(autouse=True)
def no_machine_hold(monkeypatch) -> None:
    """A test never inherits the weight an agent session holds (355 R7): the factory tells every
    agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
    needs it sets it itself."""
    monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)


@pytest.fixture
def as_the_person(monkeypatch) -> None:
    """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    running the suite would see the person's write refused. Named, never autouse: a test of that
    refusal sets the variable itself and still sees it."""
    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)


def _factory_scripts() -> list[ModuleType]:
    """Every copy of `factory.py` the test modules loaded by path: those with a
    `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""
    return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]


@pytest.fixture(autouse=True)
def no_command_slots(monkeypatch) -> None:
    """A test never takes per-command holds unasked, nor runs `claude --version` (374 R3): per
    command is the default (363), so each loaded `factory.py`'s `_claude_version()` gives no
    version, and every session falls back to its whole-session hold; nor does a session's
    `CLAUDE_CODE_SHELL_PREFIX` reach a test. A test of per-command holds stands in its own
    version (`slots_on`)."""
    monkeypatch.delenv("CLAUDE_CODE_SHELL_PREFIX", raising=False)
    for script in _factory_scripts():
        monkeypatch.setattr(script, "_claude_version", lambda: None)


@pytest.fixture(autouse=True)
def no_session_listing(request, monkeypatch) -> None:
    """A sweep in a test never lists this machine's sessions (627): each loaded `factory.py`'s
    `live_sessions()` reads none, with a fixed why; a test marked `real_sessions` runs it, against
    the `claude` it puts on PATH."""
    if request.node.get_closest_marker("real_sessions"):
        return
    for script in _factory_scripts():
        monkeypatch.setattr(script, "live_sessions", lambda: (None, "not read in a test"))


def _scripts_that_read_memory() -> list[ModuleType]:
    """Every copy of `factory.py` and `sdlc.py` the test modules loaded by path (each a global of
    some module in `sys.modules`, never one itself): those with a `memory_pressure()`."""
    found: dict[int, ModuleType] = {}
    for module in list(sys.modules.values()):
        for value in list(getattr(module, "__dict__", {}).values()):
            if isinstance(value, ModuleType) and hasattr(value, "MEMORY_POLL"):
                found[id(value)] = value
    return list(found.values())


@pytest.fixture(autouse=True)
def no_memory_reading(request, monkeypatch) -> None:
    """A gate in a test never reads this machine's memory (237): a suite run under pressure would
    otherwise stall its own gates for up to `SLOT_WAIT`. Each loaded script's `memory_pressure()`
    gives no reading, and `SDLC_NO_MEMORY_READING=1` (the scripts' `NO_MEMORY_READING`) turns it off
    in every child process a test starts (239); a test marked `real_memory` reads the machine, and
    a test's own stand-in replaces this one."""
    if request.node.get_closest_marker("real_memory"):
        monkeypatch.delenv("SDLC_NO_MEMORY_READING", raising=False)
        return
    monkeypatch.setenv("SDLC_NO_MEMORY_READING", "1")
    for script in _scripts_that_read_memory():
        # 491: a `factory.py`'s reading is its `machine_pool.py`'s.
        monkeypatch.setattr(
            getattr(script, "machine_pool", script), "memory_pressure", lambda: None
        )


@pytest.fixture(autouse=True)
def no_cpu_reading(request, monkeypatch) -> None:
    """A step in a test never reads this machine's CPU (366 R15): `SDLC_NO_CPU_READING=1` (the
    factory's `NO_CPU_READING`) makes `cpu_reading()` give none, in this process and every child,
    so every step admits by its fixed weight unless a test stands a reading in; a test marked
    `real_cpu` reads the machine."""
    if request.node.get_closest_marker("real_cpu"):
        monkeypatch.delenv("SDLC_NO_CPU_READING", raising=False)
        return
    monkeypatch.setenv("SDLC_NO_CPU_READING", "1")


# GitHub, as a fake `gh` on PATH that keeps its issues in a JSON file, so the tests that
# reach the tracker run offline: test_archive.py's, and the adoption test that closes one.
FAKE_GH = r"""#!/usr/bin/env python3
import json, os, sys

path = os.environ["FAKE_GH_STATE"]
fail = os.environ.get("FAKE_GH_FAIL", "")
start = int(os.environ.get("FAKE_GH_START", "0"))
st = json.load(open(path)) if os.path.exists(path) else {"issues": [], "calls": []}
args = sys.argv[1:]
st["calls"].append(args)


def save():
    # By a replace, so a test that reads the state while a call runs never sees half of it.
    with open(f"{path}.{os.getpid()}", "w") as f:
        json.dump(st, f)
    os.replace(f"{path}.{os.getpid()}", path)


def done(code=0, out=None):
    save()
    if out is not None:
        print(out)
    sys.exit(code)


def find(ref):
    for i in st["issues"]:
        if ref in (i["url"], str(i["number"])):
            return i
    return None


def top():
    return max([start] + [i["number"] for i in st["issues"]])


def every(flag):
    return [args[k + 1] for k, a in enumerate(args) if a == flag]


def said(body, url=None):
    # A comment as gh gives it: who wrote it and when, the clock one tick per comment, and, on an
    # issue, its URL with its database id and the author's association (558).
    st["clock"] = st.get("clock", 0) + 1
    who = os.environ.get("FAKE_GH_USER", "me")
    out = {"body": body, "author": {"login": who}, "createdAt": f"2026-10-26T00:{st['clock']:04d}"}
    if url:
        out["url"] = f"{url}#issuecomment-{1000 + st['clock']}"
        out["authorAssociation"] = os.environ.get("FAKE_GH_ASSOC", "OWNER")
    return out


# FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network that
# drops GitHub's answer would (558).
writes = ("issue create", "issue edit", "issue comment", "issue close")
if " ".join(args[:2]) in writes or (args[:1] == ["api"] and "--method" in args):
    st["writes"] = st.get("writes", 0) + 1
    fail_now = st["writes"] == int(os.environ.get("FAKE_GH_FAIL_AFTER") or 0)
else:
    fail_now = False
_done = done


def done(code=0, out=None):
    if fail_now and code == 0:
        save()
        print("boom: the answer was lost", file=sys.stderr)
        sys.exit(1)
    _done(code, out)


def shaped(i, keys):
    # The fields in gh's shapes: objects and connections, not what the state keeps.
    out = {k: i.get(k) for k in keys}
    if "author" in out:
        out["author"] = {"login": i.get("author") or "me"}
    if "parent" in out:
        out["parent"] = {"number": i["parent"]} if i.get("parent") else None
    if "subIssues" in out:
        kids = [{"number": x["number"]} for x in st["issues"] if x.get("parent") == i["number"]]
        out["subIssues"] = {"nodes": kids, "totalCount": len(kids)}
    if "comments" in out:
        out["comments"] = i.get("comments") or []
    if "stateReason" in out:
        # As GitHub words why an issue closed (590).
        out["stateReason"] = {"not planned": "NOT_PLANNED", "completed": "COMPLETED"}.get(
            i.get("reason"), i.get("stateReason"))
    return out


def pr_fails(what):
    # FAKE_GH_FAIL_PR names the pull request call that fails, as the network or GitHub would.
    if what in os.environ.get("FAKE_GH_FAIL_PR", "").split(","):
        print("boom", file=sys.stderr)
        return True
    return False


def pr_waits():
    # A `pr` call hangs while the file FAKE_GH_HOLD_PR names exists (536), its call kept first, so
    # one killed by a timeout is still counted; then it answers from the state as it is by then.
    global st
    held = os.environ.get("FAKE_GH_HOLD_PR")
    if not held or not os.path.exists(held):
        return
    import time
    save()
    for _ in range(3000):
        if not os.path.exists(held):
            break
        time.sleep(0.01)
    st = json.load(open(path))


def pr_shape(p):
    # An open pull request's head is the branch as the remote holds it now.
    bare = os.environ.get("FAKE_GH_REMOTE")
    if bare and p["state"] == "OPEN":
        import subprocess
        seen = subprocess.run(
            ["git", "-C", bare, "rev-parse", "--verify", "-q", "refs/heads/" + p["headRefName"]],
            capture_output=True, text=True)
        p["headRefOid"] = seen.stdout.strip() or p["headRefOid"]
    return p


if fail and args[:2] == ["issue", fail]:
    print("boom", file=sys.stderr)
    done(1)
# FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
if fail == "all":
    print("boom: gh can't reach GitHub", file=sys.stderr)
    done(1)
# An edit carrying this flag fails, as GitHub refuses one field and not the rest.
flag = os.environ.get("FAKE_GH_FAIL_FLAG", "")
if flag and args[:2] == ["issue", "edit"] and flag in args:
    print(f"refused {flag}: missing required scopes [project]", file=sys.stderr)
    done(1)
if args[0] == "label":
    done()
if args[:2] == ["run", "list"]:
    # The workflow runs the state holds, as `gh run list --json` gives them; the tracker keeps
    # only the tip's own. FAKE_GH_SLEEP hangs first, as a slow network does.
    import time
    time.sleep(float(os.environ.get("FAKE_GH_SLEEP") or 0))
    if fail == "run":
        print("boom", file=sys.stderr)
        done(1)
    done(out=st["runs"] if isinstance(st.get("runs"), str) else json.dumps(st.get("runs", [])))
if args[:2] == ["auth", "token"]:
    done(1 if os.environ.get("FAKE_GH_NOAUTH") else 0, out="token")
if args[:2] == ["api", "user"]:
    done(out=os.environ.get("FAKE_GH_USER", "me"))
if args[:2] == ["api", "graphql"]:
    # What the repo allows (527), and auto-merge turned on, each as GitHub answers it.
    asked = " ".join(args)
    if "autoMergeAllowed" in asked:
        if pr_fails("settings"):
            done(1)
        if os.environ.get("FAKE_GH_SIGNED_OUT"):
            print("To get started with GitHub CLI, please run:  gh auth login", file=sys.stderr)
            done(4)
        allowed = {"rebaseMergeAllowed": True, "squashMergeAllowed": False,
                   "mergeCommitAllowed": False, "autoMergeAllowed": True,
                   "deleteBranchOnMerge": True}
        done(out=json.dumps({"data": {"repository": {**allowed, **st.get("allows", {})}}}))
    if "enablePullRequestAutoMerge" in asked:
        refused = st.get("auto_refused")
        if refused:
            print(f"gh: {refused}", file=sys.stderr)
            done(1, out=json.dumps({"data": None, "errors": [{"message": refused}]}))
        one = next(p for p in st["prs"] if f"id={p['id']}" in args)
        wanted = next((a[5:] for a in args if a.startswith("head=")), None)
        if "expectedHeadOid" in asked and pr_shape(one)["headRefOid"] not in (None, wanted):
            print("gh: Head sha didn't match expected head oid.", file=sys.stderr)
            done(1)
        one["autoMergeRequest"] = {"mergeMethod": "REBASE" if "REBASE" in asked else "?"}
        done(out="{}")
asked = next((a for a in args if a.split("?")[0].endswith("/reviews")), None)
if args[0] == "api" and asked:
    # A pull request's reviews (537): each a line, as the tracker's `--jq` leaves it; or one
    # posted, kept with the JSON it was sent as. `review-sent` posts it and loses the answer.
    owner, name, _, number, _ = asked.split("?")[0].removeprefix("repos/").split("/")
    page = f"https://github.com/{owner}/{name}/pull/{number}"
    one = next(p for p in st["prs"] if p["url"] == page)
    held = one.setdefault("reviews", [])
    if "--input" not in args:  # a read
        if pr_fails("reviewed"):
            done(1)
        done(out="\n".join(json.dumps({k: r[k] for k in ("user", "body", "url")}) for r in held))
    if pr_fails("review"):
        done(1)
    sent = json.load(sys.stdin)
    url = f"{page}#pullrequestreview-{len(held) + 1}"
    held.append({"user": os.environ.get("FAKE_GH_USER", "me"), "body": sent["body"], "url": url,
                 "sent": sent})
    if pr_fails("review-sent"):
        done(1)
    done(out=json.dumps({"html_url": url}))
if args[0] == "api" and "--method" in args and "/issues/comments/" in " ".join(args):
    # A comment edited by its database id (558), its edit time the clock's next tick (590).
    wanted = next(a for a in args if "/issues/comments/" in a).rsplit("/", 1)[1]
    for i in st["issues"]:
        for c in i.get("comments") or []:
            if (c.get("url") or "").endswith(f"#issuecomment-{wanted}"):
                c["body"] = json.load(sys.stdin)["body"]
                st["clock"] = st.get("clock", 0) + 1
                c["updatedAt"] = f"2026-10-26T00:{st['clock']:04d}"
                done(out="{}")
    print("Not Found (HTTP 404)", file=sys.stderr)
    done(1)
if args[0] == "api" and any(a.startswith("repos/") and "/issues/comments?" in a for a in args):
    # Every issue's comments in REST's shape (590), those updated at `since` or after, in pages of
    # FAKE_GH_PAGE, printed as `gh api --paginate` prints them: one array after another.
    if fail == "comments":
        print("boom", file=sys.stderr)
        done(1)
    asked = next(a for a in args if "/issues/comments?" in a)
    query = dict(q.split("=", 1) for q in asked.partition("?")[2].split("&") if "=" in q)
    rows = []
    for i in st["issues"]:
        for c in i.get("comments") or []:
            if "#issuecomment-" not in (c.get("url") or ""):
                continue
            rows.append({
                "id": int(c["url"].rsplit("-", 1)[1]), "html_url": c["url"],
                "issue_url": f"https://api.github.com/repos/o/r/issues/{i['number']}",
                "user": {"login": (c.get("author") or {}).get("login")},
                "author_association": c.get("authorAssociation") or "NONE",
                "body": c.get("body") or "", "created_at": c.get("createdAt"),
                "updated_at": c.get("updatedAt") or c.get("createdAt"),
            })
    if query.get("since"):
        rows = [r for r in rows if (r["updated_at"] or "") >= query["since"]]
    rows.sort(key=lambda r: r["id"])
    size = int(os.environ.get("FAKE_GH_PAGE") or 100)
    pages = [rows[k : k + size] for k in range(0, len(rows), size)] or [[]]
    done(out="".join(json.dumps(page) for page in pages))
land = st.get("land", {})
if args[0] == "api" and "/rules/branches/" in args[1]:
    # What the landing question reads (603), each from the state's `land` as GitHub answers it:
    # the rules active on a branch, a list anyone who can read the repo may see; ...
    if land.get("rules") == "fail":
        print("gh: boom (HTTP 500)", file=sys.stderr)
        done(1)
    done(out=json.dumps(land.get("rules", [])))
if args[0] == "api" and args[1].endswith("/protection/required_pull_request_reviews"):
    # ... classic protection's pull request reviews, which GitHub shows only to an admin; ...
    said = land.get("reviews", "off")
    if said == "on":
        done(out=json.dumps({"required_approving_review_count": 1}))
    words = {"off": "Required pull request reviews not enabled", "denied": "Not Found"}[said]
    print(f"gh: {words} (HTTP 404)", file=sys.stderr)
    done(1, out=json.dumps({"message": words, "status": "404"}))
if args[0] == "api" and "/branches/" in args[1]:
    # ... the branch, `missing` where GitHub has no such branch yet; ...
    branch = land.get("branch", "unprotected")
    if branch in ("missing", "fail"):
        words = "Branch not found (HTTP 404)" if branch == "missing" else "boom (HTTP 500)"
        print(f"gh: {words}", file=sys.stderr)
        done(1)
    done(out=json.dumps({"name": args[1].rsplit("/", 1)[1], "protected": branch == "protected"}))
if args[0] == "api" and "/commits?" in args[1]:
    # ... and its commits, newest first, the `page` asked for (the first unless named), a page
    # at most; `empty` as GitHub answers an empty repo.
    commits = land.get("commits", [])
    if commits in ("empty", "fail"):
        words = "Git Repository is empty. (HTTP 409)" if commits == "empty" else "boom (HTTP 500)"
        print(f"gh: {words}", file=sys.stderr)
        done(1)
    query = dict(q.split("=", 1) for q in args[1].partition("?")[2].split("&") if "=" in q)
    rows = [{"sha": f"{k:040x}", "author": {"login": c["login"]} if c.get("login") else None,
             "commit": {"author": {"email": c.get("email", "")}}} for k, c in enumerate(commits)]
    size, page = int(query.get("per_page", 30)), int(query.get("page", 1))
    done(out=json.dumps(rows[(page - 1) * size : page * size]))
if args[0] == "api":
    # Lists from the state, as the `--jq` the tracker passes would leave them.
    for kind in ("milestones", "assignees"):
        if f"/{kind}" in args[1]:
            done(out=json.dumps(st.get(kind, [])))
    done(out=str(top()))
if args[:2] == ["repo", "view"]:
    if "defaultBranchRef" in args:
        if fail == "repo":
            print("boom", file=sys.stderr)
            done(1)
        name = os.environ.get("FAKE_GH_DEFAULT", "main")
        done(out=json.dumps({"defaultBranchRef": {"name": name}}))
    if "isInOrganization" in args:
        if land.get("org") == "fail":
            print("boom", file=sys.stderr)
            done(1)
        done(out=json.dumps({"isInOrganization": land.get("org", False)}))
    done(out="o")
if args[:2] == ["project", "list"]:
    if fail == "project":
        print("error: your authentication token is missing required scopes [read:project]\n"
              "To request it, run:  gh auth refresh -s read:project", file=sys.stderr)
        done(1)
    done(out=json.dumps(st.get("projects", [])))
if args[:2] == ["issue", "list"]:
    keys = ["number", "title", "url", "state"]
    if "--json" in args:
        keys = args[args.index("--json") + 1].split(",")
    wanted = args[args.index("--state") + 1] if "--state" in args else "all"
    # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while it
    # is set, the issues as the first listing under it found them.
    issues = st["issues"]
    if os.environ.get("FAKE_GH_LAG"):
        issues = st.setdefault("lagged", json.loads(json.dumps(st["issues"])))
    found = [i for i in issues if wanted == "all" or i["state"] == wanted.upper()]
    for name in every("--label"):
        found = [i for i in found if name in [lb["name"] for lb in i["labels"]]]
    if "--limit" in args:
        found = found[: int(args[args.index("--limit") + 1])]
    done(out=json.dumps([shaped(i, keys) for i in found]))
if args[:2] == ["issue", "create"]:
    n = top() + 1
    url = f"https://github.com/o/r/issues/{n}"
    st["issues"].append({
        "number": n, "title": args[args.index("--title") + 1], "url": url, "state": "OPEN",
        "labels": [{"name": name} for name in every("--label")], "body": sys.stdin.read(),
        "comments": [], "reason": None, "assignees": every("--assignee"), "blockedBy": [],
    })
    done(out=url)
if args[:2] == ["issue", "edit"]:
    i = find(args[2])
    if "--body-file" in args:
        i["body"] = sys.stdin.read()
    if "--title" in args:
        i["title"] = args[args.index("--title") + 1]
    names = [lb["name"] for lb in i["labels"]]
    names = [x for x in names if x not in every("--remove-label")] + every("--add-label")
    i["labels"] = [{"name": x} for x in names]
    links = i.setdefault("blockedBy", [])
    links[:] = [x for x in links if str(x) not in every("--remove-blocked-by")]
    links += [int(x) for x in every("--add-blocked-by")]
    if "--remove-parent" in args:
        i["parent"] = None
    if "--parent" in args:
        if i.get("parent"):
            print("issue already has a parent", file=sys.stderr)
            done(1)
        i["parent"] = int(args[args.index("--parent") + 1])
    if "--milestone" in args:
        i["milestone"] = args[args.index("--milestone") + 1]
    if "--remove-milestone" in args:
        i["milestone"] = None
    for field, noun in (("projects", "project"), ("assignees", "assignee")):
        have = [x for x in i.get(field) or [] if x not in every(f"--remove-{noun}")]
        i[field] = have + [x for x in every(f"--add-{noun}") if x not in have]
    done()
if args[0] == "pr":
    pr_waits()
    prs = st.setdefault("prs", [])
    if pr_fails(args[1]):
        done(1)
    if args[1] == "list":
        found = [p for p in prs if p["state"] == "OPEN"]
        if "--head" in args:
            found = [p for p in found if p["headRefName"] == args[args.index("--head") + 1]]
        else:
            # Newest first, as gh lists them, of the one base asked for.
            want = args[args.index("--base") + 1]
            found = [p for p in reversed(found) if p["baseRefName"] == want]
            found = found[: int(args[args.index("--limit") + 1])]
        done(out=json.dumps([pr_shape(p) for p in found]))
    if args[1] == "create":
        n = top() + len(prs) + 1000
        head = args[args.index("--head") + 1]
        if any(p["headRefName"] == head and p["state"] == "OPEN" for p in prs):
            print(f"a pull request for branch {head} already exists", file=sys.stderr)
            done(1)
        url = f"https://github.com/o/r/pull/{n}"
        prs.append({
            "number": n, "id": f"PR_{n}", "url": url, "state": "OPEN", "headRefName": head,
            "baseRefName": args[args.index("--base") + 1], "isCrossRepository": False,
            "title": args[args.index("--title") + 1], "body": sys.stdin.read(),
            "headRefOid": None, "mergeCommit": None, "latestReviews": [], "comments": [],
            "statusCheckRollup": [], "mergeable": "MERGEABLE", "autoMergeRequest": None,
        })
        done(out=url)
    one = next((p for p in prs if args[2] in (str(p["number"]), p["url"])), None) or next(
        (p for p in reversed(prs) if p["headRefName"] == args[2]), None)
    if one is None:
        print("no pull requests found", file=sys.stderr)
        done(1)
    if args[1] == "view":
        done(out=json.dumps(pr_shape(one)))
    if args[1] == "edit":
        one["body"] = sys.stdin.read()
        one["title"] = args[args.index("--title") + 1]
        done(out=one["url"])
    if args[1] == "close":
        one["state"] = "CLOSED"
        one["comments"].append(args[args.index("--comment") + 1])
        done()
if args[:2] == ["issue", "comment"]:
    i = find(args[2])
    i["comments"].append(said(sys.stdin.read(), i["url"]))
    done(out=i["comments"][-1]["url"])
if args[:2] == ["issue", "close"]:
    i = find(args[2])
    i["state"], i["reason"] = "CLOSED", args[args.index("--reason") + 1]
    if "--comment" in args:
        i["comments"].append(said(args[args.index("--comment") + 1]))
    done()
if args[:2] == ["issue", "view"]:
    i = find(args[2])
    if i is None:
        done(1)
    keys = args[args.index("--json") + 1].split(",")
    out = shaped(i, keys)
    if "blockedBy" in out:
        # As gh gives it: a GraphQL connection, not a list.
        links = i.get("blockedBy") or []
        out["blockedBy"] = {"nodes": [{"number": x} for x in links], "totalCount": len(links)}
    # And the fields in gh's shapes: objects, not the names the state keeps.
    if "milestone" in out:
        out["milestone"] = {"title": i["milestone"]} if i.get("milestone") else None
    if "projectItems" in keys:
        out["projectItems"] = [{"title": p} for p in i.get("projects") or []]
    if "assignees" in out:
        out["assignees"] = [{"login": a} for a in i.get("assignees") or []]
    done(out=json.dumps(out))
print("unexpected: " + " ".join(args), file=sys.stderr)
done(2)
"""


@pytest.fixture
def gh(tmp_path: Path, monkeypatch):
    """The fake gh on PATH; returns a reader for its state."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
    (bin_dir / "gh").chmod(0o755)
    state = tmp_path / "gh.json"
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    monkeypatch.delenv("FAKE_GH_START", raising=False)
    monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
    monkeypatch.delenv("FAKE_GH_HOLD_PR", raising=False)
    monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
    monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
    return lambda: (
        json.loads(state.read_text(encoding="utf-8"))
        if state.exists()
        else {"issues": [], "calls": []}
    )


# Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
# (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
FAKE_CLAUDE = """\
#!/usr/bin/env python3
import json, os, re, sys

# As a real session streams them (244): a Bash call for each command the reply cites with an
# `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.
def bash_calls(reply, tag):
    cmd, n = None, 0
    for line in reply.splitlines():
        s = line.strip()
        m = re.match(r"exit:\\s*(-?\\d+)", s)
        if s.startswith("$ "):
            cmd = s[2:]
        elif cmd is not None and m:
            code_, n, ident = int(m.group(1)), n + 1, f"toolu_{tag}_{n}"
            use = {"type": "tool_use", "id": ident, "name": "Bash", "input": {"command": cmd}}
            text = "ok" if code_ == 0 else f"Exit code {code_}\\nfailed"
            result = {"tool_use_id": ident, "type": "tool_result", "content": text,
                      "is_error": code_ != 0}
            print(json.dumps({"type": "assistant", "parent_tool_use_id": None,
                              "message": {"role": "assistant", "content": [use]}}))
            print(json.dumps({"type": "user", "parent_tool_use_id": None,
                              "message": {"role": "user", "content": [result]}}))
            cmd = None


with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    f.write(json.dumps({"argv": sys.argv[1:], "cwd": os.getcwd()}) + "\\n")
code = int(os.environ.get("FAKE_CLAUDE_EXIT", "0"))
replies = json.loads(os.environ.get("FAKE_CLAUDE_REPLIES") or "null")
replies = replies or [os.environ.get("FAKE_CLAUDE_REPLY", "")]
figures = json.loads(os.environ.get("FAKE_CLAUDE_FIGURES", "{}"))
# As `--output-format stream-json --verbose` prints a session: each reply an assistant event and
# the result event after it, one JSON object a line.
print(json.dumps({"type": "system", "subtype": "init", "session_id": "s"}))
for i, reply in enumerate(replies):
    bash_calls(reply, i)
    content = [{"type": "text", "text": reply}] if reply else []
    print(json.dumps({"type": "assistant", "message": {"role": "assistant", "content": content}}))
    print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
sys.exit(code)
"""


@pytest.fixture
def claude(tmp_path: Path, monkeypatch):
    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    bin_dir = tmp_path / "claude-bin"
    bin_dir.mkdir()
    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    (bin_dir / "claude").chmod(0o755)
    log = tmp_path / "claude.jsonl"
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
