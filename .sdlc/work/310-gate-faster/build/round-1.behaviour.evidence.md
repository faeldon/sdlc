# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6ad6c65b-c702-401d-bef6-bf24e818ff2e
Task: review

### Call 1

Command:
    ls -R .sdlc/work/310-gate-faster && git log --oneline -5 && git status --short && git diff --stat $(git merge-base HEAD main)
Exit: 0
Output:
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/310-gate-faster/
     .sdlc/evidence.py                  |   4 +-
     plugins/factory/scripts/factory.py | 107 ++++++++++++--
     plugins/factory/scripts/landing.py |  49 ++++---
     tests/factory_helpers.py           |  16 +++
     tests/test_archive.py              |  10 +-
     tests/test_metrics.py              |   6 +-
     tests/test_modules.py              |   1 +
     tests/test_readiness.py            |  16 ++-
     tests/test_records_ledger.py       |   6 +-
     tests/test_retro.py                |  14 +-
     tests/test_setup_lifecycle.py      |  14 +-
     tests/test_train.py                | 280 +++++++++++++++++++++++++++++--------
     tests/test_windows.py              |  10 +-
     13 files changed, 407 insertions(+), 126 deletions(-)

### Call 2

Command:
    git diff -- plugins/ .sdlc/evidence.py
Exit: 0
Output:
    +    if begin or eject or stop or run or cancel:
    +        return _train_command(root, begin, by, eject, stop, run, cancel, fix, impacts)
    +    with factory.git_memo():
    +        return _train_command(root)
    +
    +
    +def _train_command(
    +    root: Path,
    +    begin: list[str] | None = None,
    +    by: str | None = None,
    +    eject: str | None = None,
    +    stop: bool = False,
    +    run: bool = False,
    +    cancel: bool = False,
    +    fix: list[str] | None = None,
    +    impacts: list[str] | None = None,
    +) -> int:
         trees = factory.worktrees(root)
         main = trees[0][0] if trees else root
         cfg, _ = factory.load_config(main)

### Call 3

Command:
    git diff -- tests/factory_helpers.py tests/test_train.py
Exit: 0
Output:
    +    assert new == _git(root, "rev-parse", "main")
    +
    +
    +@pytest.mark.portable
    +def test_the_memo_keeps_git_z_unstripped(tmp_path, monkeypatch) -> None:
    +    """310 R6, 246: `_git()` and `_git_z()` are kept under keys of their own, so a listing whose
    +    first path starts with a space keeps it, read through `_git_z()` after `_git()` asked the
    +    same, and again from the memo."""
    +    root = _plain_repo(tmp_path)
    +    old = _git(root, "rev-parse", "HEAD")
    +    (root / " lead.txt").write_text("x\n", encoding="utf-8")
    +    _git(root, "add", "-A")
    +    _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "lead")
    +    args = ("diff", "--name-only", "-z", old, "HEAD")
    +    calls = git_calls(monkeypatch)
    +    with factory.git_memo():
    +        assert factory._git(root, *args) == "lead.txt\0", "`_git()` strips, as ever"
    +        assert factory._git_z(root, *args) == [" lead.txt"]
    +        assert factory._git_z(root, *args) == [" lead.txt"]
    +    assert len(calls) == 2, f"one call a kind, the second `_git_z()` the memo's: {calls}"

### Call 4

Command:
    grep -nE "^def (_three|_shipped|_ready|drive_train|_train|_host|_two)\b|^from|^import|spec_from|^def drive_train" -A6 tests/test_train.py | head -150; grep -nE "^def drive_train|^def factory_repo|^def _?load|spec_from_file|^def repo|^def sandbox|@pytest.fixture" -A4 tests/factory_helpers.py tests/conftest.py | head -100; uptime
Exit: 0
Output:
    tests/conftest.py-37-    gives no reading, and `SDLC_NO_MEMORY_READING=1` (the scripts' `NO_MEMORY_READING`) turns it off
    --
    tests/conftest.py:227:@pytest.fixture
    tests/conftest.py-228-def gh(tmp_path: Path, monkeypatch):
    tests/conftest.py-229-    """The fake gh on PATH; returns a reader for its state."""
    tests/conftest.py-230-    bin_dir = tmp_path / "bin"
    tests/conftest.py-231-    bin_dir.mkdir()
    --
    tests/conftest.py:292:@pytest.fixture
    tests/conftest.py-293-def claude(tmp_path: Path, monkeypatch):
    tests/conftest.py-294-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    tests/conftest.py-295-    bin_dir = tmp_path / "claude-bin"
    tests/conftest.py-296-    bin_dir.mkdir()
    tests/factory_helpers.py:19:def _load(name: str, path: Path):
    tests/factory_helpers.py:20:    spec = importlib.util.spec_from_file_location(name, path)
    tests/factory_helpers.py-21-    mod = importlib.util.module_from_spec(spec)
    tests/factory_helpers.py-22-    spec.loader.exec_module(mod)
    tests/factory_helpers.py-23-    return mod
    tests/factory_helpers.py-24-
    10:50  up 15 days, 22:42, 2 users, load averages: 85.81 102.71 101.05

### Call 5

Command:
    grep -nE "^def (_begin|_run|_repo|_loop|_plain_repo|_state_file)\b" -A25 tests/test_train.py; sed -n 14,60p tests/conftest.py; grep -n "def drive_train" -A60 tests/train_driver.py; grep -n "sdlc_path()" -n plugins/factory/scripts/factory.py | head -2; grep -n "^def sdlc_path" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    8221-            if found.get("version") != mine:
    8222-                return None, (
    8223-                    f"sdlc at {root} is version {found.get('version')}, this factory {mine}: "
    8224-                    "update both to one version"
    8225-                )
    8226-            return root / "scripts" / "sdlc.py", None
    8227-    return None, f"no sdlc {mine} beside this factory: install sdlc, which the factory depends on"
    8228-
    8229-
    8230-def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False) -> tuple[int, dict | None, str]:
    8231-    """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
    8232-    JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
    8233-    `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
    8234-    so this version answers it too."""
    8235-    path, why = sdlc_path()
    8236-    if path is None:
    8237-        return 1, None, why or ""
    8238-    _git_forget()  # what it runs may move a ref the open memo kept (310)
    8239-    uv = shutil.which("uv")
    8240-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]

### Call 6

Command:
    mkdir -p /tmp/310-behaviour/base /tmp/310-behaviour/host && git archive -o /tmp/310-behaviour/base.tar "$(git merge-base main HEAD)" && tar -xf /tmp/310-behaviour/base.tar -C /tmp/310-behaviour/base && cat > /tmp/310-behaviour/e2e.py <<'EOF'
    """Drive a train of three; at every step read it with the base's factory.py and this change's."""
    import io, json, os, subprocess, sys, collections
    from pathlib import Path

    WT = Path(sys.argv[1]).resolve()
    S = Path("/tmp/310-behaviour")
    CHECK = sys.argv[2]
    HOST = S / "host" / sys.argv[3]
    HOST.mkdir(parents=True)
    os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t",
                      GIT_COMMITTER_EMAIL="t@t", SDLC_NO_MEMORY_READING="1")
    sys.path.insert(0, str(WT / "tests"))
    import pytest
    import test_train as t
    from train_driver import drive_train, fake_claude

    out_real = sys.__stdout__

    class Cap:
        def __init__(self):
            sys.stdout, sys.stderr = io.StringIO(), io.StringIO()
        def readouterr(self):
            r = collections.namedtuple("R", "out err")(sys.stdout.getvalue(), sys.stderr.getvalue())
            sys.stdout, sys.stderr = io.StringIO(), io.StringIO()
            return r

    def say(*a):
        print(*a, file=out_real, flush=True)

    cap = Cap()
    root, trees = t._three(HOST, check=CHECK)
    t._begin(root, cap)
    real = t.factory.landing.cmd_train
    state = t._state_file(root)
    files = [state] + [t._folder(x) / t.factory.LAND_STEP for x in trees]

    def snap():
        return {p: p.read_bytes() if p.exists() else None for p in files if p.parent.exists()}

    def put(k):
        for p, d in k.items():
            if d is None:
                p.unlink(missing_ok=True)
            elif p.parent.exists():
                p.write_bytes(d)

    def run_script(code, trace=True):
        env = dict(os.environ)
        if trace:
            env["GIT_TRACE"] = "1"
        return subprocess.run(["uv", "run", "--quiet", "--script",
                               str(code / "plugins/factory/scripts/factory.py"), "train"],
                              cwd=root, env=env, capture_output=True, encoding="utf-8")

    totals = collections.Counter()
    mismatch = []

    def reading(r, **kw):
        if kw:
            return real(r, **kw)
        k = snap()
        res = {}
        for name, code in (("base", S / "base"), ("new", WT)):
            p = run_script(code)
            lines = [l.split("trace: built-in: ", 1)[1] for l in p.stderr.splitlines()
                     if "trace: built-in: git" in l]
            res[name] = (p.returncode, json.loads(p.stdout), lines)
            put(k)
        (bc, bj, bl), (nc, nj, nl) = res["base"], res["new"]
        gp = lambda ls: sum("rev-parse" in l and "--git-path" in l for l in ls)
        say(f"next={nj.get('next')} exit base={bc} new={nc} same_json={bj == nj} "
            f"git base={len(bl)} new={len(nl)} git-path base={gp(bl)} new={gp(nl)}")
        totals["base"] += len(bl)
        totals["new"] += len(nl)
        if bj != nj or bc != nc:
            mismatch.append((bj, nj))
        return real(r)

    mp = pytest.MonkeyPatch()
    mp.setattr(t.factory.landing, "cmd_train", reading)
    readings = drive_train(t.factory, root, cap)
    last = readings[-1]
    say("final next:", last.get("next"), "landed:", last.get("landed"),
        "ejected:", [(e["change"], e.get("cause")) for e in last.get("ejected") or []])
    say("totals", dict(totals), "mismatches", len(mismatch))
    for m in mismatch[:3]:
        say("BASE", json.dumps(m[0])[:1500])
        say("NEW ", json.dumps(m[1])[:1500])
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/310-behaviour/e2e.py "$PWD" 'test ! -f bb.txt' eject
Exit: 0
Output:
    next=commit exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=commit exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=commit exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=stack exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=stack exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=gate exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=gate exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=gate exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=eject exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=stack exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=gate exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=review exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=close exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=close exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    next=done exit base=0 new=0 same_json=True git base=0 new=0 git-path base=0 new=0
    final next: done landed: ['001-aa', '003-cc'] ejected: [('002-bb', 'gate')]
    totals {'base': 0, 'new': 0} mismatches 0

### Call 7

Command:
    cat > /tmp/310-behaviour/trace.py <<'EOF'
    """e2e.py with GIT_TRACE sent to a file: the factory captures git's own stderr."""
    from pathlib import Path
    src = Path("/tmp/310-behaviour/e2e.py").read_text()
    src = src.replace('env["GIT_TRACE"] = "1"',
                      'log = S / "trace.log"\n        log.unlink(missing_ok=True)\n        env["GIT_TRACE"] = str(log)')
    src = src.replace('p.stderr.splitlines()', '(S / "trace.log").read_text(errors="replace").splitlines()')
    Path("/tmp/310-behaviour/e2e_trace.py").write_text(src)
    EOF
    python3 -I /tmp/310-behaviour/trace.py && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/310-behaviour/e2e_trace.py "$PWD" 'test ! -f bb.txt' traced
Exit: 0
Output:
    next=commit exit base=0 new=0 same_json=True git base=89 new=56 git-path base=4 new=4
    next=commit exit base=0 new=0 same_json=True git base=93 new=60 git-path base=4 new=4
    next=commit exit base=0 new=0 same_json=True git base=96 new=63 git-path base=4 new=4
    next=stack exit base=0 new=0 same_json=True git base=54 new=29 git-path base=6 new=6
    next=stack exit base=0 new=0 same_json=True git base=41 new=25 git-path base=6 new=6
    next=gate exit base=0 new=0 same_json=True git base=43 new=25 git-path base=6 new=6
    next=gate exit base=0 new=0 same_json=True git base=74 new=31 git-path base=10 new=6
    next=gate exit base=0 new=0 same_json=True git base=60 new=29 git-path base=8 new=6
    next=eject exit base=0 new=0 same_json=True git base=46 new=28 git-path base=6 new=6
    next=stack exit base=0 new=0 same_json=True git base=35 new=20 git-path base=4 new=4
    next=gate exit base=0 new=0 same_json=True git base=38 new=21 git-path base=4 new=4
    next=review exit base=0 new=0 same_json=True git base=54 new=29 git-path base=4 new=4
    next=close exit base=0 new=0 same_json=True git base=74 new=31 git-path base=6 new=4
    next=close exit base=0 new=0 same_json=True git base=51 new=23 git-path base=2 new=2
    next=done exit base=0 new=0 same_json=True git base=22 new=8 git-path base=0 new=0
    final next: done landed: ['001-aa', '003-cc'] ejected: [('002-bb', 'gate')]
    totals {'base': 870, 'new': 478} mismatches 0

### Call 8

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "git or memo"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...................                                                      [100%]
    19 passed, 213 deselected in 80.36s (0:01:20)

### Call 9

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -m portable -k memo
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed, 5104 deselected in 4.91s

### Call 10

Command:
    uptime; PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=6 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop; uptime
Exit: 0
Output:
    10:55  up 15 days, 22:46, 2 users, load averages: 124.41 106.01 102.72
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    ============================= slowest 6 durations ==============================
    34.30s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    24.05s call     tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    23.04s call     tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes
    19.22s call     tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    13.14s call     tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    12.82s call     tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    6 passed in 146.24s (0:02:26)
    10:57  up 15 days, 22:49, 2 users, load averages: 89.90 100.11 100.90

### Call 11

Command:
    cd /tmp/310-behaviour/base && git init -q && uptime && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=6 tests/test_train.py::test_an_ejection_is_recorded_and_amended_in tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop; uptime
Exit: 0
Output:
    10:57  up 15 days, 22:49, 2 users, load averages: 90.15 99.99 100.85
    ......                                                                   [100%]
    ============================= slowest 6 durations ==============================
    83.63s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    67.57s call     tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    65.69s call     tests/test_train.py::test_an_ejection_is_recorded_and_amended_in
    49.68s call     tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes
    44.55s call     tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    43.85s call     tests/test_train.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    6 passed in 358.10s (0:05:58)
    11:03  up 15 days, 22:55, 2 users, load averages: 130.78 100.09 98.22
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/310-gate-faster

### Call 12

Command:
    git diff -- tests/test_archive.py tests/test_metrics.py tests/test_readiness.py tests/test_records_ledger.py tests/test_retro.py tests/test_setup_lifecycle.py tests/test_windows.py tests/test_modules.py
Exit: 0
Output:
         REPO / ".sdlc" / "comment-health.py",
    +    REPO / ".sdlc" / "evidence.py",
     ]
     GIT_ID = {
         "GIT_AUTHOR_NAME": "t",
    @@ -338,11 +340,13 @@ def test_an_unencoded_read_in_a_portable_test_is_caught() -> None:


     def test_every_script_is_a_windows_script() -> None:
    -    """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
    -    rules, so a module split out later fails here until it is listed."""
    +    """299: every Python script the plugin runs, core's and the factory's, and this repo's own
    +    the retrospective runs (`.sdlc/*.py`, 310), is held to the Windows rules, so a module split
    +    out later fails here until it is listed."""
         found = {
             *(REPO / "scripts").rglob("*.py"),
             *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
    +        *(REPO / ".sdlc").glob("*.py"),
         }
         assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))

### Call 13

Command:
    grep -rnE "test_a_host_still_setting_target_stops_is_told_it_is_unread|test_check_strict_ignores_drift" AGENTS.md .sdlc/REVIEW.md docs plugins/factory/README.md tests; git status --short
Exit: 0
Output:
     M .sdlc/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/factory_helpers.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_readiness.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/310-gate-faster/

### Call 14

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/310-behaviour/e2e_trace.py "$PWD" 'test ! -f bb.txt' cited
Exit: 0
Output:
    next=commit exit base=0 new=0 same_json=True git base=89 new=56 git-path base=4 new=4
    next=commit exit base=0 new=0 same_json=True git base=93 new=60 git-path base=4 new=4
    next=commit exit base=0 new=0 same_json=True git base=96 new=63 git-path base=4 new=4
    next=stack exit base=0 new=0 same_json=True git base=54 new=29 git-path base=6 new=6
    next=stack exit base=0 new=0 same_json=True git base=41 new=25 git-path base=6 new=6
    next=gate exit base=0 new=0 same_json=True git base=43 new=25 git-path base=6 new=6
    next=gate exit base=0 new=0 same_json=True git base=74 new=31 git-path base=10 new=6
    next=gate exit base=0 new=0 same_json=True git base=60 new=29 git-path base=8 new=6
    next=eject exit base=0 new=0 same_json=True git base=46 new=28 git-path base=6 new=6
    next=stack exit base=0 new=0 same_json=True git base=35 new=20 git-path base=4 new=4
    next=gate exit base=0 new=0 same_json=True git base=38 new=21 git-path base=4 new=4
    next=review exit base=0 new=0 same_json=True git base=54 new=29 git-path base=4 new=4
    next=close exit base=0 new=0 same_json=True git base=74 new=31 git-path base=6 new=4
    next=close exit base=0 new=0 same_json=True git base=51 new=23 git-path base=2 new=2
    next=done exit base=0 new=0 same_json=True git base=22 new=8 git-path base=0 new=0
    final next: done landed: ['001-aa', '003-cc'] ejected: [('002-bb', 'gate')]
    totals {'base': 870, 'new': 478} mismatches 0

