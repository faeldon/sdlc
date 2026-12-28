"""657: builds the impact map `impact_gate.py` narrows a round by. Run by hand alone, never by a
gate, a runner or a landing:

    uv run --group dev --with coverage python tests/impact_map.py build

It clones the main checkout into a temp folder, checks out the tip of the base branch `sdlc.py
config` resolves (`git.base`), and runs the whole suite there once, recording what each test
reads, then writes `impact_gate.MAP_FILE` into the git common dir through a temp file. A red suite,
or any failure before the write, writes nothing and leaves the map that was there. The temp folder
is removed on every way out. Rebuild it within `impact_gate.MAX_AGE`, from a checkout whose base
branch is current, while no gate runs: a map replaced in the middle of a gate's collection can make
its xdist workers collect differently, which fails that gate loudly.

A test's reads are the union of:

- its own file;
- the repo files its own code ran, by coverage's per-test contexts (`Coverage.switch_context`,
  set by this module's pytest plugin, no pytest-cov), in its own process;
- the repo files it opened or listed, by an audit hook in its process and in every Python child
  it starts: this file, copied into a temp folder on `PYTHONPATH` as `sitecustomize.py`, installs
  the hook wherever `LOG_ENV` is set, and the suite runs with `-p sitecustomize`, so the same file
  is the plugin. A read under `__pycache__` is credited to the `.py` file it caches; a listing
  credits the files directly in the directory listed, and the import system's own listings count
  for nothing;
- what its module read as it was collected (R8), and, since a helper module is imported once per
  process, its file's static import closure over `tests/` (`loads()`, which `test_round_gate.py`
  also runs for `round_gate.TRIGGERS`).

A test that listed the repo's root, or `impact_gate.WHOLE_DIRS` of its directories, is flagged
`whole` (R9). The map holds `version`, the base commit, the build's UTC time, every tracked path
at that commit (`files`), and each test id's reads (indices into `files`), seconds and `whole`.
Only `build()` imports coverage; the hook and plugin import nothing outside the standard library
until pytest is running.
"""

from __future__ import annotations

import json
import os
import sys

LOG_ENV = "SDLC_IMPACT_LOG"
ROOT_ENV = "SDLC_IMPACT_ROOT"
OWNER_ENV = "SDLC_IMPACT_OWNER"
COVERAGE_ENV = "SDLC_IMPACT_COVERAGE"
# The owner of the reads a test module makes as it is collected.
COLLECT = "collect:"
EVENTS = frozenset({"open", "os.listdir", "os.scandir"})
HERE = os.path.dirname(os.path.abspath(__file__))

_seen: dict[str, tuple[set[str], set[str]]] = {}
_state = {"busy": False, "child": True, "logs": "", "prefixes": ()}


def _rel(path: object, prefixes: tuple[str, ...]) -> str | None:
    """`path` relative to the repo root, as POSIX, the root itself as `.`; None for a path
    outside it, or a descriptor."""
    if isinstance(path, bytes):
        path = os.fsdecode(path)
    if not isinstance(path, str):
        return None
    full = os.path.abspath(path)
    for prefix in prefixes:
        if full == prefix:
            return "."
        if full.startswith(prefix + os.sep):
            return full[len(prefix) + 1 :].replace(os.sep, "/")
    return None


def _prefixes(root: str) -> tuple[str, ...]:
    """The root as given and as its real path: macOS's temp folders sit behind `/private`."""
    return tuple(dict.fromkeys((os.path.abspath(root), os.path.realpath(root))))


def _hook(event: str, args: tuple) -> None:
    """The audit hook: each repo file the owner `OWNER_ENV` names opens or lists, kept in
    `_seen`; never an error, which would fail the call it audits."""
    if event not in EVENTS or _state["busy"]:
        return
    try:
        owner = os.environ.get(OWNER_ENV)
        if not owner:
            return
        if event == "open":
            path, kind = args[0], 0
        else:
            if sys._getframe(1).f_code.co_filename.startswith("<frozen importlib"):
                return
            path, kind = (args[0] if args[0] is not None else "."), 1
        rel = _rel(path, _state["prefixes"])
        if rel is not None:
            _seen.setdefault(owner, (set(), set()))[kind].add(rel)
    except Exception:  # noqa: BLE001 - recording never changes what a test does
        pass


def flush() -> None:
    """Write what this process's hook kept to a file of its own in the log folder, and forget
    it."""
    if not _seen or not _state["logs"]:
        return
    _state["busy"] = True
    try:
        name = f"hook-{os.getpid()}-{os.urandom(4).hex()}.json"
        body = {
            "child": _state["child"],
            "reads": {owner: sorted(seen[0]) for owner, seen in _seen.items() if seen[0]},
            "lists": {owner: sorted(seen[1]) for owner, seen in _seen.items() if seen[1]},
        }
        with open(os.path.join(_state["logs"], name), "x", encoding="utf-8", newline="\n") as f:
            json.dump(body, f)
        _seen.clear()
    except Exception:  # noqa: BLE001 - recording never changes what a test does
        pass
    finally:
        _state["busy"] = False


def install() -> bool:
    """The hook, in this process, when `LOG_ENV` and `ROOT_ENV` are set; whether it was."""
    logs, root = os.environ.get(LOG_ENV), os.environ.get(ROOT_ENV)
    if not logs or not root:
        return False
    import atexit

    _state["logs"], _state["prefixes"] = logs, _prefixes(root)
    sys.addaudithook(_hook)
    atexit.register(flush)
    return True


def record_env(hooks: str, logs: str, root: str, coverage: bool = False) -> dict[str, str]:
    """The environment a recorded suite runs under: this file in `hooks` as `sitecustomize.py`,
    first on `PYTHONPATH`, logging to `logs` the reads under `root`; coverage's contexts too when
    `coverage`. No map, and no `SDLC_CHANGED`: the build runs every test."""
    import shutil

    shutil.copyfile(os.path.abspath(__file__), os.path.join(hooks, "sitecustomize.py"))
    env = {k: v for k, v in os.environ.items() if k not in (OWNER_ENV, "SDLC_CHANGED")}
    env["PYTHONPATH"] = os.pathsep.join(p for p in (hooks, env.get("PYTHONPATH", "")) if p)
    env |= {LOG_ENV: logs, ROOT_ENV: root, "SDLC_IMPACT_MAP": ""}
    if coverage:
        env[COVERAGE_ENV] = "1"
    return env


class _Owner:
    """`OWNER_ENV` set to `owner` for a span, then as it was."""

    def __init__(self, owner: str) -> None:
        self.owner, self.before = owner, None

    def __enter__(self) -> None:
        self.before = os.environ.get(OWNER_ENV)
        os.environ[OWNER_ENV] = self.owner

    def __exit__(self, *exc: object) -> None:
        if self.before is None:
            os.environ.pop(OWNER_ENV, None)
        else:
            os.environ[OWNER_ENV] = self.before


def pytest_configure(config) -> None:
    """The plugin, when the suite runs recorded (`-p sitecustomize` under `record_env()`)."""
    if not os.environ.get(LOG_ENV):
        return
    _state["child"] = False
    config.pluginmanager.register(_recorder(config), "sdlc-impact-recorder")


def _recorder(config):
    """The plugin's hooks, built once pytest runs, so a child imports no pytest."""
    import pytest

    prefixes = _prefixes(os.environ[ROOT_ENV])

    class Recorder:
        def __init__(self) -> None:
            self.seconds: dict[str, float] = {}
            self.cov = None
            if os.environ.get(COVERAGE_ENV) == "1":
                import coverage

                self.cov = coverage.Coverage(
                    data_file=None, config_file=False,
                    include=[os.path.join(p, "*") for p in prefixes],
                )  # fmt: skip
                self.cov.start()

        @pytest.hookimpl(wrapper=True)
        def pytest_make_collect_report(self, collector):
            path = getattr(collector, "path", None)
            rel = _rel(str(path), prefixes) if path is not None and path.is_file() else None
            if rel is None:
                return (yield)
            with _Owner(COLLECT + rel):
                return (yield)

        @pytest.hookimpl(wrapper=True)
        def pytest_runtest_protocol(self, item, nextitem):
            with _Owner(item.nodeid):
                if self.cov:
                    self.cov.switch_context(item.nodeid)
                try:
                    return (yield)
                finally:
                    if self.cov:
                        self.cov.switch_context("")

        def pytest_runtest_logreport(self, report) -> None:
            self.seconds[report.nodeid] = self.seconds.get(report.nodeid, 0.0) + report.duration

        @pytest.hookimpl(trylast=True)
        def pytest_sessionfinish(self, session) -> None:
            name = f"{os.getpid()}-{os.urandom(4).hex()}.json"
            logs = _state["logs"]
            if self.cov:
                self.cov.stop()
                data = self.cov.get_data()
                cover: dict[str, set[str]] = {}
                for measured in data.measured_files():
                    rel = _rel(measured, prefixes)
                    if rel is None:
                        continue
                    for contexts in data.contexts_by_lineno(measured).values():
                        for context in contexts:
                            if context:
                                cover.setdefault(context, set()).add(rel)
                _write(os.path.join(logs, f"cover-{name}"), {k: sorted(v) for k, v in
                                                            cover.items()})  # fmt: skip
            # Under xdist the controller is given every report; a worker only its own.
            if not hasattr(config, "workerinput"):
                _write(os.path.join(logs, f"seconds-{name}"), self.seconds)
            flush()

    return Recorder()


def _write(path: str, data: object) -> None:
    with open(path, "x", encoding="utf-8", newline="\n") as f:
        json.dump(data, f)


def source_of(rel: str) -> str:
    """The `.py` file a read under `__pycache__` caches; any other path as it is."""
    parts = rel.split("/")
    if len(parts) >= 2 and parts[-2] == "__pycache__" and parts[-1].endswith(".pyc"):
        return "/".join([*parts[:-2], parts[-1].split(".", 1)[0] + ".py"])
    return rel


def read_logs(logs) -> dict:
    """What a recorded run left in `logs`: each test's covered files and seconds, and each
    owner's hook reads and listings, with the owners a child process read for."""
    from pathlib import Path

    found: dict = {"cover": {}, "seconds": {}, "reads": {}, "lists": {}, "child": set()}
    for path in sorted(Path(logs).iterdir()):
        data = json.loads(path.read_text(encoding="utf-8"))
        if path.name.startswith("cover-"):
            for test, files in data.items():
                found["cover"].setdefault(test, set()).update(files)
        elif path.name.startswith("seconds-"):
            for test, seconds in data.items():
                found["seconds"][test] = found["seconds"].get(test, 0.0) + seconds
        elif path.name.startswith("hook-"):
            for kind in ("reads", "lists"):
                for owner, paths in data[kind].items():
                    found[kind].setdefault(owner, set()).update(paths)
                    if data["child"]:
                        found["child"].add(owner)
    return found


def _dirs(files: list[str]) -> dict[str, list[str]]:
    """Every directory of the tracked `files`, the root as `.`, with the files directly in it."""
    dirs: dict[str, list[str]] = {".": []}
    for path in files:
        parts = path.split("/")
        for depth in range(1, len(parts)):
            dirs.setdefault("/".join(parts[:depth]), [])
        dirs["/".join(parts[:-1]) or "."].append(path)
    return dirs


def assemble(commit: str, built: str, files: list[str], closures: dict, logs: dict) -> dict:
    """The map, from the tracked `files`, each test file's import closure and a run's `logs`
    (`read_logs()`): one record for each test the run timed."""
    import impact_gate

    index = {path: i for i, path in enumerate(files)}
    dirs = _dirs(files)
    tests = {}
    for test, seconds in sorted(logs["seconds"].items()):
        file = impact_gate.file_of(test)
        owners = (test, COLLECT + file)
        paths = {file, *closures.get(file, ()), *logs["cover"].get(test, ())}
        listed: set[str] = set()
        for owner in owners:
            paths |= {source_of(p) for p in logs["reads"].get(owner, ())}
            listed |= logs["lists"].get(owner, set())
        for folder in listed:
            paths.update(dirs.get(folder, ()))
        whole = "." in listed or len(listed & set(dirs)) >= impact_gate.WHOLE_DIRS
        tests[test] = {
            "reads": sorted(index[p] for p in paths if p in index),
            "seconds": round(seconds, 3),
            "whole": whole,
        }
    return {"version": impact_gate.VERSION, "commit": commit, "built": built, "files": files,
            "tests": tests}  # fmt: skip


def _local(name: str, tests):
    """The test helper module `name` imports, when it is one of `tests`."""
    found = tests / f"{name}.py"
    return found if found.is_file() else None


def _paths_named(node) -> list[str]:
    """The string parts of a `/` chain (`ROOT / "scripts" / "sdlc.py"`), joined."""
    import ast

    parts: list[str] = []
    while isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
        if isinstance(node.right, ast.Constant) and isinstance(node.right.value, str):
            parts.insert(0, node.right.value)
        node = node.left
    return ["/".join(parts)] if parts else []


def loads(path, follow: tuple[str, ...] = (), tests=None, root=None) -> set[str]:
    """The repo's Python files `path` imports or loads, by its repo path: each test helper it
    imports from `tests` (this repo's `tests/` unless given), each `.py` it names by a `/` chain
    from `root` (this repo's), and each module of a loaded script it reaches as `sdlc.<module>`
    or `factory.<module>`; and the same of each helper in `follow`. A helper it never follows is
    shared code, and what that helper loads is shared with it."""
    import ast
    from pathlib import Path

    root = Path(root) if root is not None else Path(HERE).parent
    tests = Path(tests) if tests is not None else root / "tests"
    script_dirs = {"sdlc": root / "scripts", "factory": root / "plugins" / "factory" / "scripts"}
    found: set[str] = set()
    todo, done = [Path(path)], set()
    while todo:
        here = todo.pop()
        if here in done:
            continue
        done.add(here)
        tree = ast.parse(here.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                names = [node.module]
            for name in names:
                helper = _local(name, tests)
                if helper:
                    rel = f"tests/{helper.name}"
                    found.add(rel)
                    if rel in follow:
                        todo.append(helper)
            if isinstance(node, ast.BinOp):
                for joined in _paths_named(node):
                    if joined.endswith(".py") and (root / joined).is_file():
                        found.add(joined)
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id in script_dirs
                and (script_dirs[node.value.id] / f"{node.attr}.py").is_file()
            ):
                found.add((script_dirs[node.value.id] / f"{node.attr}.py").relative_to(root)
                          .as_posix())  # fmt: skip
    return found


def closures_of(root, files: list[str]) -> dict[str, set[str]]:
    """Each test file's static import closure in `root`, following every helper in `tests/`."""
    from pathlib import Path

    root = Path(root)
    helpers = tuple(f for f in files if f.startswith("tests/") and f.count("/") == 1
                    and f.endswith(".py"))  # fmt: skip
    return {
        f: loads(root / f, helpers, root / "tests", root)
        for f in helpers
        if f.rsplit("/", 1)[1].startswith("test_")
    }


def _git(cwd, *args: str) -> str:
    import subprocess

    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout  # fmt: skip


def base_branch(cwd) -> str:
    """The base branch `sdlc.py config` resolves for the checkout at `cwd` (`git.base`)."""
    import subprocess

    script = os.path.join(os.path.dirname(HERE), "scripts", "sdlc.py")
    done = subprocess.run(["uv", "run", "--quiet", "--script", script, "config"], cwd=cwd,
                          capture_output=True, text=True, encoding="utf-8", check=True)  # fmt: skip
    return json.loads(done.stdout)["git"]["base"]


def run_suite(clone, logs, tmp) -> int:
    """The whole suite in `clone`, recorded into `logs`, on `SDLC_CPUS` workers (all the cores
    when unset); pytest's exit."""
    import subprocess

    hooks = os.path.join(tmp, "hook")
    os.mkdir(hooks)
    env = record_env(hooks, str(logs), str(clone), coverage=True)
    argv = [sys.executable, "-m", "pytest", "-q", "-p", "sitecustomize", "-p", "no:cacheprovider",
            "-n", os.environ.get("SDLC_CPUS") or "auto", "--dist", "worksteal"]  # fmt: skip
    return subprocess.run(argv, cwd=clone, env=env).returncode


def build(cwd, base: str | None = None, suite=run_suite, at=None) -> int:
    """Build the map from the checkout at `cwd`: 0 once it is written, 1 when the suite is red.
    `base` stands in for `base_branch()`, `suite` for `run_suite()` and `at` for the clock."""
    import datetime as dt
    import tempfile
    from pathlib import Path

    import impact_gate

    common = Path(_git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    base = base or base_branch(cwd)
    commit = _git(cwd, "rev-parse", "--verify", f"{base}^{{commit}}").strip()
    built = (at or dt.datetime.now(dt.UTC)).strftime(impact_gate.STAMP)
    with tempfile.TemporaryDirectory(prefix="impact-map-") as tmp:
        clone, logs = Path(tmp) / "repo", Path(tmp) / "logs"
        logs.mkdir()
        _git(cwd, "clone", "--quiet", "--no-checkout", str(common), str(clone))
        _git(clone, "checkout", "--quiet", "--detach", commit)
        code = suite(clone, logs, tmp)
        if code:
            print(f"The suite is red at {base} ({commit[:12]}), pytest exit {code}: wrote nothing.")
            return 1
        files = _git(clone, "ls-files", "-z").split("\0")[:-1]
        recorded = read_logs(logs)
        m = assemble(commit, built, files, closures_of(clone, files), recorded)
    target = common / impact_gate.MAP_FILE
    temp = target.with_name(f"{impact_gate.MAP_FILE}.{os.getpid()}.tmp")
    try:
        temp.write_text(json.dumps(m, separators=(",", ":")) + "\n", encoding="utf-8",
                        newline="\n")  # fmt: skip
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)
    tests = m["tests"]
    children = sum(1 for t in tests if t in recorded["child"])
    print(f"Wrote {target} at {base} ({commit[:12]}): {len(tests)} tests, "
          f"{children / max(len(tests), 1):.0%} with reads in a child process, "
          f"{sum(1 for r in tests.values() if r['whole'])} flagged whole.")  # fmt: skip
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args != ["build"]:
        print("usage: impact_map.py build", file=sys.stderr)
        return 2
    try:
        return build(os.getcwd())
    except Exception as error:  # noqa: BLE001 - any failure writes nothing
        print(f"The map couldn't be built, so nothing was written: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
elif __name__ == "sitecustomize":
    install()
