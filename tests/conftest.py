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
    reads `HEAD`. Nor does git reach the network (681 R18): every network transport is refused,
    so `new` and `base` pulling from a remote a test named by URL fail at once, never wait."""
    folder = tmp_path_factory.mktemp("git")
    for name in ("ignore", "attributes"):
        (folder / name).write_text("", encoding="utf-8", newline="\n")
    path = folder / "gitconfig"
    path.write_text(
        f"[core]\n\texcludesFile = {(folder / 'ignore').as_posix()}\n"
        f"\tattributesFile = {(folder / 'attributes').as_posix()}\n"
        "[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n"
        + "".join(f'[protocol "{p}"]\n\tallow = never\n' for p in ("http", "https", "ssh", "git")),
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


def _scripts_with(name: str) -> list[ModuleType]:
    """Every copy of a script the test modules loaded by path (each a global of some module in
    `sys.modules`, never one itself) that holds `name`."""
    found: dict[int, ModuleType] = {}
    for module in list(sys.modules.values()):
        for value in list(getattr(module, "__dict__", {}).values()):
            if isinstance(value, ModuleType) and hasattr(value, name):
                found[id(value)] = value
    return list(found.values())


def _scripts_that_read_memory() -> list[ModuleType]:
    """Every copy of `factory.py` and `sdlc.py` the test modules loaded by path: those with a
    `memory_pressure()`."""
    return _scripts_with("MEMORY_POLL")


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


# GitHub, as a fake `gh` that keeps its issues in a JSON file, so the tests that reach the tracker
# run offline (669): `tests/fake_gh.py`'s `answer()`, called by this script on PATH as a process,
# and in the test's own process behind `Tracker._gh` (`fake_gh.stand_in()`).
FAKE_GH_PY = Path(__file__).resolve().with_name("fake_gh.py")
FAKE_GH = f"""#!/usr/bin/env python3
import importlib.util, os, sys

spec = importlib.util.spec_from_file_location("fake_gh", {str(FAKE_GH_PY)!r})
fake = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fake)
code, out, err = fake.answer(sys.argv[1:], sys.stdin.read, dict(os.environ), fake.wait)
sys.stdout.write(out)
sys.stderr.write(err)
sys.exit(code)
"""


@pytest.fixture
def gh(tmp_path: Path, monkeypatch, request):
    """The fake gh on PATH, answered in this process behind `Tracker._gh` on every loaded copy of
    `sdlc.py` unless the test is marked `real_gh` (669); returns a reader for its state. Its
    teardown fails a test whose in-process call refused to wait (`fake_gh.check_refusals()`)."""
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
    if not request.node.get_closest_marker("real_gh"):
        # Imported here, not at the top: a child process loads this file by path
        # (`test_spawn_git.py`), where `tests/` isn't on `sys.path`.
        import fake_gh

        fake_gh.stand_in(monkeypatch, bin_dir / "gh", _scripts_with("_tracker_module"))
        request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
    return lambda: (
        json.loads(state.read_text(encoding="utf-8"))
        if state.exists()
        else {"issues": [], "calls": []}
    )


@pytest.fixture
def no_gh_process(monkeypatch) -> list[list]:
    """`subprocess.Popen` refusing any argv whose first element is `gh`, so a test proves its
    `gh` calls were answered in-process (669); gives each argv refused."""
    refused: list[list] = []

    class NoGh(subprocess.Popen):
        def __init__(self, args, *rest, **kwargs) -> None:
            if isinstance(args, (list, tuple)) and args and args[0] == "gh":
                refused.append(list(args))
                raise AssertionError(f"a gh process was started: {args}")
            super().__init__(args, *rest, **kwargs)

    monkeypatch.setattr(subprocess, "Popen", NoGh)
    return refused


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
