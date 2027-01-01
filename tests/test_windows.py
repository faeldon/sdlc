"""The plugin's scripts run on Windows as they do elsewhere: no Unix-only import, a lock on a file
that every worktree shares and no `git status` shows, UTF-8 out and in, one shell for a host's
commands, and LF in every file written. The Windows CI job runs every test marked `portable`, these
among them; the AST checks keep a later edit from undoing any of it on a platform nobody runs."""

from __future__ import annotations

import ast
import errno
import functools
import importlib.util
import os
import shutil
import subprocess
import sys
import threading
from copy import deepcopy
from pathlib import Path

import pytest

pytestmark = pytest.mark.portable

REPO = Path(__file__).resolve().parents[1]
SDLC_PY = REPO / "scripts" / "sdlc.py"
SCRIPTS = [
    SDLC_PY,
    REPO / "scripts" / "retro.py",
    REPO / "scripts" / "closing.py",
    REPO / "scripts" / "land_change.py",
    REPO / "scripts" / "land_release.py",
    REPO / "scripts" / "land_record.py",
    REPO / "scripts" / "updates.py",
    REPO / "scripts" / "ci_reading.py",
    REPO / "scripts" / "pr_reading.py",
    REPO / "scripts" / "upstream.py",
    REPO / "scripts" / "pull_review.py",
    REPO / "scripts" / "register_file.py",
    REPO / "scripts" / "register_github.py",
    REPO / "scripts" / "metrics.py",
    REPO / "scripts" / "indicators.py",
    REPO / "scripts" / "board.py",
    REPO / "scripts" / "run_records.py",
    REPO / "scripts" / "change_records.py",
    *sorted((REPO / "scripts" / "trackers").glob("*.py")),
    REPO / "plugins" / "factory" / "scripts" / "factory.py",
    REPO / "plugins" / "factory" / "scripts" / "landing.py",
    REPO / "plugins" / "factory" / "scripts" / "evidence.py",
    REPO / "plugins" / "factory" / "scripts" / "parking.py",
    REPO / "plugins" / "factory" / "scripts" / "holding.py",
    REPO / "plugins" / "factory" / "scripts" / "machine_pool.py",
    REPO / "plugins" / "factory" / "scripts" / "run_state.py",
    REPO / "plugins" / "factory" / "scripts" / "autopilot.py",
    REPO / "plugins" / "factory" / "scripts" / "train.py",
    REPO / "plugins" / "factory" / "scripts" / "patch_round.py",
    REPO / "plugins" / "factory" / "scripts" / "round_edits.py",
    REPO / "plugins" / "factory" / "scripts" / "tuning.py",
    REPO / "plugins" / "factory" / "scripts" / "trial.py",
    # This repo's own retro indicators and evidence, which the retrospective runs on Windows as
    # anywhere.
    REPO / ".sdlc" / "function-heat.py",
    REPO / ".sdlc" / "comment-health.py",
    REPO / ".sdlc" / "evidence.py",
    REPO / ".sdlc" / "suite-cost.py",
    # This repo's remote round gate (565), which `./check.sh --round --remote` runs here and
    # `gate.yml` runs on a runner.
    REPO / "tests" / "remote_gate.py",
    # This repo's suite record (674), built by hand on any machine.
    REPO / "tests" / "suite_tally.py",
]
GIT_ID = {
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.com",
}


def _load(name: str = "sdlc_windows"):
    spec = importlib.util.spec_from_file_location(name, SDLC_PY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        check=True,
        env=os.environ | GIT_ID,
    ).stdout.strip()


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("# r\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


class _FakeMsvcrt:
    """`msvcrt.locking` as Windows does it, for a test on another platform: a byte held by one
    descriptor raises OSError for every other, until it is unlocked."""

    LK_NBLCK, LK_UNLCK = 2, 0

    def __init__(self) -> None:
        self.guard = threading.Lock()
        self.held: dict[tuple[int, int], int] = {}
        self.waited = 0
        # Set at the first try that found the byte held (670 R16).
        self.refused = threading.Event()

    def locking(self, fd: int, mode: int, nbytes: int) -> None:
        st = os.fstat(fd)
        key = (st.st_dev, st.st_ino)
        with self.guard:
            if mode == self.LK_UNLCK:
                self.held.pop(key, None)
            elif key in self.held:
                self.waited += 1
                self.refused.set()
                raise OSError(errno.EACCES, "locked")
            else:
                self.held[key] = fd


def test_the_script_loads_and_claims_without_fcntl(tmp_path: Path, monkeypatch) -> None:
    """R1, R2: with `fcntl` gone, the script still loads, and two claims at once through the
    Windows pair take turns by its retry and get distinct numbers. The pair is set by hand, since
    a module loaded with `os.name` faked can't build its `Path` constants here."""
    fake = _FakeMsvcrt()
    monkeypatch.setitem(sys.modules, "fcntl", None)
    monkeypatch.setitem(sys.modules, "msvcrt", fake)
    mod = _load("sdlc_without_fcntl")
    monkeypatch.setattr(mod.closing, "_lock", mod.closing._msvcrt_lock)
    monkeypatch.setattr(mod.closing, "_unlock", mod.closing._msvcrt_unlock)
    real = mod.next_id

    def slow(home: Path) -> str:
        nid = real(home)
        # Hold the lock until the other claim has found it held, never for a fixed while.
        assert fake.refused.wait(10), "the other claim never tried the lock"
        return nid

    monkeypatch.setattr(mod, "next_id", slow)
    start = threading.Barrier(2)
    made: list[Path | None] = []

    def one(slug: str) -> None:
        start.wait()
        made.append(mod.claim(tmp_path, slug)[0])

    threads = [threading.Thread(target=one, args=(s,)) for s in ("a", "b")]
    for t in threads:
        t.start()
    for t in threads:
        t.join(10)
    assert sorted(p.name[:3] for p in made if p) == ["001", "002"]
    assert fake.waited > 0 and not fake.held


def test_a_lock_that_fails_for_another_reason_raises_rather_than_waits(
    tmp_path: Path, monkeypatch
) -> None:
    """Only a held lock is waited for: any other failure raises, as `flock` would."""

    class Broken(_FakeMsvcrt):
        def locking(self, fd: int, mode: int, nbytes: int) -> None:
            raise OSError(errno.EBADF, "bad descriptor")

    monkeypatch.setitem(sys.modules, "msvcrt", Broken())
    fd = os.open(tmp_path / "lock", os.O_RDWR | os.O_CREAT)
    try:
        with pytest.raises(OSError, match="bad descriptor"):
            sdlc.closing._msvcrt_lock(fd)
    finally:
        os.close(fd)


def test_the_lock_is_a_file_in_the_git_dir_that_git_status_never_shows(tmp_path: Path) -> None:
    """R2, R4: inside git the lock is `sdlc.lock` beside the objects; outside, `.sdlc/lock`."""
    root = _repo(tmp_path)
    with sdlc.closing._main_lock(root):
        pass
    assert (root / ".git" / "sdlc.lock").is_file()
    assert _git(root, "status", "--porcelain") == ""
    bare = tmp_path / "bare"
    bare.mkdir()
    assert sdlc.closing._lock_path(bare) == bare / ".sdlc" / "lock"


@pytest.mark.skipif(os.name == "nt", reason="the flock pair; Windows has its own")
def test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open(tmp_path: Path) -> None:
    """317: `closing._unlock()` releases a flock itself, never leaving it to the descriptor's
    close: once it returns, another descriptor takes the lock without waiting."""
    path = tmp_path / "lock"
    held = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    other = os.open(path, os.O_RDWR)
    try:
        sdlc.closing._lock(held)
        assert not sdlc._try_lock(other), "the lock wasn't taken"
        sdlc.closing._unlock(held)
        assert sdlc._try_lock(other), "the lock was kept past `_unlock()`"
    finally:
        os.close(other)
        os.close(held)


@pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
def test_status_prints_utf8_under_a_code_page_without_its_marks(tmp_path: Path) -> None:
    """R5: a console in cp1252 has no `■`; the script writes UTF-8 anyway, and exits 0."""
    root = _repo(tmp_path)
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    ran = subprocess.run(
        ["uv", "run", "--quiet", "--script", str(SDLC_PY), "status"],
        cwd=root,
        capture_output=True,
        env=env | {"PYTHONIOENCODING": "cp1252"},
    )
    assert ran.returncode == 0, ran.stderr.decode("utf-8", "replace")
    assert "■" in ran.stdout.decode("utf-8")


# A stand-in for `gh`: it writes the bytes its stdin held as hex, then output holding a CRLF and a
# lone CR on each stream, and exits 3.
FAKE_GH = (
    "import sys\n"
    "sys.stdout.buffer.write(sys.stdin.buffer.read().hex().encode() + b'\\r\\nnext\\rlast')\n"
    "sys.stderr.buffer.write('é\\r\\n'.encode('utf-8'))\n"
    "sys.exit(3)\n"
)


def test_the_github_tracker_sends_a_body_byte_for_byte(tmp_path: Path, monkeypatch) -> None:
    """612: `_gh()` hands `gh` the body's exact UTF-8 bytes, so a filer's `\\r\\n` never becomes
    `\\r\\r\\n` on Windows, where a text-mode stdin writes each `\\n` as `\\r\\n`; what it returns
    is still `str`, newlines translated as text mode reads them."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_github_windows", REPO / "scripts" / "trackers" / "github.py"
    )
    github = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(github)
    fake = tmp_path / "fake_gh.py"
    fake.write_text(FAKE_GH, encoding="utf-8", newline="\n")
    real_run = subprocess.run

    def run(argv, *args, **kwargs):
        # Run the real `subprocess.run`, through a real pipe, with `gh` swapped for the stand-in:
        # no shebang, so it runs on Windows too.
        if argv[0] == "gh":
            argv = [sys.executable, str(fake), *argv[1:]]
        return real_run(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", run)
    body = "Filed on the web:\r\nline two\r\n\nOurs: ünïcode\n"
    out = github.Tracker(tmp_path, {})._gh("issue", "edit", "1", "--body-file", "-", stdin=body)
    sent, _, rest = out.stdout.partition("\n")
    assert bytes.fromhex(sent) == body.encode("utf-8")
    assert rest == "next\nlast"
    assert out.stderr == "é\n"
    assert out.returncode == 3
    assert out.args[2:] == ["issue", "edit", "1", "--body-file", "-"]


@functools.cache
def _parsed_file(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"))


@functools.cache
def _parsed_text(source: str) -> ast.Module:
    return ast.parse(source)


def _parsed(source: Path | str) -> ast.Module:
    """The tree of the file at `source`, by its resolved path, or of the source text: parsed once
    per process (670 R11), and read-only, so a test that edits a node edits a copy."""
    if isinstance(source, Path):
        return _parsed_file(source.resolve())
    return _parsed_text(source)


def _calls(path: Path | str | ast.AST, name: str) -> list[ast.Call]:
    """Every call in `path` (or in source text, or under a parsed node) to a function or method
    named `name`."""
    tree = path if isinstance(path, ast.AST) else _parsed(path)
    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and (
            (isinstance(node.func, ast.Attribute) and node.func.attr == name)
            or (isinstance(node.func, ast.Name) and node.func.id == name)
        )
    ]


def _keywords(call: ast.Call) -> set[str]:
    return {k.arg for k in call.keywords if k.arg}


def _subprocess_calls(source: Path | str) -> list[ast.Call]:
    """Every call that starts a process: `subprocess.run` and `subprocess.Popen`."""
    return [c for name in ("run", "Popen") for c in _calls(source, name)]


def _unencoded_text_calls(source: Path | str) -> list[int]:
    """The lines of each text-mode process call that names no `encoding=`."""
    return sorted(
        c.lineno
        for c in _subprocess_calls(source)
        if {"text", "universal_newlines"} & _keywords(c) and "encoding" not in _keywords(c)
    )


def _shell_calls(source: Path | str) -> list[int]:
    """The lines of each process call that names `shell=`."""
    return sorted(c.lineno for c in _subprocess_calls(source) if "shell" in _keywords(c))


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_every_text_subprocess_names_its_encoding(script: Path) -> None:
    """R6: text mode without `encoding=` decodes with the locale's code page, cp1252 on Windows."""
    bad = _unencoded_text_calls(script)
    assert bad == [], f"{script.name}: text-mode subprocess call without encoding at {bad}"


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_no_shell_true_anywhere(script: Path) -> None:
    """R7: a host's commands go through `_sh()`, never `shell=True`, which is `cmd.exe` there."""
    bad = _shell_calls(script)
    assert bad == [], f"{script.name}: shell= at {bad}"


def test_a_popen_breaking_a_rule_is_caught() -> None:
    """Seed 2026-12-08-21: the encoding and `shell=` scans read `subprocess.Popen` as they read
    `subprocess.run`, so a new `Popen` in text mode with no encoding, or with `shell=`, fails."""
    source = (
        "subprocess.Popen(argv, text=True)\n"
        'subprocess.Popen(argv, text=True, encoding="utf-8")\n'
        "subprocess.Popen(argv, stdout=out_f)\n"
        'subprocess.Popen("echo hi", shell=True)\n'
        "Popen(argv, universal_newlines=True)\n"
    )
    assert _unencoded_text_calls(source) == [1, 5]
    assert _shell_calls(source) == [4]


def _unlf_writes(source: Path | str | ast.AST) -> list[int]:
    """The lines of each text write that names no `newline=`: a `write_text`, or an `open` in a
    text mode that writes (`w`, `a`, `x` or `+`, no `b`), builtin or `Path.open`. `os.open` takes
    flags, never a mode string, so it is passed over."""
    bad = [c.lineno for c in _calls(source, "write_text") if "newline" not in _keywords(c)]
    for c in _calls(source, "open"):
        # The mode is `open(p, mode)`'s second argument, and `p.open(mode)`'s first.
        positional = c.args[1:2] if isinstance(c.func, ast.Name) else c.args[:1]
        given = [k.value for k in c.keywords if k.arg == "mode"] or positional
        mode = given[0].value if given and isinstance(given[0], ast.Constant) else ""
        writes = isinstance(mode, str) and set(mode) & set("wax+") and "b" not in mode
        if writes and "newline" not in _keywords(c):
            bad.append(c.lineno)
    return sorted(bad)


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_every_file_written_is_lf(script: Path) -> None:
    """R8: without `newline=`, a write on Windows turns every `\\n` into `\\r\\n`."""
    bad = _unlf_writes(script)
    assert bad == [], f"{script.name}: a text write without newline= at {bad}"


def test_a_write_mode_open_without_newline_is_caught() -> None:
    """Nit 2026-11-04-12: `open(p, "w")` writes CRLF on Windows as `write_text` does."""
    source = (
        'open(p, "w")\n'
        'p.open("a", encoding="utf-8")\n'
        'open(p, mode="x")\n'
        'open(p, "w", newline="\\n")\n'
        'open(p, "rb")\n'
        "open(p)\n"
        "os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)\n"
        'p.write_text("x")\n'
    )
    assert _unlf_writes(source) == [1, 2, 3, 8]


def _portable_tests(tree: ast.Module) -> list[ast.FunctionDef]:
    """The test functions in `tree` that CI's Windows job runs: each marked `portable` itself, or
    every one when the module's `pytestmark` names it."""
    marked = any(
        isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets)
        and "portable" in ast.unparse(node.value)
        for node in tree.body
    )
    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
        and node.name.startswith("test_")
        and (marked or any("portable" in ast.unparse(d) for d in node.decorator_list))
    ]


def _is_os_open(call: ast.Call) -> bool:
    """`os.open`, which takes flags and opens no text."""
    func = call.func
    return (
        isinstance(func, ast.Attribute)
        and isinstance(func.value, ast.Name)
        and func.value.id == "os"
    )


def _unencoded(source: Path | str) -> list[int]:
    """The lines where a portable test reads or writes text with no encoding named: a `read_text`
    (its encoding the first argument), a `write_text` (its second) or an `open` in a text mode,
    never `os.open`. Only a test's own body: the helpers it calls are `_helper_findings()`'s."""
    return sorted(line for fn in _portable_tests(_parsed(source)) for line in _unencoded_in(fn))


def _unencoded_in(node: ast.AST) -> list[int]:
    """`_unencoded()`'s rule, under one parsed function."""
    bad = []
    for c in (n for n in ast.walk(node) if isinstance(n, ast.Call)):
        name = c.func.attr if isinstance(c.func, ast.Attribute) else getattr(c.func, "id", "")
        if "encoding" in _keywords(c):
            continue
        if name == "read_text" and not c.args or name == "write_text" and len(c.args) < 2:
            bad.append(c.lineno)
        elif name == "open" and not _is_os_open(c):
            positional = c.args[1:2] if isinstance(c.func, ast.Name) else c.args[:1]
            given = [k.value for k in c.keywords if k.arg == "mode"] or positional
            mode = given[0].value if given and isinstance(given[0], ast.Constant) else "r"
            if isinstance(mode, str) and "b" not in mode:
                bad.append(c.lineno)
    return bad


def _module_functions(tree: ast.Module) -> dict[str, ast.FunctionDef]:
    """The functions defined at the top of a module, by name."""
    return {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}


def _names_used(node: ast.AST) -> set[str]:
    """Every bare name `node` reads: the functions it calls, or hands on to a call (`map(f, …)`)."""
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}


def _params(fn: ast.FunctionDef) -> set[str]:
    """The names `fn` takes, which pytest fills with the fixtures of those names."""
    a = fn.args
    return {arg.arg for arg in (*a.posonlyargs, *a.args, *a.kwonlyargs)}


def _fixture_of(fn: ast.FunctionDef) -> str:
    """`fn`'s `@pytest.fixture` decorator as source (`autouse=True` shows in it), or "" when `fn`
    is no fixture."""
    found = [ast.unparse(d) for d in fn.decorator_list if "fixture" in ast.unparse(d)]
    return found[0] if found else ""


def _helper_findings(source: Path | str, shared: Path | str = "") -> list[str]:
    """Each place, as `<helper>:<line>` (`conftest.py:<helper>:<line>` for one in `shared`, the
    tests' `conftest.py`), where a module-level helper a portable test in `source` reaches, by
    name and through the helpers it calls in turn, reads or writes text with no encoding
    (`_unencoded()`'s rule), runs a text-mode subprocess with no `encoding=`, or writes text with
    no `newline=` (`_unlf_writes()`'s rule). A fixture is reached as pytest reaches it: by a
    parameter of a portable test or of a fixture reached, or by `autouse=True` once the file has a
    portable test. A helper in `source` shadows one of the same name in `shared`, as Python's
    lookup does."""
    tree = _parsed(source)
    shared_fns = _module_functions(_parsed(shared)) if shared else {}
    helpers = {
        **{name: ("conftest.py:", fn) for name, fn in shared_fns.items()},
        **{name: ("", fn) for name, fn in _module_functions(tree).items()},
    }
    portable = _portable_tests(tree)
    todo = [name for test in portable for name in _names_used(test) | _params(test)]
    if portable:
        todo += [name for name, (_, fn) in helpers.items() if "autouse=True" in _fixture_of(fn)]
    reached: set[str] = set()
    while todo:
        name = todo.pop()
        if name in helpers and name not in reached and not name.startswith("test_"):
            reached.add(name)
            fn = helpers[name][1]
            todo.extend(_names_used(fn) | (_params(fn) if _fixture_of(fn) else set()))
    bad = []
    for name in reached:
        where, fn = helpers[name]
        lines = set(_unencoded_in(fn)) | set(_unlf_writes(fn))
        lines |= {
            c.lineno
            for call in ("run", "check_output", "Popen")
            for c in _calls(fn, call)
            if {"text", "universal_newlines"} & _keywords(c) and "encoding" not in _keywords(c)
        }
        bad += [f"{where}{name}:{line}" for line in lines]
    return sorted(bad)


TESTS = sorted((REPO / "tests").glob("*.py"))


@pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
def test_every_portable_test_names_its_encoding(test_file: Path) -> None:
    """214: a portable test runs on Windows, where text with no `encoding=` is cp1252: a template's
    `—` copied that way is the byte 0x97, which the script's UTF-8 read then refuses."""
    bad = _unencoded(test_file)
    assert bad == [], f"{test_file.name}: text read or written with no encoding at {bad}"


def test_an_unencoded_read_in_a_portable_test_is_caught() -> None:
    """214: the check sees each shape, in a test marked portable alone."""
    source = (
        "@pytest.mark.portable\n"
        "def test_a(p):\n"
        "    p.write_text(q.read_text())\n"
        '    p.write_text("x", encoding="utf-8")\n'
        '    p.write_text("x", "utf-8")\n'
        '    q.read_text("utf-8")\n'
        "    open(p)\n"
        '    p.open("w")\n'
        '    open(p, "rb")\n'
        "    os.open(p, os.O_RDWR)\n"
        "def test_b(p):\n"
        "    p.read_text()\n"
    )
    assert _unencoded(source) == [3, 3, 7, 8]
    assert _unencoded("pytestmark = pytest.mark.portable\ndef test_c(p):\n    p.read_text()\n") == [
        3
    ]


CONFTEST = REPO / "tests" / "conftest.py"


@pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
    """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
    text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
    unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
    bad = _helper_findings(test_file, CONFTEST)
    assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"


def test_an_unencoded_helper_of_a_portable_test_is_caught() -> None:
    """315: the check follows a portable test into the helpers it calls and the fixtures it
    requests, named in its body or not, in its own file and in `conftest.py`, and through them into
    theirs, autouse fixtures included; a helper or fixture no portable test reaches is left
    alone."""
    source = (
        "def _git(root):\n"
        '    return subprocess.run(["git"], capture_output=True, text=True).stdout\n'
        "def _write(p):\n"
        '    p.write_text("x", encoding="utf-8")\n'
        "    _read(p)\n"
        "def _read(p):\n"
        "    return p.read_text()\n"
        "def _fine(p):\n"
        '    subprocess.run(["git"], text=True, encoding="utf-8")\n'
        '    p.write_text("x", encoding="utf-8", newline="\\n")\n'
        "    subprocess.run(['git'], capture_output=True)\n"
        "def _unreached(p):\n"
        "    p.read_text()\n"
        "@pytest.fixture\n"
        "def plugin(base):\n"
        '    base.write_text("x", encoding="utf-8")\n'
        "@pytest.fixture\n"
        "def base(tmp_path):\n"
        "    return tmp_path.read_text()\n"
        "@pytest.fixture\n"
        "def unrequested(p):\n"
        "    p.read_text()\n"
        "@pytest.mark.portable\n"
        "def test_a(p, plugin):\n"
        "    _git(p)\n"
        "    _write(p)\n"
        "    _fine(p)\n"
        "    _shared(p)\n"
        "def test_b(p):\n"
        "    _unreached(p)\n"
    )
    shared = (
        "def _shared(p):\n"
        '    open(p, "w", encoding="utf-8")\n'
        "@pytest.fixture(autouse=True)\n"
        "def env(p):\n"
        "    p.read_text()\n"
    )
    assert _helper_findings(source, shared) == [
        "_git:2",
        "_read:7",
        "_write:4",
        "base:19",
        "conftest.py:_shared:2",
        "conftest.py:env:5",
        "plugin:16",
    ]
    assert _helper_findings(source.replace("@pytest.mark.portable\n", ""), shared) == []


def test_every_script_is_a_windows_script() -> None:
    """299: every Python script the plugin runs, core's and the factory's, and this repo's own
    the retrospective runs (`.sdlc/*.py`, 310), is held to the Windows rules, so a module split
    out later fails here until it is listed."""
    found = {
        *(REPO / "scripts").rglob("*.py"),
        *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
        *(REPO / ".sdlc").glob("*.py"),
    }
    assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))


def test_every_core_module_is_a_windows_script() -> None:
    """312 R9: the modules split out of `sdlc.py` are held to the Windows rules by name, so one
    dropped from `SCRIPTS` fails here even while the glob above would miss its absence."""
    modules = ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py",
               "register_file.py", "register_github.py", "land_change.py",
               "land_release.py", "land_record.py")  # fmt: skip
    missing = [name for name in modules if REPO / "scripts" / name not in SCRIPTS]
    assert not missing, f"SCRIPTS lacks {missing}"


def test_every_factory_script_is_checked_for_windows() -> None:
    """491 R7: every script in `plugins/factory/scripts/`, each module split out of `factory.py`
    included, is in `SCRIPTS`, so the encoding and top-level-import checks never skip one."""
    found = sorted((REPO / "plugins" / "factory" / "scripts").glob("*.py"))
    missing = [path.name for path in found if path not in SCRIPTS]
    assert not missing, f"SCRIPTS lacks {missing}"


def test_no_script_imports_a_one_platform_module_at_the_top() -> None:
    """R1: `fcntl` and `msvcrt` exist on one platform each, so only a branch may import them."""
    for script in SCRIPTS:
        tree = _parsed(script)
        top = [
            alias.name
            for node in tree.body
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        ] + [node.module for node in tree.body if isinstance(node, ast.ImportFrom) and node.module]
        assert not {"fcntl", "msvcrt", "termios", "pwd", "grp", "resource"} & set(top), script.name


def test_the_shell_is_bin_sh_here_and_git_s_sh_on_windows(monkeypatch) -> None:
    """R7: `/bin/sh -c` as `shell=True` used; on Windows the `sh` on PATH, or a refusal."""
    if os.name != "nt":
        assert sdlc._sh("echo hi") == ["/bin/sh", "-c", "echo hi"]
    monkeypatch.setattr(os, "name", "nt")
    monkeypatch.setattr(shutil, "which", lambda name: r"C:\Git\usr\bin\sh.exe")
    assert sdlc._sh("echo hi") == [r"C:\Git\usr\bin\sh.exe", "-c", "echo hi"]
    monkeypatch.setattr(shutil, "which", lambda name: None)
    with pytest.raises(OSError, match="Git for Windows"):
        sdlc._sh("echo hi")


def test_evidence_with_no_sh_is_a_row_saying_so(tmp_path: Path, monkeypatch) -> None:
    """R7: the refusal goes out through the call site's own error path, never a traceback."""
    monkeypatch.setattr(os, "name", "nt")
    monkeypatch.setattr(shutil, "which", lambda name: None)
    rows = sdlc.retro._evidence(tmp_path, ["echo hi"])
    assert rows[0]["exit"] is None and "Git for Windows" in rows[0]["error"]


def _function(path: Path, name: str) -> str:
    """Top-level function `name` in `path`, without its docstring, so each copy of a function can
    say which one it is."""
    tree = _parsed(path)
    (fn,) = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name]
    fn = deepcopy(fn)
    if ast.get_docstring(fn) is not None:
        fn.body = fn.body[1:]
    return ast.unparse(fn)


def test_the_command_tracker_s_shell_is_sdlc_s() -> None:
    """R7: `trackers/command.py` can't import `sdlc.py`, so it keeps a copy, pinned here."""
    tracker = REPO / "scripts" / "trackers" / "command.py"
    assert _function(tracker, "_sh") == _function(SDLC_PY, "_sh")


def test_the_factory_s_shell_is_sdlc_s() -> None:
    """The factory runs the host's gate and `[ui]`'s commands, and its cached copy has no
    `sdlc.py`, so it keeps a copy of `_sh`, pinned here."""
    factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
    assert _function(factory, "_sh") == _function(SDLC_PY, "_sh")
    (sh,) = [n for n in _parsed(SDLC_PY).body if isinstance(n, ast.FunctionDef) and n.name == "_sh"]
    assert ast.get_docstring(sh), "670 R11: _function() cuts a copy's docstring, never the memo's"


def test_the_factory_s_streams_are_sdlc_s() -> None:
    """Nit 2026-11-04-14: the factory's cached copy has no `sdlc.py` to import, so it keeps a copy
    of `_utf8_streams`, pinned here as the other copies are."""
    factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
    assert _function(factory, "_utf8_streams") == _function(SDLC_PY, "_utf8_streams")


def test_the_landing_probe_s_copies_are_sdlc_s() -> None:
    """365 R12: the landing's probe runs from a fresh base tree as `sdlc.py`'s `[cases] scope`
    does, and the factory can't import `sdlc.py`, so landing.py keeps copies, pinned here: each
    the same but for its `factory.` qualifier, `CASE_KILL_GRACE` the same value, and `signal`
    imported only inside `_kill_group()`, since `os.killpg` and `SIGKILL` are POSIX's."""
    landing = REPO / "plugins" / "factory" / "scripts" / "landing.py"
    for name in ("_base_tree", "_git_env", "_remove_workspace", "_kill_group", "_their_words",
                 "_fill"):  # fmt: skip
        assert _function(landing, name).replace("factory.", "") == _function(SDLC_PY, name), name
    values = {}
    for path in (landing, SDLC_PY):
        tree = _parsed(path)
        (node,) = [
            n
            for n in tree.body
            if isinstance(n, ast.Assign)
            and any(getattr(t, "id", None) == "CASE_KILL_GRACE" for t in n.targets)
        ]
        values[path.name] = ast.literal_eval(node.value)
        top = {a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names}
        assert "signal" not in top, path.name
    assert values["landing.py"] == values["sdlc.py"], values


def test_the_factory_s_group_kill_is_sdlc_s() -> None:
    """458: the factory's gate, `check` and worktree setup end a timed-out command's whole tree as
    `sdlc.py`'s accept and hand gate do, and the factory can't import `sdlc.py`, so it keeps copies,
    pinned here: `CASE_KILL_GRACE` the same value, and `signal` imported only inside
    `_kill_group()`."""
    factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
    for name in ("_kill_group", "_own_group", "_communicate_whole"):
        assert _function(factory, name) == _function(SDLC_PY, name), name
    values = {}
    for path in (factory, SDLC_PY):
        tree = _parsed(path)
        (node,) = [
            n
            for n in tree.body
            if isinstance(n, ast.Assign)
            and any(getattr(t, "id", None) == "CASE_KILL_GRACE" for t in n.targets)
        ]
        values[path.name] = ast.literal_eval(node.value)
        top = {a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names}
        assert "signal" not in top, path.name
    assert values["factory.py"] == values["sdlc.py"], values


def test_paths_shown_are_posix(tmp_path: Path) -> None:
    """R9: a repo path is what git prints, forward slashes, whatever the platform's separator."""
    root = tmp_path / "r"
    assert sdlc._shown(root / "scripts" / "ci.sh", root) == "scripts/ci.sh"


# 332: a host's commands run without the plugin's own environment.
ENV = "/x/env"
ENV_BIN = "/x/env/bin"


def _host_env(env: dict, prefix: str = ENV, base: str = "/usr", platform: str = "posix") -> dict:
    return sdlc.host_env(env, prefix=prefix, base_prefix=base, platform=platform)


def test_host_env_takes_the_plugin_s_environment_off_path() -> None:
    """332 R1: the running environment's `bin`, first on `PATH` and again deeper, and the
    `VIRTUAL_ENV` naming it, are left out; every other entry stays, in its order, empty ones
    included, and so does every other variable."""
    given = {
        "PATH": f"{ENV_BIN}:/opt/p/bin::/usr/bin:{ENV}/bin/../bin:/x/env-other/bin:{ENV}",
        "VIRTUAL_ENV": ENV,
        "UV_CACHE_DIR": "/c",
        "PYTHONPATH": "/p",
        "SDLC_CPUS": "3",
    }
    out = _host_env(given)
    assert out["PATH"] == "/opt/p/bin::/usr/bin:/x/env-other/bin"
    assert "VIRTUAL_ENV" not in out
    assert {k: out[k] for k in ("UV_CACHE_DIR", "PYTHONPATH", "SDLC_CPUS")} == {
        "UV_CACHE_DIR": "/c", "PYTHONPATH": "/p", "SDLC_CPUS": "3"}  # fmt: skip
    assert given["VIRTUAL_ENV"] == ENV, "it never edits what it was given"


def test_host_env_keeps_a_person_s_own_venv() -> None:
    """332 R1: a person's own venv, its `bin` on `PATH` and a `VIRTUAL_ENV` naming it, is kept."""
    given = {"PATH": f"{ENV_BIN}:/opt/p/venv/bin:/usr/bin", "VIRTUAL_ENV": "/opt/p/venv"}
    out = _host_env(given)
    assert out == {"PATH": "/opt/p/venv/bin:/usr/bin", "VIRTUAL_ENV": "/opt/p/venv"}


def test_host_env_outside_a_venv_changes_nothing() -> None:
    """332 R1: with `sys.prefix` equal to `sys.base_prefix`, the copy is what it was given, and a
    `PATH` that is absent stays absent."""
    given = {"PATH": f"{ENV_BIN}:/usr/bin", "VIRTUAL_ENV": ENV}
    assert _host_env(given, prefix="/usr", base="/usr") == given
    assert _host_env({"HOME": "/h"}) == {"HOME": "/h"}


def test_host_env_reads_this_process_by_default(monkeypatch) -> None:
    """332 R1: with nothing given, it reads `os.environ`, `sys.prefix` and `sys.base_prefix`."""
    monkeypatch.setattr(sdlc.sys, "prefix", ENV)
    monkeypatch.setattr(sdlc.sys, "base_prefix", "/usr")
    monkeypatch.setenv("PATH", os.pathsep.join([str(Path(ENV) / "bin"), str(Path("/usr/bin"))]))
    monkeypatch.setenv("VIRTUAL_ENV", ENV)
    out = sdlc.host_env()
    assert out["PATH"] == str(Path("/usr/bin")) and "VIRTUAL_ENV" not in out


def test_host_env_on_windows_shapes() -> None:
    """332 R2: on Windows, `PATH` splits on `;`, the env's `Scripts` goes in any case or slash
    direction, and the variable is found however its name is cased, and kept under that name."""
    env = r"D:\Cache\uv\cache\environments-v2\sdlc-abc"
    scripts = env + r"\Scripts"
    given = {
        "Path": ";".join(
            [
                scripts,
                r"D:\Tools",
                scripts.upper().replace("\\", "/"),
                r"D:\Cache\uv\cache\environments-v2\sdlc-abcd\Scripts",
                r"C:\Windows",
            ]
        ),
        "virtual_env": env.lower().replace("\\", "/"),
    }
    out = _host_env(given, prefix=env, base=r"C:\Python313", platform="nt")
    assert out == {"Path": ";".join([
        r"D:\Tools",
        r"D:\Cache\uv\cache\environments-v2\sdlc-abcd\Scripts",
        r"C:\Windows",
    ])}  # fmt: skip


def test_the_copies_of_host_env_are_sdlc_s() -> None:
    """332 R3: `factory.py` and `trackers/command.py` can't import `sdlc.py`, so each keeps a copy
    of `host_env`, pinned here; the factory's `python_found` too, for the gate's record."""
    factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
    tracker = REPO / "scripts" / "trackers" / "command.py"
    for copy in (factory, tracker):
        assert _function(copy, "host_env") == _function(SDLC_PY, "host_env"), copy.name
    assert _function(factory, "python_found") == _function(SDLC_PY, "python_found")
    assert _function(factory, "git_env") == _function(SDLC_PY, "git_env"), "333 R2"


def test_git_env_is_host_env_with_its_overrides(monkeypatch) -> None:
    """333 R1: `git_env()` is `host_env()` with its caller's values over it, a new dict each call,
    never `os.environ` itself: the plugin's own `bin` and `VIRTUAL_ENV` are gone, and `GIT_DIR`,
    `HOME`, a person's own venv and the order of the other `PATH` entries are as given."""
    own = str(Path(ENV) / "bin")
    person = [str(Path("/opt/p/venv/bin")), str(Path("/usr/bin")), str(Path("/bin"))]
    monkeypatch.setattr(sdlc.sys, "prefix", ENV)
    monkeypatch.setattr(sdlc.sys, "base_prefix", "/usr")
    monkeypatch.setenv("PATH", os.pathsep.join([own, *person]))
    monkeypatch.setenv("VIRTUAL_ENV", ENV)
    monkeypatch.setenv("GIT_DIR", "/r/.git")
    monkeypatch.setenv("HOME", "/h")
    monkeypatch.setenv("GIT_EDITOR", "vi")
    before = dict(os.environ)
    plain = sdlc.git_env()
    assert plain == sdlc.host_env()
    assert plain["PATH"] == os.pathsep.join(person) and "VIRTUAL_ENV" not in plain
    assert (plain["GIT_DIR"], plain["HOME"], plain["GIT_EDITOR"]) == ("/r/.git", "/h", "vi")
    assert sdlc.git_env() is not plain
    over = sdlc.git_env({"GIT_EDITOR": "true"})
    assert over["GIT_EDITOR"] == "true" and over["PATH"] == plain["PATH"]
    assert dict(os.environ) == before, "it never edits os.environ"
    monkeypatch.setenv("VIRTUAL_ENV", "/opt/p/venv")
    assert sdlc.git_env()["VIRTUAL_ENV"] == "/opt/p/venv", "a person's own venv is kept"
