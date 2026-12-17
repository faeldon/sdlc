# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0aea7ac0-d2c5-4a05-808d-3bae6de93377
Task: review

### Call 1

Command:
    cd .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix && ls -R . ; git -C . log --oneline -8
Exit: 0
Output:
    ./runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md
    3ad16418 Retire 2026-12-10-6
    3cc8fadf Retire 2026-11-10-2
    2f1c57e7 Retire 2026-10-26-13
    8c40df03 File 2026-12-17-20
    6e97022d Close 424-powershell-fixture-captured-and-refusals-read-by-marker
    7fbade87 The PowerShell stream fixture is a real capture, and a harness refusal is read by its marker
    2b33df48 Close 425-rule-matcher-drift-said-and-heredoc-bodies-scanned
    03834732 A newer claude's rule matching is flagged before it's trusted, and the guard scans a quoted heredoc line by line

### Call 2

Command:
    git diff $(git merge-base main HEAD) --stat -- . ':(top,exclude).sdlc/work' ; git status --short
Exit: 0
Output:
     M ../../../docs/REFERENCE.md
     M ../../../plugins/factory/README.md
     M ../../../plugins/factory/scripts/landing.py
     M ../../../tests/test_train.py
    ?? ./

### Call 3

Command:
    git diff HEAD -- ':(top)plugins' ':(top)docs' ':(top)tests'; ls
Exit: 0
Output:
    +    base moved, or the batch changed; nothing is reused."""
    +    bb, readings = _kept_then_fixed(tmp_path, capsys, fixed, sensitive, how)
    +    assert readings[-1]["next"] == "done", readings[-1]
    +    steps = [(r["next"], r.get("change")) for r in readings]
    +    assert ("build", bb.name) in steps, steps
    +    assert not [r for r in readings if r.get("reused")], "nothing reused"
    +    record, text = _newest_build_record(bb)
    +    assert record != "build/land-1.build.md" and "Reused:" not in text, text
    +
    +
     # ---------------------------------------------------------------- a train of one is gated (217)


    build
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

### Call 4

Command:
    echo $SDLC_CPUS; pwd
Exit: 0
Output:
    1
    <path-to-clone>/.claude/worktrees/427-green-slow-gate-reused-past-a-landing-fix/.sdlc/work/427-green-slow-gate-reused-past-a-landing-fix

### Call 5

Command:
    uv run --group dev pytest -v -n 1 -p no:cacheprovider ../../../tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover"
Exit: 0
Output:
    rootdir: <path-to-clone>/.claude/worktrees/427-green-slow-gate-reused-past-a-landing-fix
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    created: 1/1 worker
    1 worker [5 items]

    scheduling tests via LoadScheduling

    ../../../tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build
    [gw0] [ 20%] PASSED ../../../tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build
    ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    [gw0] [ 40%] PASSED ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    [gw0] [ 60%] PASSED ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    [gw0] [ 80%] PASSED ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    [gw0] [100%] PASSED ../../../tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]

    ============================== 5 passed in 26.29s ==============================

### Call 6

Command:
    uv run --group dev pytest -v -n 1 -p no:cacheprovider ../../../tests/test_train.py -k "which_changes_call_for_the_build or red_build_stops or train_of_one_runs_the_build or no_build_runs_unless or build_rounds_gate_never_runs_the_build"
Exit: 0
Output:
    ../../../tests/test_train.py::test_which_changes_call_for_the_build[when-matches]
    [gw0] [ 27%] PASSED ../../../tests/test_train.py::test_which_changes_call_for_the_build[when-matches]
    ../../../tests/test_train.py::test_which_changes_call_for_the_build[when-misses]
    [gw0] [ 36%] PASSED ../../../tests/test_train.py::test_which_changes_call_for_the_build[when-misses]
    ../../../tests/test_train.py::test_which_changes_call_for_the_build[sensitive]
    [gw0] [ 45%] PASSED ../../../tests/test_train.py::test_which_changes_call_for_the_build[sensitive]
    ../../../tests/test_train.py::test_which_changes_call_for_the_build[bad-regex]
    [gw0] [ 54%] PASSED ../../../tests/test_train.py::test_which_changes_call_for_the_build[bad-regex]
    ../../../tests/test_train.py::test_a_train_of_one_runs_the_build_before_it_lands
    [gw0] [ 63%] PASSED ../../../tests/test_train.py::test_a_train_of_one_runs_the_build_before_it_lands
    ../../../tests/test_train.py::test_a_red_build_stops_the_train
    [gw0] [ 72%] PASSED ../../../tests/test_train.py::test_a_red_build_stops_the_train
    ../../../tests/test_train.py::test_no_build_runs_unless_a_change_calls_for_it[no-build]
    [gw0] [ 81%] PASSED ../../../tests/test_train.py::test_no_build_runs_unless_a_change_calls_for_it[no-build]
    ../../../tests/test_train.py::test_no_build_runs_unless_a_change_calls_for_it[none-calls]
    [gw0] [ 90%] PASSED ../../../tests/test_train.py::test_no_build_runs_unless_a_change_calls_for_it[none-calls]
    ../../../tests/test_train.py::test_a_build_rounds_gate_never_runs_the_build
    [gw0] [100%] PASSED ../../../tests/test_train.py::test_a_build_rounds_gate_never_runs_the_build

    ============================= 11 passed in 12.27s ==============================

### Call 7

Command:
    grep -n "def _run_steps" -A 75 ../../../plugins/factory/scripts/landing.py
Exit: 0
Output:
    4487-                        "next": nxt, "change": name, "cause": None,
    4488-                        "reason": f"{name} landed, but its push was refused",
    4489-                        "way_on": out["push_failed"],
    4490-                    })  # fmt: skip
    4491-                # A red gate or a failed check is the next reading's to read (R3); a refusal
    4492-                # still stops the loop.
    4493-                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
    4494-                if failed or out.get("problem") or out.get("refusals"):
    4495-                    why = out.get("problem") or "; ".join(out.get("refusals") or [])
    4496-                    why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
    4497-                    if _met_lock(result):
    4498-                        return end({
    4499-                            "next": nxt, "change": name, "cause": None,
    4500-                            "reason": f"another git process held git's lock (index.lock) through "
    4501-                                      f"{LOCK_TRIES} tries: {why}",
    4502-                            "way_on": f"{RERUN} once the other git process is done",
    4503-                        })  # fmt: skip
    4504-                    return end({
    4505-                        "next": nxt, "change": name, "cause": None, "reason": why,
    4506-                        "way_on": f"fix what it says in {name}'s worktree, then {RERUN}; or "

### Call 8

Command:
    uv run --group dev python -B -c '
    import importlib.util, sys
    from pathlib import Path
    p = Path("../../../plugins/factory/scripts/factory.py").resolve()
    sys.path.insert(0, str(p.parent))
    s = importlib.util.spec_from_file_location("factory", p)
    f = importlib.util.module_from_spec(s); sys.modules["factory"] = f; s.loader.exec_module(f)
    L = f.landing
    f._slot_dir = lambda main: None
    L.train_path = lambda main: None
    L._run_one = lambda main, argv, cwd: (0, {"next": "land", "change": "002-bb", "reused": {"change": "002-bb", "from": "land-1"}}, "")
    L._run_plan = lambda main, reading: ([], {"stub": True})
    L._run_end = lambda *a: 0
    sys.exit(L._run_steps(Path(".")))
    '
Exit: 0
Output:
    train: build reused from land-1 on 002-bb
    train: land 002-bb

