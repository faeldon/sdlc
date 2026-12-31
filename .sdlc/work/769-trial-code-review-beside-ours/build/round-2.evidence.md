# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 68237fef-942e-4e0b-8b16-28d00ee90100
Task: rework

### Call 1

Command:
    grep -n "D8" -A8 .sdlc/work/769-trial-code-review-beside-ours/decisions.md; cat .sdlc/work/769-trial-code-review-beside-ours/reviews/round-1/verified.md | head -40
Exit: 0
Stages: 0 0
Output:
    38:- [ ] D8 (code round 1, default): A round where both reviewers find nothing is never counted. Assuming that stays as built.
    39-  - OPTION: leave it as built — `change_figures()` needs `verified.md`, and no arbiter runs when the round has no `CHANGES`, so the change stays `unsettled`. It holds a place only while open, and once landed it counts toward nothing, tho
    40-  - OPTION: count a change whose record is `FILED`, with no findings pooled and no answer owed — 30 then means 30 comparisons run, and the mean-cost fallback in R17 is over every change that ran. A clean round says something about both r
    41-  - WHY: the spec doesn't say, and the choice moves when the trial ends and the denominator of the cost tie-break. Say so before the landing rather than leaving it implicit.
    42-  - REASON: spec
    43-- [ ] D9 (code round 1, finding): the builder's decision D1 (exempting `clone --local` in `test_the_factory_makes_no_network_git_call`) describes a test edit that isn't in the diff. The gate passed without it, so D1 is stale and can be s
    - KEPT: code: C1: plugins/factory/scripts/trial.py:475: `records()` runs one `git show` per landed change and per `Drop` merge, and almost all of them fail because they have no `runs/trial.md`. This is on the `start` path. One `git log` tha

    ## Notes
    I used the role `code`, as in the change's own line. I ran nothing. I read `records()`, `_change_record()` and `_drops()`. The line number in the change (507) doesn't match the `git show` calls, which are at lines 491 and 500, but the defec

### Call 2

Command:
    grep -n "def _trial_history" -A50 tests/test_trial.py; grep -n "def _land\b\|def _land(" -A25 tests/test_trial.py; grep -n "def git_calls" -A30 tests/factory_helpers.py | tail -15
Exit: 0
Stages: 0 0
Output:
    860-A1, SHARED, B1, B2, B3 = ("src/a.py:1: A1", "src/a.py:5: SHARED", "src/b.py:1: B1",
    861-                          "src/b.py:2: B2", "src/b.py:3: B3")  # fmt: skip
    862-
    863-
    864-def _trial_history(tmp_path: Path) -> Path:
    104-    monkeypatch.setattr(subprocess, "run", run)
    105-    return calls
    106-
    107-
    108-def session_through_run(monkeypatch) -> None:
    109-    """Run `_claude()`'s session through `subprocess.run` (629), with the arguments it was given
    110-    before the stop's poll, so a test standing in `subprocess.run` for `claude` still meets it;
    111-    a `TimeoutExpired` it raises reads as the session's timeout."""
    112-
    113-    def session(argv, cwd, share, told):
    114-        env = {**factory.child_env(share), **told}
    115-        try:
    116-            done = factory.subprocess.run(
    117-                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
    118-                stdin=subprocess.DEVNULL, timeout=factory.run_records.AGENT_TIMEOUT, env=env,

### Call 3

Command:
    grep -n "def _history\|def _files\|def _write" -A22 tests/test_trial.py | head -75; sed -n 88,106p tests/factory_helpers.py
Exit: 0
Output:
    854-    _write(folder, files)
    855-    record = folder / "runs" / "trial.md"
    def git_calls(monkeypatch, children: bool = False) -> list[tuple[str, ...]]:
        """Every git subprocess started from now on, in this process, as its argv after `git` (the
        `-C` root first, as the factory passes it): `subprocess.run` wrapped where `factory.py` and
        `landing.py` reach it, each call still run. A test slices the list to count one stretch.
        A call made inside an in-process `sdlc.py` call or loop step (`in_process.inside()`) is left
        out, as the child process it stands in for was never seen (349 R8); with `children`, it is
        counted too, every git process the stretch starts (385 R11)."""
        calls: list[tuple[str, ...]] = []
        real = subprocess.run

        def run(argv, *args, **kwargs):
            mine = children or not in_process.inside()
            if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
                calls.append(tuple(str(a) for a in argv[1:]))
            return real(argv, *args, **kwargs)

        monkeypatch.setattr(subprocess, "run", run)
        return calls

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_trial.py")
    s = p.read_text()
    s = s.replace("    factory,\n    unpathed,\n)", "    factory,\n    git_calls,\n    unpathed,\n)", 1)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_trial.py::test_the_count_shows_only_the_changes_that_ever_held_a_record 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'101-first', '110-plain', '111-plain', '112-plain', '113-plain', '120-gone', ...}
    E       assert {'101-first',...20-gone', ...} == {'101-first', '120-gone'}
    E
    E         Extra items in the left set:
    E         '111-plain'

### Call 5

Command:
    uv run --group dev ruff format -q plugins/factory/scripts/trial.py tests/test_trial.py; uv run --group dev pytest -q -n 4 tests/test_trial.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_trial.py::test_the_count_shows_only_the_changes_that_ever_held_a_record
    1 failed, 22 passed in 4.88s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_the_count_shows_only_the_changes_that_ever_held_a_record 2>&1 | grep -E "^E  " | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'101-first': 'landed'} == {'101-first':...e': 'dropped'}
    E
    E         Omitting 1 identical items, use -vv to show
    E         Right contains 1 more item:
    E         {'120-gone': 'dropped'}
    E         Use -v to get more diff

### Call 7

Command:
    sed -n '/^def _ever_recorded/,/^    return names/p' plugins/factory/scripts/trial.py; uv run --group dev ruff format -q plugins/factory/scripts/trial.py; uv run --group dev pytest -q -n 4 tests/test_trial.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    def _ever_recorded(main: Path, base: str, work: str) -> set[str]:
        """The changes whose folder ever held a trial record in the base branch's history, a dropped
        change's branch included through its `Drop` merge: one `git log` of the commits that added
        one, so `records()` shows only those."""
        rel = factory.run_records.TRIAL_RECORD.as_posix()
        log = factory._git(
            main, "log", "--full-history", "--diff-filter=A", "--name-only", "--format=", base, "--",
            f"{work}/*/{rel}",
        ) or ""  # fmt: skip
        names = set()
        for line in log.splitlines():
            name, _, rest = line.strip().removeprefix(f"{work}/").partition("/")
            if rest == rel:
                names.add(name)
        return names
    .......................                                                  [100%]
    23 passed in 4.63s

### Call 8

Command:
    time (uv run --quiet --script plugins/factory/scripts/factory.py trial --json > /dev/null); echo "exit $?"; uv run --group dev python - <<'EOF'
    import importlib.util, sys, subprocess, time
    from pathlib import Path
    sys.path.insert(0, "plugins/factory/scripts")
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    calls = []
    real = subprocess.run
    def run(argv, *a, **k):
        if argv and argv[0] == "git": calls.append(argv)
        return real(argv, *a, **k)
    subprocess.run = run
    t = time.time(); out = f.trial.records(Path.cwd()); el = time.time() - t
    print("git calls", len(calls), "shows", sum("show" in c for c in calls), "seconds", round(el, 2), "changes", len(out["changes"]))
    main = f.main_checkout(Path.cwd()); base = f._base(main); work = f.work_rel(main)
    t = time.time(); landed, _ = f.closes(main, base); drops = f.trial._drops(main, base)
    print("landed", len(landed), "drops", len(drops))
    calls.clear(); t = time.time()
    for name, rec in landed.items():
        f._git(main, "show", f"{rec['commit']}:{work}/{name}/runs/trial.md")
    print("old path: shows", len(calls), "seconds", round(time.time() - t, 2))
    EOF
Exit: 0
Output:
    ( uv run --quiet --script plugins/factory/scripts/factory.py trial --json > ;   0.44s user 0.13s system 98% cpu 0.578 total
    exit 0
    git calls 8 shows 0 seconds 0.11 changes 0
    landed 681 drops 3
    old path: shows 681 seconds 3.81

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/trial.py tests/test_trial.py && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 769 > /tmp/check-769.log 2>&1; echo "exit $?"; grep -E "FAILED|Remote gate|Validation" /tmp/check-769.log | tail -8
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    568 files already formatted
    exit 0
    Remote gate run 52866764248 dispatched
    Remote gate passed: run 52866764248
    ✔ Validation passed
    ✔ Validation passed

### Call 10

Command:
    git diff tests/test_modules.py | grep -n "clone" 
Exit: 0
Stages: 0 0
Output:
    124:+            # 769 R6: a `clone --local` copies a checkout on this machine, never the network.
    125:+            hit = words & NETWORK_GIT - ({"clone"} if "--local" in words else set())

