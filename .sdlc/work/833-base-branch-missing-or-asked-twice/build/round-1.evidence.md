# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e8db179-732b-4c56-b54a-c5dcd65310be
Task: build

### Call 1

Command:
    ls .sdlc/work/833-base-branch-missing-or-asked-twice && cat .sdlc/work/833-base-branch-missing-or-asked-twice/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    **Tests**, each seen failing first:

    - the three `retro` commands with no base branch, with the config committed, not committed, and with
      no commit at all, and each workaround count null with its reason;
    - two worktrees of one repo ask once; a worktree naming its own base keeps it; two submodules, or two
      bare repos in one folder, never share;
    - a base branch made during the command is found;
    - `_docs_lists_at()` for a missing branch, a branch with no config, and one with a config that won't
      parse;
    - a worktree naming its own `docs.product` still gets it;
    - the number of git processes `preflight` starts from a worktree;
    - the board gives the new base after a rename, with no restart.

    Turned down, as the design notes say: a second reader of the config for the docs keys, keeping the
    cache between the tests' in-process calls, and naming the base in every test repo.
    ?? .sdlc/work/
    be3896a1 Close 813-save-questions-for-the-retrospective
    4de9d7f1 A repo saves its own questions, and the retrospective answers them
    85bb37a6 Close 814-one-reading-of-who-made-each-edit

### Call 2

Command:
    grep -n "_TRUNKS\|_COMMON_DIRS\|def _resolve_trunk\|def _checkouts\|def _docs_lists_at\|def git_common_dir\|def _config_at\|def main_root\|_BASE_CONFIGS" scripts/*.py | head -60; grep -n "_workarounds\|_log_blocks" scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:1559:        return _COMMON_DIRS[key]
    scripts/sdlc.py:1563:    _COMMON_DIRS[key] = Path(out)
    scripts/sdlc.py:1564:    return _COMMON_DIRS[key]
    scripts/sdlc.py:1567:def main_root(root: Path) -> Path:
    scripts/sdlc.py:8974:def _checkouts(root: Path) -> list[tuple[Path, str | None]]:
    scripts/sdlc.py:12371:    Read once a process (`_BASE_CONFIGS`): the many readers of one command ask git once, and a
    scripts/sdlc.py:12377:    if key not in _BASE_CONFIGS:
    scripts/sdlc.py:12385:        _BASE_CONFIGS[key] = cfg
    scripts/sdlc.py:12386:    return _BASE_CONFIGS[key]
    scripts/sdlc.py:12389:_BASE_CONFIGS: dict[tuple[Path, str | None], dict] = {}
    scripts/sdlc.py:12728:            _BASE_CONFIGS.clear()
    scripts/sdlc.py:12775:    _BASE_CONFIGS.clear()
    scripts/sdlc.py:15409:def _docs_lists_at(home: Path, trunk: str | None) -> dict[str, list[str]] | None:
    150:        # A hand commit on the change's branch is the change's own (`_workarounds()`): nothing
    5639:    workarounds, unknown = _workarounds(home, cfg, since, changes, dropped, bases)
    6565:def _log_blocks(home: Path, *args: str) -> list[tuple[str, str, str, str]]:
    6593:    for sha, short, subject, diff in _log_blocks(home, "-p", trunk, "--", *paths):
    6645:def _workarounds(
    6664:    commits = _log_blocks(home, "--name-only", f"{start}..{trunk}" if start else trunk)
    6812:    start is `_workarounds()`'s. Each count carries its `n`, null over too few. Read-only."""

### Call 3

Command:
    sed -n 820,935p scripts/sdlc.py; sed -n 1545,1580p scripts/sdlc.py; sed -n 8965,9010p scripts/sdlc.py; sed -n 15400,15445p scripts/sdlc.py; sed -n 6560,6760p scripts/retro.py; sed -n 175,200p scripts/board.py
Exit: 0
Output:
    def _copy_only(read):
        """A board reading of the register on GitHub issues as `status` last read it, never from
        GitHub itself (558 R10), and of the base branch's `[register] backend` as it is now: held for
        the reading alone, so nothing it sets outlives it."""

        @functools.wraps(read)
        def reading(root: Path) -> dict:
            sdlc._BASE_CONFIGS.clear()
            with sdlc.register_github.copy_only():
                return read(root)

        return reading


    @_copy_only
    def state(root: Path) -> dict:
        """Every open change this checkout can see, as `status` finds them, each a card's worth, and
        each shipped or dropped one still waiting on `/sdlc:close`."""
        home = sdlc.main_root(root)

### Call 4

Command:
    ls tests | head -80; grep -rn "_TRUNKS\|_COMMON_DIRS" tests scripts plugins --include=*.py | grep -v "^scripts/sdlc.py" | head -30; grep -rln "_docs_lists_at\|_workarounds" tests | head
Exit: 0
Output:
    test_intake.py
    tests/in_process.py:65:    ("sdlc", "_TRUNKS"),
    tests/in_process.py:67:    ("sdlc", "_COMMON_DIRS"),
    tests/in_process.py:70:    ("factory", "_COMMON_DIRS"),
    tests/test_readiness.py:424:    sdlc._TRUNKS.clear()  # one command's cache of the branch it detected
    tests/test_supervisor.py:680:    factory._COMMON_DIRS.clear()
    tests/test_tune.py:243:    sdlc._TRUNKS.clear()
    tests/test_land.py:253:    sdlc._TRUNKS[Path("/nowhere")] = "main"
    tests/test_land.py:256:    seeded = [(sdlc, "_COMMON_DIRS"), (factory, "_COMMON_DIRS"), (factory, "_MAIN_CHECKOUTS")]
    tests/test_land.py:263:    assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
    tests/test_checkout.py:230:    sdlc._TRUNKS.clear()  # detected once a process, and this case may just have renamed it
    plugins/factory/scripts/factory.py:7552:_COMMON_DIRS: dict[Path, Path] = {}
    plugins/factory/scripts/factory.py:7557:    git. Kept in `_COMMON_DIRS` once read."""
    plugins/factory/scripts/factory.py:7559:    if key in _COMMON_DIRS:
    plugins/factory/scripts/factory.py:7560:        return _COMMON_DIRS[key]
    plugins/factory/scripts/factory.py:7564:    _COMMON_DIRS[key] = Path(common)
    plugins/factory/scripts/factory.py:7565:    return _COMMON_DIRS[key]
    plugins/factory/scripts/factory.py:14824:# `_COMMON_DIRS`: a failed read is never kept.
    tests/test_preflight.py
    tests/test_retro.py

### Call 5

Command:
    sed -n 1,120p tests/in_process.py; grep -n "_docs_lists_at\|_workarounds" tests/test_preflight.py tests/test_retro.py | head; grep -n "git processes\|count_git\|git_calls\|spawn" tests/test_preflight.py | head -20
Exit: 0
Stages: 1 0
Output:
        """Whether an in-process call is under way: `git_calls()` counts none of its git calls."""
        return _DEPTH[0] > 0


    def _script_argv(args) -> bool:
        """Whether `args` starts `sdlc.py` or `factory.py`, runs `uv` with `--script`, or is an
        `sh -c` whose command names either script (673). Git's own argv may name either file as a
        path it reads, so git is never one."""
        argv = [args] if isinstance(args, (str, bytes, os.PathLike)) else list(args)
        names = [Path(os.fsdecode(a)).name for a in argv]
    tests/test_preflight.py:1142:    assert sdlc._docs_lists_at(root, "gone") is None
    tests/test_retro.py:6877:def _workarounds(root: Path) -> dict:
    tests/test_retro.py:6897:    out = _workarounds(root)
    tests/test_retro.py:6915:    out = _workarounds(root)
    tests/test_retro.py:6928:    out = _workarounds(root)
    tests/test_retro.py:6947:    out = _workarounds(root)["restored"]
    tests/test_retro.py:6980:    over = _workarounds(root)["overrides"]
    tests/test_retro.py:7021:    over = _workarounds(root)["overrides"]
    tests/test_retro.py:7040:    assert _workarounds(root)["overrides"]["fixes"] == {"count": 2, "n": 2}
    tests/test_retro.py:7402:def test_a_host_s_simplicity_shows_workarounds_alone(tmp_path: Path) -> None:

### Call 6

Command:
    sed -n 1100,1160p tests/test_preflight.py; grep -n "git_calls" tests/*.py | head -20; sed -n 6860,6935p tests/test_retro.py
Exit: 0
Output:
        assert out["outside"]["rows"] == [{"sha": sha, "subject": "tidy the readme"}]
        assert out["outside"]["n"] == 3


    def test_a_hand_commit_to_a_record_is_told_from_one_to_code(tmp_path: Path) -> None:
        """180 R2: an outside commit touching a record counts as `hand_record`; one touching only code
        as `outside`."""
        root = _repo(tmp_path)
        _record(root)
        _close(root, "001-reopen-drafts", based=True)
        fixed = _hand(root, "put the entry back", {INBOX_PATH: _register("2026-10-02-1")})
        code = _hand(root, "quick fix", {"src/drafts.py": "fixed\n"})
        out = _workarounds(root)
        assert out["hand_record"]["rows"] == [{"sha": fixed, "subject": "put the entry back"}]
        assert out["outside"]["rows"] == [{"sha": code, "subject": "quick fix"}]
        assert out["hand_record"]["count"] == out["outside"]["count"] == 1


    def test_an_entry_filed_again_after_it_was_retired_is_restored(tmp_path: Path) -> None:
        """180 R3: the register gaining an id it held before, from before the window too, is a

### Call 7

Command:
    grep -n "def git_calls" -A40 tests/conftest.py; grep -n "^def \(git\|commit\|_repo\|repo\|init\)" tests/conftest.py tests/test_retro.py | head -30; grep -n "^from\|^import\|^sdlc =\|^board =\|load_" tests/test_retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    9:from __future__ import annotations
    11:import contextlib
    12:import importlib.util
    13:import json
    14:import os
    15:import re
    16:import shutil
    17:import subprocess
    18:import sys
    19:from collections import Counter
    20:from datetime import date
    21:from pathlib import Path
    23:import pytest
    35:sdlc = _load()
    166:    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    191:    "_load_indicators", "indicators",
    379:    cfg = sdlc.load_config(root)[0]
    759:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    1190:    shown = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    1647:    return sdlc.retro_due(root, sdlc.load_config(root)[0])

### Call 8

Command:
    sed -n 25,170p tests/test_retro.py; sed -n 80,130p tests/factory_helpers.py; grep -n "insights\|def cmd_retro\b\|\"--report\"\|--insights" scripts/sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
        monkeypatch.setattr(factory, "_session", session)


    def _change(
        tmp_path: Path,
        tier: int = 2,
        stage: str = "design",
    262:GUIDES = {"process": "process.md", "review": "review.md", "insights": "insights.md"}
    343:        # The repo's own synthesis questions, read after the plugin's `guide/insights.md`, which
    344:        # /sdlc:retro's insights answer. Off while the file doesn't exist.
    345:        "insights": ".sdlc/INSIGHTS.md",
    497:    "process", "review", "policy", "health", "direction", "project", "product", "insights",
    982:    """Where a host doc is, and whether it exists. The process, review and insights docs also name
    1097:    # health and insights docs, which are off while they don't exist.
    1098:    optional = ("direction", "project", "product", "health", "insights")
    1219:# `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
    12904:    arg("--report", action="store_true", help="the report retro-commit would write, as Markdown"),
    12906:        "--insights",
    12912:    return retro.cmd_retro(root, args.metrics, args.report, args.insights)
    13025:    "commit the direction doc, the inbox and the report as `Retrospective <date>`, the insights "

### Call 9

Command:
    grep -n "cmd_retro\|run_main\|sdlc.main(" tests/test_retro.py | head; grep -n "def run_main" -A25 tests/in_process.py; grep -n "def cmd_retro" -A30 scripts/retro.py
Exit: 0
Output:
    9760-    it was edited by hand. The day's insights draft (`insights_rel()`), when there is one, is
    9761-    rendered into the report's `{{insights}}`, never committed, and removed once the commit is
    9762-    made (189 R6); the day's experience draft (`experience_rel()`) the same way, into
    9763-    `{{experience}}` (190 R5).
    9764-    Every refusal is found before anything is written, the draft's problems included. It holds
    9765-    `closing._main_lock()` from its reading to its commit, so no other session's filing comes
    9766-    between them.
    9767-
    9768-    With `[git] land = "pr"` on the base branch, or one already proposed, the commit goes through a
    9769-    pull request of its own instead (`land_record._record_pr`, 554): `approved` is the key of what
    9770-    its question named, and a later run takes it on. `--check` writes nothing: it says how it
    9771-    lands, with that way's `commits` clause, its question or where the one in flight stands."""
    9772-    home = sdlc.main_root(root)
    9773-    with sdlc.closing._main_lock(home):
    9774-        return _retro_commit(root, home, today or date.today(), source, check_only, approved)
    9775-
    9776-
    9777-def _retro_commit(
    9778-    root: Path, home: Path, day: date, source: Path | None, check_only: bool, approved: str | None
    9779-) -> int:

### Call 10

Command:
    sed -n 7040,7060p tests/test_retro.py; grep -n "_TRUNKS\|_COMMON_DIRS\|autouse" tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
        _record(root, "2026-10-23")
        _close(root, "002-draft-titles", closed="2026-10-23", trailers=FACTORY)
        tput = _retro(root)["by_way"]["throughput"]["factory"]
        assert tput == {"closed": 1, "weeks": 0.1, "per_week": None, "why": "window under a week"}
        text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        assert "| Closed per week | – (1) |" in text


    def test_bisections_and_accept_stops_carry_per_change_null_over_none(tmp_path: Path) -> None:
        """184 R18: with no factory landing, `per_change` is null on both, never 0."""
    257:@pytest.fixture(scope="session", autouse=True)
    290:@pytest.fixture(scope="session", autouse=True)
    307:@pytest.fixture(scope="session", autouse=True)
    320:@pytest.fixture(scope="session", autouse=True)
    354:@pytest.fixture(autouse=True)
    366:    running the suite would see the person's write refused. Named, never autouse: a test of that
    377:@pytest.fixture(autouse=True)
    389:@pytest.fixture(autouse=True)
    417:@pytest.fixture(autouse=True)
    435:@pytest.fixture(autouse=True)

### Call 11

Command:
    sed -n 350,460p tests/conftest.py
Exit: 0
Output:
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

### Call 12

Command:
    cat >> tests/test_retro.py <<'EOF'


    # ---------------------------------------------------------------- no base branch (833)


    def _no_base(tmp_path: Path, config: str) -> Path:
        """A repo on `work`, never `main`, with no `origin/HEAD`, so no base branch is found: its
        `.sdlc/config.toml` `committed`, `uncommitted` beside one commit, or `bare`, with no commit."""
        root = tmp_path / "repo"
        (root / ".sdlc").mkdir(parents=True)
        (root / ".sdlc" / "config.toml").write_text("", encoding="utf-8")
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "work")
        if config != "bare":
            _git(root, "add", *(["-A"] if config == "committed" else ["README.md"]))
            _git(root, "commit", "-q", "-m", "init")
        return root


    @pytest.mark.parametrize("config", ["committed", "uncommitted", "bare"])
    @pytest.mark.parametrize("way", ["json", "report", "insights"])
    def test_retro_runs_with_no_base_branch(tmp_path: Path, capsys, config: str, way: str) -> None:
        """833: `retro`, `--report` and `--insights` exit 0 where no base branch is found, its config
        committed or not, and each workaround count is null with its reason, never 0."""
        root = _no_base(tmp_path, config)
        assert sdlc.load_config(root)[0]["git"]["base"] is None
        code = sdlc.retro.cmd_retro(root, report=way == "report", insights=way == "insights")
        assert code == 0, capsys.readouterr()
        out = _workarounds(root)
        for kind in ("outside", "hand_record", "unknown", "restored"):
            assert out[kind]["count"] is None and out[kind]["missing_because"], (kind, out[kind])
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k no_base_branch -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                kwargs['file_actions'] = file_actions

    >       self.pid = os.posix_spawn(executable, args, env, **kwargs)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: expected str, bytes or os.PathLike object, not NoneType

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1784: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_retro_runs_with_no_base_branch[json-uncommitted]
    FAILED tests/test_retro.py::test_retro_runs_with_no_base_branch[json-bare] - ...
    FAILED tests/test_retro.py::test_retro_runs_with_no_base_branch[report-uncommitted]
    FAILED tests/test_retro.py::test_retro_runs_with_no_base_branch[report-bare]
    FAILED tests/test_retro.py::test_retro_runs_with_no_base_branch[insights-uncommitted]
    FAILED tests/test_retro.py::test_retro_runs_with_no_base_branch[insights-bare]
    6 failed, 5 passed, 489 deselected in 9.70s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_retro.py -k no_base_branch -p no:randomly 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...........                                                              [100%]
    11 passed, 489 deselected in 8.54s

### Call 14

Command:
    grep -n "line-length" pyproject.toml
Exit: 0
Output:
    28:line-length = 100

### Call 15

Command:
    sed -n 1,60p tests/test_preflight.py | grep -n "import\|^sdlc\|^def _git\|_docs_config" ; grep -n "def _docs_config" -A12 tests/test_preflight.py; grep -n "def _git" -A8 tests/test_preflight.py
Exit: 0
Output:
    1100-
    1101-
    1102-@pytest.mark.parametrize(
    1103-    ("ours", "docs", "reviewed"),
    1104-    [
    1105-        # The change cuts both lists: the base branch's still stand.
    1106-        (([], []), ["GUIDE.md"], ["site/**"]),
    1107-        # The change adds to them: the base's first, then its own, each once.
    1108-        (
    1109-            (["NEW.md", "GUIDE.md"], ["extra/**", "site/**"]),
    1110-            ["GUIDE.md", "NEW.md"],
    110:def _git(root: Path, *args: str) -> str:
    111-    out = subprocess.run(
    112-        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    113-    )
    114-    return out.stdout.strip()
    115-
    116-
    117-@pytest.fixture
    118-def change(tmp_path: Path) -> tuple[Path, Path]:

### Call 16

Command:
    grep -n "^def _git(" -A25 scripts/sdlc.py | head -40; grep -n "^from\|^import" tests/test_git_reads.py
Exit: 0
Output:
    1371-        answer = out.stdout.strip()
    1372-    except (subprocess.CalledProcessError, FileNotFoundError):
    1373-        answer = None
    1374-    if cls == "keep" and memo is not None:
    1375-        memo[key] = answer
    1376-    return answer
    1377-
    1378-
    6:from __future__ import annotations
    8:import ast
    9:import importlib.util
    10:import json
    11:import os
    12:import subprocess
    13:import threading
    14:import types
    15:from pathlib import Path
    17:import in_process
    18:import pytest
    19:from factory_helpers import git_calls

### Call 17

Command:
    python3 - <<'EOF'
    p='tests/test_preflight.py'
    s=open(p).read()
    anchor='''    assert sdlc._docs_lists_at(root, "gone") is None
    '''
    add='''

    def _gits(monkeypatch) -> list[tuple[str, ...]]:
        """Every git process started from now on, as its argv after `git`, each still run."""
        calls: list[tuple[str, ...]] = []
        real = subprocess.run

        def run(argv, *args, **kwargs):
            if isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
                calls.append(tuple(str(a) for a in argv[1:]))
            return real(argv, *args, **kwargs)

        monkeypatch.setattr(subprocess, "run", run)
        return calls


    @pytest.mark.parametrize(
        ("config", "lists", "gits"),
        [
            # A config the branch holds is read in one show, never a probe first.
            (_docs_config(["GUIDE.md"], ["site/**"]), {"context": ["GUIDE.md"], "reviewed": ["site/**"]}, 1),
            # No config on the branch: the defaults, the branch probed once the show fails.
            (None, None, 2),
            # A config that won't parse: the defaults.
            ("[docs\\n", None, 1),
        ],
    )
    def test_the_base_branch_s_docs_lists_are_read_in_one_show(
        tmp_path: Path, monkeypatch, config, lists, gits
    ) -> None:
        """833: `_docs_lists_at()` reads the base branch's config first, and asks whether the branch
        is there only when that read fails, as `_config_at()` does: a missing branch is None, one
        holding no config or one that won't parse the defaults."""
        root = tmp_path / "repo"
        root.mkdir()
        (root / "README.md").write_text("a repo\\n", encoding="utf-8")
        if config is not None:
            (root / ".sdlc").mkdir()
            (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        defaults = {k: list(sdlc.CONFIG_KEYS["docs"][k]) for k in sdlc.DOCS_LISTS}
        calls = _gits(monkeypatch)
        assert sdlc._docs_lists_at(root, "main") == (lists or defaults)
        assert len(calls) == gits, calls
        assert sdlc._docs_lists_at(root, "gone") is None
        assert sdlc._docs_lists_at(root, None) is None
    '''
    assert anchor in s
    s=s.replace(anchor,anchor+add,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format -q tests/test_preflight.py tests/test_retro.py; uv run --group dev pytest -q tests/test_preflight.py -k one_show -p no:randomly 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_preflight.py:1192: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_preflight.py::test_the_base_branch_s_docs_lists_are_read_in_one_show[[docs]\ncontext = ["GUIDE.md"]\nreviewed = ["site/**"]\n-lists0-1]
    FAILED tests/test_preflight.py::test_the_base_branch_s_docs_lists_are_read_in_one_show[[docs\n-None-1]
    2 failed, 1 passed, 91 deselected in 0.71s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_preflight.py -k "one_show or docs_review_keeps" -p no:randomly 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .....                                                                    [100%]
    5 passed, 89 deselected in 0.95s

### Call 19

Command:
    grep -n "^def load_config" -A60 scripts/sdlc.py | grep -n "main_root\|git_common_dir\|_resolve_docs\|def \|_git(" ; grep -n "_checkouts(" scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:3342:    next `new` would land on it again. 0 outside git. `listed` is `_checkouts()`'s, when the
    scripts/sdlc.py:3361:    listed = _checkouts(home)
    scripts/sdlc.py:3853:    closed. `listed` is `_checkouts()`'s, when the caller holds it."""
    scripts/sdlc.py:3923:    teammate's change in `theirs`, `remote_proposals()`'s list. `listed` is `_checkouts()`'s, when
    scripts/sdlc.py:4463:    printed, when it names none or several. `listed` is `_checkouts()`'s, when the caller holds
    scripts/sdlc.py:4660:    line (`taken_by`, `_nit_claims()`), else null; `listed` is `_checkouts()`'s, when the caller
    scripts/sdlc.py:4673:        listed = _checkouts(root)
    scripts/sdlc.py:8622:    `_checkouts()`'s, or `listed`, the list it gave a caller that holds it (671 R8)."""
    scripts/sdlc.py:8623:    return [(t, b) for t, b in (_checkouts(root) if listed is _UNREAD else listed) if b]
    scripts/sdlc.py:8643:    Read-only. `listed` is `_checkouts()`'s, when the caller holds it.
    scripts/sdlc.py:8666:    `_checkouts()`'s, when the caller holds it."""
    scripts/sdlc.py:8667:    listed = _checkouts(root) if listed is _UNREAD else listed
    scripts/sdlc.py:8974:def _checkouts(root: Path) -> list[tuple[Path, str | None]]:
    scripts/sdlc.py:8993:    listed = _checkouts(root) if listed is _UNREAD else listed
    scripts/sdlc.py:9965:    that list when the caller already has it, and `listed` `_checkouts()`'s."""
    scripts/sdlc.py:9966:    listed = _checkouts(root) if listed is _UNREAD else listed
    scripts/sdlc.py:14761:    with no edit. `listed` is `_checkouts()`'s, when the caller holds it."""
    scripts/sdlc.py:14824:    `_checkouts()`'s, when the caller holds it."""
    scripts/sdlc.py:15602:    listed = _checkouts(root)
    scripts/sdlc.py:18815:    listed = _checkouts(root)

### Call 20

Command:
    sed -n 116,175p tests/test_preflight.py; grep -n "cmd_preflight(" tests/test_preflight.py | head -5
Exit: 0
Stages: 0 0
Output:
            assert out[part] == _json(capsys, run)[1], part
        # The fixture puts something in every part, so equal is never equally empty.
        assert [i["text"] for i in out["undone"]["items"]] == ["the empty list"]
        assert [n["id"] for n in out["nits"]["nits"]] == ["2026-10-04-1"]
        assert [c["number"] for c in out["closes"]["closes"]] == [12, 15]
        assert [c["name"] for c in out["checks"]["checks"]] == ["The list reopens a draft"]
        assert "scripts/AGENTS.md" in [d["path"] for d in out["context"]["docs"]]


    def test_preflight_writes_nothing(change, capsys) -> None:
        root, folder = change
        before = (_git(root, "status", "--porcelain"), sorted(p.name for p in folder.iterdir()))
        sdlc.cmd_preflight(root, "001")
        capsys.readouterr()
        after = (_git(root, "status", "--porcelain"), sorted(p.name for p in folder.iterdir()))
    149:    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    173:    sdlc.cmd_preflight(root, "001")
    184:    _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    190:    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
    198:    code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_preflight.py'
    s=open(p).read()
    anchor='''def test_preflight_writes_nothing(change, capsys) -> None:'''
    add='''def test_preflight_from_a_worktree_asks_for_the_base_branch_once(
        tmp_path: Path, monkeypatch, capsys
    ) -> None:
        """833: run from a change's worktree, `preflight` detects the base branch once for the repo,
        not once for each checkout, and the git processes it starts are held to a count."""
        home = tmp_path / "repo"
        (home / ".sdlc" / "work").mkdir(parents=True)
        (home / "README.md").write_text("a repo\\n", encoding="utf-8")
        (home / ".sdlc" / "work" / "inbox.md").write_text(NITS, encoding="utf-8")
        _git(home, "init", "-q", "-b", "main")
        _git(home, "add", "-A")
        _git(home, "commit", "-q", "-m", "init")
        root = home / ".claude" / "worktrees" / "001-reopen-drafts"
        _git(home, "worktree", "add", "-q", "-b", "001-reopen-drafts", str(root))
        folder = root / ".sdlc" / "work" / "001-reopen-drafts"
        folder.mkdir()
        (folder / "intent.md").write_text(INTENT, encoding="utf-8")
        (root / "code.py").write_text("x = 1\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "work")
        calls = _gits(monkeypatch)
        code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert code == 0, out["problems"]
        probes = [c for c in calls if c[-1] == "refs/heads/main" and "--verify" in c]
        assert len(probes) == 1, probes
        assert len(calls) == PREFLIGHT_GITS, calls


    # The git processes `preflight` starts from a change's worktree in the case above (833).
    PREFLIGHT_GITS = 0


    '''
    assert anchor in s
    s=s.replace(anchor,add+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k asks_for_the_base_branch_once -p no:randomly 2>&1 | grep -E "assert|probes|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
            assert code == 0, out["problems"]
            probes = [c for c in calls if c[-1] == "refs/heads/main" and "--verify" in c]
    >       assert len(probes) == 1, probes
    E       assert 5 == 1
    1 failed, 94 deselected in 0.29s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_preflight.py -k asks_for_the_base_branch_once -p no:randomly 2>&1 | grep -E "^E " | head -3 | cut -c1-3000 | tr ')' '\n' | grep -v "^$" | head -80
Exit: 0
Stages: 1 0 0 0 0 0 0
Output:
    E       AssertionError: [('-C', '<tmp>/pytest-of-<user>/pytest-8840/test_preflight_from_...test-of-<user>/pytest-8840/test_preflight_from_a_worktree0/repo', 'rev-parse', '--verify', '
    ]
    E       assert 5 == 1
    E        +  where 5 = len([('-C', '<tmp>/pytest-of-<user>/pytest-8840/test_preflight_from_...test-of-<user>/pytest-8840/test_preflight_from_a_worktree0/repo', 'rev-parse', '--verify',
    ]

### Call 23

Command:
    cat > /tmp/833probe.py <<'EOF'
    import sys, subprocess, traceback, json
    sys.path.insert(0, "tests")
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", "scripts/sdlc.py"); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
    import tempfile, os
    t = Path(tempfile.mkdtemp()).resolve()
    def g(r,*a): subprocess.run(["git","-C",str(r),*a],check=True,capture_output=True)
    home=t/"repo"; (home/".sdlc"/"work").mkdir(parents=True)
    (home/"README.md").write_text("a\n")
    g(home,"init","-q","-b","main"); g(home,"add","-A"); g(home,"commit","-q","-m","init")
    root=home/".claude"/"worktrees"/"001-reopen-drafts"
    g(home,"worktree","add","-q","-b","001-reopen-drafts",str(root))
    f=root/".sdlc"/"work"/"001-reopen-drafts"; f.mkdir()
    f.joinpath("intent.md").write_text(open("tests/test_preflight.py").read().split('INTENT = """\\\n')[1].split('"""')[0])
    (root/"code.py").write_text("x\n"); g(root,"add","-A"); g(root,"commit","-q","-m","w")
    real=subprocess.run
    calls=[]
    def run(argv,*a,**k):
        if argv and argv[0]=="git":
            calls.append(argv[1:])
            if sys.argv[1:] and "--verify" in argv and argv[-1]=="refs/heads/main":
                print("PROBE", argv[2], "".join(traceback.format_stack(limit=6)[:-1]), file=sys.stderr)
        return real(argv,*a,**k)
    subprocess.run=run
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        s.cmd_preflight(root,"001")
    print(len(calls), file=sys.stderr)
    for c in calls: print(" ".join(c[2:])[:150], "@", Path(c[1]).name, file=sys.stderr)
    EOF
    uv run --group dev python /tmp/833probe.py x 2>&1 | grep -v "^    " | head -120
Exit: 0
Stages: 1 0 0
Output:
    Traceback (most recent call last):
      File "/tmp/833probe.py", line 14, in <module>
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py", line 1311, in mkdir
    FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/tmp6qe_y6k7/repo/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts'

### Call 24

Command:
    sed -i '' 's|(home/"README.md").write_text("a\\n")|(home/"README.md").write_text("a\\n"); (home/".sdlc"/"work"/"inbox.md").write_text("# Inbox\\n")|' /tmp/833probe.py && uv run --group dev python /tmp/833probe.py x 2>&1 | grep -v "^    " | head -150
Exit: 0
Stages: 0 0 0
Output:
    rev-parse --verify -q refs/heads/main @ repo
    rev-parse --verify -q refs/heads/main @ 001-reopen-drafts
    merge-base main HEAD @ 001-reopen-drafts
    -c core.quotePath=false diff --name-status -M eb78fc3eb71b1ee87570edf47e6c2820e88786bc @ 001-reopen-drafts
    -c core.quotePath=false ls-files --others --exclude-standard @ 001-reopen-drafts
    show refs/heads/main:.sdlc/config.toml @ repo
    rev-parse --path-format=absolute --git-common-dir @ repo
    show refs/heads/main:.sdlc/config.toml @ repo
    rev-parse --verify -q refs/heads/main @ repo
    show refs/heads/main:.sdlc/config.toml @ 001-reopen-drafts
    rev-parse --verify -q refs/heads/main @ 001-reopen-drafts
    rev-parse --verify -q main^{commit} @ repo
    show eb78fc3eb71b1ee87570edf47e6c2820e88786bc:.sdlc/config.toml @ repo
    rev-parse --verify -q eb78fc3eb71b1ee87570edf47e6c2820e88786bc @ repo
    show refs/heads/main:.sdlc/factory.toml @ repo
    show refs/heads/main:.sdlc/config.toml @ repo
    rev-parse --verify -q refs/heads/main @ repo
    rev-parse --show-toplevel @ 001-reopen-drafts
    <tmp>/tmpp1qnrbf4/repo/.claude/worktrees/001-reopen-drafts status --porcelain -z --untracked-files= @ -C
    rev-parse -q --verify refs/remotes/origin/main^{commit} @ repo

### Call 25

Command:
    python3 - <<'EOF'
    p='tests/test_preflight.py'
    s=open(p).read()
    old='''    (home / ".sdlc" / "work" / "inbox.md").write_text(NITS, encoding="utf-8")
        _git(home, "init", "-q", "-b", "main")
        _git(home, "add", "-A")
        _git(home, "commit", "-q", "-m", "init")
        root = home'''
    new='''    (home / ".sdlc" / "work" / "inbox.md").write_text(NITS, encoding="utf-8")
        (home / ".sdlc" / "config.toml").write_text("", encoding="utf-8")
        _git(home, "init", "-q", "-b", "main")
        _git(home, "add", "-A")
        _git(home, "commit", "-q", "-m", "init")
        root = home'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k asks_for_the_base_branch_once -p no:randomly 2>&1 | grep -E "^E  +assert|where [0-9]+ = len" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 2 == 1
    E        +  where 2 = len([('-C', '<tmp>/pytest-of-<user>/pytest-8843/test_preflight_from_...reflight_from_a_worktree0/repo/.claude/worktrees/001-reopen-drafts', 'rev-parse', '--verify',

### Call 26

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    cached per checkout, since `load_config` runs many times in one command; `unset` never is, as
        the branch can still be made. A `git.base` git would read as an option, or that isn't a branch
        name, is (None, `refused: <why>`), never the one detected, so a typo never quietly becomes
        `main` (618)."""
        if given:
            if why := _base_name_refusal(root, given):
                return None, f"{BASE_REFUSED}{why}"
            return given, "config"
        key = root.resolve()
        if key in _TRUNKS:'''
    new='''    cached per repo (`_trunk_key()`), since `load_config` runs many times in one command; `unset`
        never is, as the branch can still be made. A `git.base` git would read as an option, or that
        isn't a branch name, is (None, `refused: <why>`), never the one detected, so a typo never
        quietly becomes `main` (618)."""
        if given:
            if why := _base_name_refusal(root, given):
                return None, f"{BASE_REFUSED}{why}"
            return given, "config"
        key = _trunk_key(root)
        if key in _TRUNKS:'''
    assert old in s
    s=s.replace(old,new,1)
    old='''_TRUNKS: dict[Path, str] = {}
    '''
    new='''_TRUNKS: dict[Path, str] = {}


    def _trunk_key(root: Path) -> Path:
        """`_TRUNKS`' key for `root`: its main checkout when `_COMMON_DIRS` already holds its common
        dir and that dir is a `.git`, so every worktree of one repo shares one answer; else `root`
        itself. Two bare repos, or two submodules, can share a parent folder, so each keeps its own,
        and git is never started just to find the key (833)."""
        key = root.resolve()
        common = _COMMON_DIRS.get(key)
        return common.parent if common is not None and common.name == ".git" else key
    '''
    assert old in s
    s=s.replace(old,new,1)
    old='''    paths are absolute, the same from any checkout of the repo."""
        found: list[tuple[Path, str | None]] = []
        for line in (_git(root, "worktree", "list", "--porcelain") or "").splitlines():
            if line.startswith("worktree "):
                found.append((Path(line[len("worktree ") :]), None))
            elif line.startswith("branch refs/heads/") and found:
                found[-1] = (found[-1][0], line[len("branch refs/heads/") :])
        return found'''
    new='''    paths are absolute, the same from any checkout of the repo. When the first, the main checkout,
        holds a `.git` directory, that is the common dir of every listed path that has none recorded
        in `_COMMON_DIRS`, so `git_common_dir()` needn't ask git for it (833)."""
        found: list[tuple[Path, str | None]] = []
        for line in (_git(root, "worktree", "list", "--porcelain") or "").splitlines():
            if line.startswith("worktree "):
                found.append((Path(line[len("worktree ") :]), None))
            elif line.startswith("branch refs/heads/") and found:
                found[-1] = (found[-1][0], line[len("branch refs/heads/") :])
        common = found[0][0] / ".git" if found else None
        if common is not None and common.is_dir():
            for path, _ in found:
                if path.is_dir():
                    _COMMON_DIRS.setdefault(path.resolve(), common)
        return found'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k asks_for_the_base_branch_once -p no:randomly 2>&1 | grep -E "^E  +assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 15 == 0
    1 failed, 94 deselected in 0.35s

### Call 27

Command:
    sed -i '' 's/^PREFLIGHT_GITS = 0$/PREFLIGHT_GITS = 15/' tests/test_preflight.py && uv run --group dev pytest -q tests/test_preflight.py -p no:randomly -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .......................                                                  [100%]
    95 passed in 2.61s

### Call 28

Command:
    grep -ln "_resolve_trunk\|base_source" tests/*.py; grep -n "_resolve_trunk\|def test.*detect" tests/test_config_resolution.py | head; sed -n 1,40p tests/test_config_resolution.py | grep -n "import\|^sdlc\|^def _git"
Exit: 0
Stages: 0 0
Output:
    tests/test_adoption.py
    tests/test_config_resolution.py
    tests/test_retro.py
    589:def test_the_configured_base_wins_over_one_detected(tmp_path: Path, capsys):
    650:        assert sdlc._resolve_trunk(root, "trunk") == ("trunk", "config")
    8:from __future__ import annotations
    10:import importlib.util
    11:import json
    12:import subprocess
    13:from pathlib import Path
    15:import pytest
    21:    spec = importlib.util.spec_from_file_location(
    24:    mod = importlib.util.module_from_spec(spec)
    29:sdlc = _load()

### Call 29

Command:
    sed -n 29,80p tests/test_config_resolution.py; sed -n 560,660p tests/test_config_resolution.py
Exit: 0
Output:
        real = sdlc._git

        def counted(where, *args):
            calls.append(args)
            return real(where, *args)

        monkeypatch.setattr(sdlc, "_git", counted)
        monkeypatch.setattr(sdlc, "_BASE_NAMES", {})
        for _ in range(3):
            assert sdlc._resolve_trunk(root, "trunk") == ("trunk", "config")
        assert [a for a in calls if a[0] == "check-ref-format"] == [
            ("check-ref-format", "--branch", "trunk")
        ]


    def test_a_base_that_isnt_a_string_is_a_warning(tmp_path: Path, capsys):
        root = _repo_on(tmp_path, "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text("[git]\nbase = 1\n", encoding="utf-8")
        _, out = _config(root, capsys)

### Call 30

Command:
    grep -n "def _repo_on" -A12 tests/test_config_resolution.py; grep -n "^def _git" -A8 tests/test_config_resolution.py; grep -c "" tests/test_config_resolution.py
Exit: 0
Output:
    534-    _git(root, "commit", "-q", "--allow-empty", "-m", "init")
    535-    return root
    536-
    537-
    538-def _with_origin(tmp_path: Path, branch: str) -> Path:
    539-    """A clone of a repo whose only branch is `branch`, so `origin/HEAD` names it."""
    540-    _repo_on(tmp_path / "upstream", branch)
    541-    _git(tmp_path, "clone", "-q", str(tmp_path / "upstream"), str(tmp_path / "repo"))
    542-    return tmp_path / "repo"
    543-
    522:def _git(root: Path, *args: str) -> str:
    523-    return subprocess.run(
    524-        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
    525-        capture_output=True,
    526-        text=True,
    527-        check=True,
    528-    ).stdout.strip()
    529-
    530-
    767

### Call 31

Command:
    python3 - <<'EOF'
    p='tests/test_config_resolution.py'
    s=open(p).read()
    anchor='''def test_a_base_that_isnt_a_string_is_a_warning('''
    add='''def _counted(monkeypatch) -> list[tuple[str, ...]]:
        """Every git call `sdlc._git()` makes from now on, as its args, each still run."""
        calls: list[tuple[str, ...]] = []
        real = sdlc._git

        def counted(where, *args):
            calls.append(args)
            return real(where, *args)

        monkeypatch.setattr(sdlc, "_git", counted)
        return calls


    def _detections(calls: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
        return [a for a in calls if a[:3] == ("rev-parse", "--verify", "-q")]


    def _worktrees(tmp_path: Path) -> tuple[Path, Path, Path]:
        """A repo on `main` and two worktrees of it, each on a change's branch."""
        home = _repo_on(tmp_path / "repo", "main")
        trees = []
        for name in ("001-reopen-drafts", "002-draft-titles"):
            tree = tmp_path / "trees" / name
            _git(home, "worktree", "add", "-q", "-b", name, str(tree))
            trees.append(tree)
        return home, trees[0], trees[1]


    def test_worktrees_of_one_repo_ask_for_the_base_once(tmp_path: Path, monkeypatch):
        """833: once one `worktree list` has been read, every checkout of the repo shares one detected
        base branch, and its common dir is known with no git call of its own."""
        home, one, two = _worktrees(tmp_path)
        sdlc._checkouts(one)
        calls = _counted(monkeypatch)
        for tree in (home, one, two):
            assert sdlc._resolve_trunk(tree, None) == ("main", "detected")
            assert sdlc.main_root(tree) == home.resolve()
        assert _detections(calls) == [("rev-parse", "--verify", "-q", "refs/heads/main")], calls
        assert not [a for a in calls if "--git-common-dir" in a], calls


    def test_a_worktree_naming_its_own_base_keeps_it(tmp_path: Path, capsys):
        """833: the shared answer is only the detected one: a worktree whose own config names a base,
        or its own `docs.product`, keeps it."""
        home, one, two = _worktrees(tmp_path)
        _git(home, "branch", "trunk")
        (one / ".sdlc").mkdir()
        (one / ".sdlc" / "config.toml").write_text(
            '[git]\\nbase = "trunk"\\n\\n[docs]\\nproduct = "OTHER.md"\\n', encoding="utf-8"
        )
        sdlc._checkouts(home)
        assert sdlc.load_config(home)[0]["git"]["base"] == "main"
        cfg = sdlc.load_config(one)[0]
        assert (cfg["git"]["base"], cfg["git"]["base_source"]) == ("trunk", "config")
        assert cfg["docs"]["product"] == "OTHER.md"
        assert sdlc.load_config(two)[0]["git"]["base"] == "main"


    def test_a_base_made_during_the_command_is_found(tmp_path: Path):
        """833: `unset` is never kept for the repo, so a base branch made after one checkout found
        none is found from the next."""
        home = _repo_on(tmp_path / "repo", "master")
        tree = tmp_path / "tree"
        _git(home, "worktree", "add", "-q", "-b", "001-reopen-drafts", str(tree))
        sdlc._checkouts(home)
        assert sdlc._resolve_trunk(tree, None) == (None, "unset")
        _git(home, "branch", "main")
        assert sdlc._resolve_trunk(home, None) == ("main", "detected")


    def test_two_submodules_in_one_folder_never_share_a_base(tmp_path: Path):
        """833: a submodule's common dir sits in its superproject's `.git/modules/`, beside its
        siblings', so each keeps its own answer."""
        _repo_on(tmp_path / "up-main", "main")
        _with_origin(tmp_path / "t", "trunk")
        ups = {"one": tmp_path / "up-main", "two": tmp_path / "t" / "upstream"}
        sup = _repo_on(tmp_path / "super", "main")
        for name, up in ups.items():
            _git(sup, "-c", "protocol.file.allow=always", "submodule", "add", "-q", str(up), name)
        subs = [sup / name for name in ups]
        for sub in subs:
            assert sdlc.git_common_dir(sub).name != ".git"
        assert sdlc._resolve_trunk(subs[0], None) == ("main", "detected")
        assert sdlc._resolve_trunk(subs[1], None) == ("trunk", "detected")


    def test_two_bare_repos_in_one_folder_never_share_a_base(tmp_path: Path):
        """833: a bare repo is its own common dir, so two in one folder keep their own answers."""
        up = _repo_on(tmp_path / "up", "main")
        _git(up, "branch", "-m", "main", "master")
        bare_main = tmp_path / "bare" / "a.git"
        bare_master = tmp_path / "bare" / "b.git"
        _git(tmp_path, "clone", "-q", "--bare", str(_repo_on(tmp_path / "up2", "main")), str(bare_main))
        _git(tmp_path, "clone", "-q", "--bare", str(up), str(bare_master))
        for bare in (bare_main, bare_master):
            assert sdlc.git_common_dir(bare) == bare.resolve()
        assert sdlc._resolve_trunk(bare_main, None) == ("main", "detected")
        assert sdlc._resolve_trunk(bare_master, None) == (None, "unset")


    '''
    assert anchor in s
    s=s.replace(anchor,add+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format -q tests/test_config_resolution.py; uv run --group dev pytest -q tests/test_config_resolution.py -k "833 or share or once or own_base or during" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ......                                                                   [100%]
    6 passed, 66 deselected in 0.67s
    [This command modified 1 file you've previously read: tests/test_config_resolution.py. Call Read before editing.]

### Call 32

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py tests/test_preflight.py -k "ask_for_the_base_once or asks_for_the_base_branch_once" -p no:randomly 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert [('rev-parse'.../heads/main')] == [('rev-parse'.../heads/main')]
    E       assert 2 == 1
    FAILED tests/test_config_resolution.py::test_worktrees_of_one_repo_ask_for_the_base_once
    FAILED tests/test_preflight.py::test_preflight_from_a_worktree_asks_for_the_base_branch_once
    2 failed, 165 deselected in 0.64s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "never_share" -p no:randomly 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_config_resolution.py::test_two_submodules_in_one_folder_never_share_a_base
    FAILED tests/test_config_resolution.py::test_two_bare_repos_in_one_folder_never_share_a_base
    2 failed, 70 deselected in 0.57s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "never_share" -p no:randomly 2>&1 | grep -E "^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('main', 'detected') == ('trunk', 'detected')
    E
    E         At index 0 diff: 'main' != 'trunk'
    E         Use -v to get more diff
    E       AssertionError: assert ('main', 'detected') == (None, 'unset')
    E
    E         At index 0 diff: 'main' != None
    E         Use -v to get more diff

### Call 35

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py tests/test_preflight.py -k "ask_for_the_base_once or asks_for_the_base_branch_once" -p no:randomly 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert [('rev-parse'.../heads/main')] == [('rev-parse'.../heads/main')]
    E       assert 17 == 15
    FAILED tests/test_config_resolution.py::test_worktrees_of_one_repo_ask_for_the_base_once
    FAILED tests/test_preflight.py::test_preflight_from_a_worktree_asks_for_the_base_branch_once
    2 failed, 165 deselected in 0.47s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_retro.py -k no_base_branch -p no:randomly 2>&1 | grep -E "^E  +TypeError|passed|failed" | sort | uniq -c | head
Exit: 0
Stages: 1 0 0 0 0
Output:
       1 6 failed, 5 passed, 489 deselected in 6.34s
       6 E       TypeError: expected str, bytes or os.PathLike object, not NoneType

### Call 37

Command:
    grep -n 'if text is None and _git(home, "rev-parse"' scripts/sdlc.py
Exit: 0
Output:
    15433:    if text is None and _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:

### Call 38

Command:
    uv run --group dev pytest -q tests/test_preflight.py -k "one_show" -p no:randomly 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 1 == 2
    FAILED tests/test_preflight.py::test_the_base_branch_s_docs_lists_are_read_in_one_show[[docs]\ncontext = ["GUIDE.md"]\nreviewed = ["site/**"]\n-lists0-1]
    FAILED tests/test_preflight.py::test_the_base_branch_s_docs_lists_are_read_in_one_show[None-None-2]
    FAILED tests/test_preflight.py::test_the_base_branch_s_docs_lists_are_read_in_one_show[[docs\n-None-1]
    3 failed, 92 deselected in 0.38s

### Call 39

Command:
    grep -n "_BASE_CONFIGS\|backend.*as it is now\|def test.*register.*backend\|def _repo\|^board =\|^sdlc =\|def _load" tests/test_board.py | head; grep -n "\"base\"\|trunk" scripts/board.py | head -20
Exit: 0
Stages: 0 0
Output:
    202:    trunk = cfg["git"]["base"]
    205:    history = typical_times(home, trunk)
    216:    factory_text = sdlc._base_factory_text(home, trunk)
    217:    deadline = functools.cache(lambda: sdlc._park_deadline_at(home, trunk, factory_text))
    220:        _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
    233:        "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
    237:        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk, factory_text),
    239:        "instructions": sdlc.instructions(home, trunk, _open_names(changes))[0],
    598:    trunk: str | None,
    634:    touched = read("its history", lambda: sdlc.last_touched(root, rec, trunk, statuses), None)
    648:        "behind": read("the base branch", lambda: sdlc.behind_trunk(home, name, trunk), None),
    660:        "its branch", lambda: sdlc.put_back(home, name, trunk), False
    687:            lambda: sdlc.hand_gate(folder, home, trunk),
    725:                     folder, deadline() if deadline else sdlc._park_deadline_at(home, trunk)
    741:                "plan.md", lambda: _plan_hint(entry, folder, home, trunk), None
    773:    entry["seen"] = read("its progress", lambda: sdlc.seen_stage(entry, folder, home, trunk), None)
    1003:def _plan_hint(entry: dict, folder: Path, home: Path, trunk: str | None) -> dict | None:
    1012:    paths = set(sdlc.touched_paths(entry, folder, home, trunk))
    1337:def typical_times(home: Path, trunk: str | None) -> dict:
    1344:    if not trunk:

### Call 40

Command:
    grep -n "board.state(" tests/test_board.py | head -5; grep -n "^def _git\|^def _repo\|^def _home" -A10 tests/test_board.py | head -40
Exit: 0
Stages: 0 0
Output:
    138:    return {c["change"]: c for c in board.state(root)["changes"]}
    836:    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    1526:    board.state(repo)
    1527:    board.state(repo)
    1530:    board.state(repo)
    72:def _git(root: Path, *args: str) -> str:
    73-    out = subprocess.run(
    74-        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    75-    )
    76-    return out.stdout.strip()
    77-
    78-
    79-def _write(path: Path, text: str) -> None:
    80-    path.parent.mkdir(parents=True, exist_ok=True)
    81-    path.write_text(text, encoding="utf-8", newline="\n")
    82-

### Call 41

Command:
    sed -n 1505,1545p tests/test_board.py
Exit: 0
Output:
        board.state(repo)
        board.state(repo)
        assert len(walks) == 1, walks
        _closed(repo, "043-draft-d", 2, [_row("builder", 600)])
        board.state(repo)
        assert len(walks) == 2
        assert board.typical_times(repo, "main")["build/2"]["samples"] == 4


    PLAN = """\
    # 050 — plan

    ## Files to change

    - `src/tags.py`: the tags.
    - `docs/tags.md` (new): what they are.
    - src/other.py: untouched yet, its width read from
      `progress.fraction` on a wrapped line, which names nothing.
    - tests/: a test each.
    - `<Path + one line on what happens to it.>`

### Call 42

Command:
    grep -n "^def repo" -B2 -A15 tests/test_board.py
Exit: 0
Output:
    93-
    94-@pytest.fixture
    95:def repo(tmp_path: Path) -> Path:
    96-    """A repo on `main` with four open changes and a shipped one: a Tier 1 and a Tier 2 built by
    97-    hand, a factory run ready to ship, and a factory run with a reply that isn't a review."""
    98-    root = tmp_path / "repo"
    99-    root.mkdir()
    100-    _write(root / "README.md", "a repo\n")
    101-    _git(root, "init", "-q", "-b", "main")
    102-    _git(root, "add", "-A")
    103-    _git(root, "commit", "-q", "-m", "init")
    104-
    105-    one = _change(root, "001-reopen-drafts", 1, "plan", "Reopen drafts")
    106-    _write(one / "notes.md", "# Notes\n\n- [ ] say why a draft closes\n")
    107-
    108-    two = _change(root, "002-draft-history", 2, "design", "Draft history", "[1]")
    109-    _write(two / "spec.md", "# 002 — spec\n\n<Numbered requirements.>\n<Design.>\n<Contracts.>\n")
    110-    _write(two / "checks.md", "# Checks\n\n## lists drafts\n\n```sh\ntrue\n```\n")

### Call 43

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    anchor='''PLAN = """\\
    # 050 — plan
    '''
    add='''def test_the_board_reads_a_renamed_base_without_a_restart(tmp_path: Path) -> None:
        """833: each reading detects the base branch afresh, as it reads the base's config afresh, so
        a base renamed while the board runs is the one the next reading names."""
        up = tmp_path / "up"
        up.mkdir()
        _git(up, "init", "-q", "-b", "trunk")
        _git(up, "commit", "-q", "--allow-empty", "-m", "init")
        root = tmp_path / "repo"
        _git(tmp_path, "clone", "-q", str(up), str(root))
        _git(root, "branch", "main")
        assert board.state(root)["trunk"] == "main"
        _git(root, "branch", "-D", "main")
        assert board.state(root)["trunk"] == "trunk"


    '''
    assert anchor in s
    s=s.replace(anchor,add+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k renamed_base -p no:randomly 2>&1 | grep -E "^E  +|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'main' == 'trunk'
    E
    E         - trunk
    E         + main
    1 failed, 786 deselected in 1.10s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_board.py -k "renamed_base or history_is_read_once" -p no:randomly 2>&1 | tail -1; uv run --group dev pytest -q -n 8 tests/test_board.py tests/test_config_resolution.py tests/test_preflight.py tests/test_retro.py tests/test_git_reads.py tests/test_modules.py tests/test_checkout.py tests/test_readiness.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    2 passed, 785 deselected in 0.77s
    ........................................................................ [ 97%]
    .................................................                        [100%]
    1834 passed, 87 skipped in 64.29s (0:01:04)

### Call 45

Command:
    echo "cpus=$SDLC_CPUS"; git grep -n "_TRUNKS\|cached per checkout\|per checkout\|_BASE_CONFIGS" -- README.md docs plugins/factory/README.md AGENTS.md | head; git diff --stat
Exit: 0
Output:
    cpus=1
     scripts/board.py                |   5 +-
     scripts/retro.py                |   4 +-
     scripts/sdlc.py                 |  36 +++++++++++----
     tests/test_board.py             |  15 ++++++
     tests/test_config_resolution.py | 100 ++++++++++++++++++++++++++++++++++++++++
     tests/test_preflight.py         |  85 ++++++++++++++++++++++++++++++++++
     tests/test_retro.py             |  31 +++++++++++++
     7 files changed, 264 insertions(+), 12 deletions(-)

### Call 46

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -2 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 833 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    All checks passed!

    1 file would be reformatted, 265 files already formatted
      UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
    ##[endgroup]
    unformatted: File would be reformatted
       --> scripts/sdlc.py:940:1
        |
    939 |
    940 +
    941 | BASE_REFUSED = "refused: "
        |

    1 file would be reformatted, 556 files already formatted
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (3): pytest, gate (1): ruff format --check): run 53160666502

### Call 47

Command:
    uv run --group dev ruff format -q scripts/sdlc.py && uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: drop the argument:
    E         test_config_resolution.py: test_a_worktree_naming_its_own_base_keeps_it: capsys
    E       assert ['test_config...s_it: capsys'] == []
    E
    E         Left contains one more item: 'test_config_resolution.py: test_a_worktree_naming_its_own_base_keeps_it: capsys'
    E         Use -v to get more diff
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 48

Command:
    grep -n "def test_a_worktree_naming_its_own_base_keeps_it" tests/test_config_resolution.py
Exit: 0
Output:
    697:def test_a_worktree_naming_its_own_base_keeps_it(tmp_path: Path, capsys):

### Call 49

Command:
    uv run --group dev ruff format --check scripts tests | tail -1 && uv run --group dev pytest -q tests/test_suite_shape.py tests/test_config_resolution.py -k "fixture_it_never_uses or own_base" 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 833 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    266 files already formatted
    2 passed, 76 deselected in 1.62s
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 50

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 833 2>&1 | grep -E "passed|failed|green|red|already" | head -8; git status --short
Exit: 0
Output:
    833-base-branch-missing-or-asked-twice: this code already passed an earlier check (2027-01-01T15:56:32Z), which the round's snapshot takes as its gate; nothing ran
     M scripts/board.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_config_resolution.py
     M tests/test_preflight.py
     M tests/test_retro.py
    ?? .sdlc/work/

