# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9cc6ec4f-ff7c-413a-a557-04c93662a796
Task: rework

### Call 1

Command:
    grep -n "def train_live" -A7 plugins/factory/scripts/landing.py; grep -n "def write_train" -A16 plugins/factory/scripts/landing.py | tail -10
Exit: 0
Output:
    2410:def train_live(state: dict) -> list[str]:
    2411-    """The changes still in the train, in its order: neither ejected nor landed."""
    2412-    return [
    2413-        n for n in state["order"]
    2414-        if not state["changes"][n].get("ejected") and not state["changes"][n].get("landed")
    2415-    ]  # fmt: skip
    2416-
    2417-
    2399-        try:
    2400-            began = json.loads(path.read_text(encoding="utf-8")).get("began")
    2401-        except (OSError, ValueError, AttributeError):
    2402-            began = None
    2403-        path.unlink(missing_ok=True)
    2404-        if began:
    2405-            _log_train(root, {"began": began, "ended": factory._utc_now()})
    2406-        return
    2407-    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8", newline="\n")
    2408-

### Call 2

Command:
    cat >> tests/test_train.py <<'EOF'


    def _landed_alone(tmp_path: Path, line: str) -> tuple[Path, Path]:
        """A repo whose `HEAD` is a landing commit ending in `line`, and change `001-alone`'s folder."""
        root = _plain_repo(tmp_path)
        folder = root / ".sdlc" / "work" / "001-alone"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text("---\nid: 001\nstage: shipped\n---\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"Alone\n\nIt does.\n\nRefs #1\n{line}")
        return root, folder


    def _train_of(root: Path, folder: Path, by: str, relanded: bool) -> None:
        state = {"by": by, "order": [folder.name], "base": "main",
                 "changes": {folder.name: {"worktree": str(root), "relanded": relanded}}}  # fmt: skip
        factory.landing.write_train(root, state)


    def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
        """311 D2: `_relanded_by_person()` rewrites `by=` alone, and only for a change already
        committed when a train the person began took it: never under an `auto` or `autopilot` train,
        nor for a change that train committed itself."""
        L = factory.landing
        for n, (by, relanded) in enumerate((("auto", True), ("autopilot", True), ("person", False))):
            root, folder = _landed_alone(tmp_path / str(n), "Sdlc-Landed: by=auto")
            _train_of(root, folder, by, relanded)
            before = _git(root, "log", "-1", "--format=%B")
            assert L._relanded_by_person(root, folder) is None
            assert _git(root, "log", "-1", "--format=%B") == before, (by, relanded)
        line = "Sdlc-Landed: by=autopilot impact=minor proposed=patch unreviewed=2"
        root, folder = _landed_alone(tmp_path / "person", line)
        _train_of(root, folder, "person", True)
        before = _git(root, "log", "-1", "--format=%B")
        assert L._relanded_by_person(root, folder) is None
        after = _git(root, "log", "-1", "--format=%B")
        assert after == before.replace("by=autopilot", "by=person"), after
        assert L._relanded_by_person(root, folder) is None
        assert _git(root, "log", "-1", "--format=%B") == after, "once"


    @needs_uv
    def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
        """311 D2: a file staged outside the change's folder before `land --close` of a relanded
        change stays out of its commit: the rewrite of `by=` amends the message alone, and close
        refuses the stray."""
        root = _repo(tmp_path, check="true")
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert (code, out["state"]) == (0, "committed"), out
        _begin(root, capsys, "person", "001")
        assert factory.read_train(root)["changes"][tree.name]["relanded"] is True
        (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
        _git(tree, "add", "stray.txt")
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 1, out
        assert "stray.txt" not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert "stray.txt" not in _git(root, "ls-tree", "-r", "--name-only", "main").splitlines()
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "records_a_relanded or staged_stray"
Exit: 1
Output:
            change stays out of its commit: the rewrite of `by=` amends the message alone, and close
            refuses the stray."""
            root = _repo(tmp_path, check="true")
            tree = _ready(root, "aa", {"aa.txt": "aa\n"})
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
            assert (code, out["state"]) == (0, "committed"), out
            _begin(root, capsys, "person", "001")
            assert factory.read_train(root)["changes"][tree.name]["relanded"] is True
            (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
            _git(tree, "add", "stray.txt")
            code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    >       assert code == 1, out
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py.../host', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is none
    E       assert 0 == 1

    tests/test_train.py:4071: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_only_the_persons_train_records_a_relanded_landing_as_theirs
    FAILED tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray
    2 failed, 227 deselected in 6.24s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py -k "records_a_relanded"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 228 deselected in 1.48s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_train.py -k "staged_stray"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 228 deselected in 4.89s

### Call 5

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "kept or fix or relanded or stray or close"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 99.32s (0:01:39)

