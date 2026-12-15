# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e0f078c6-1da2-49fd-915a-37a66c5fc57b
Task: build

### Call 1

Command:
    ls .sdlc/work/385-git-reads-memo/ && cat .sdlc/work/385-git-reads-memo/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    opened: 2026-12-14T22:50Z
    updated: 2026-12-15
    idea: 2026-12-12-3
    depends_on:
    serves: [O5]
    origin: self
    ---

    # 385 — Cache repeated git reads per command

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    The test suite takes 11m35s on 10 cores (6,287 passed, profiled 2026-12-15) and starts 274,170
    subprocesses, 99% of them `git`; system CPU (3,010 s) is nearly double user CPU (1,583 s), the cost
    of forking the test process for each one. Most of them ask a question the same command has already
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/385-git-reads-memo/intent.md .sdlc/work/385-git-reads-memo/spec.md; ls -R .sdlc/work/385-git-reads-memo/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    spec-questions.md
    spec-writer.sessions
    step.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/holding.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M scripts/sdlc.py
     M tests/factory_helpers.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/385-git-reads-memo/
    ?? tests/test_git_reads.py
    7ebe025b Release 1.15.0
    2d2ef755 Close 378-mid-run-findings
    cc5b165d Mid-run findings and directions as a native part of the factory

### Call 3

Command:
    W=.sdlc/work/385-git-reads-memo; cat $W/plan.md $W/notes.md; echo ----; cat $W/runs/step.md $W/runs/builder.sessions; ls $W/build 2>/dev/null; git diff --stat
Exit: 0
Output:
    ROUND: 1
    LIMIT: 3
    REVIEWERS: code, security, test, behaviour, docs
    SINCE: 2026-12-14T23:46:23Z
    DEPTH: full
    39abca19-359c-4800-ade9-376f369bbb75
    e0f078c6-1da2-49fd-915a-37a66c5fc57b
     plugins/factory/scripts/autopilot.py |  25 ++++---
     plugins/factory/scripts/factory.py   | 122 ++++++++++++++++++++++++++++-------
     plugins/factory/scripts/holding.py   |   4 +-
     plugins/factory/scripts/landing.py   |  35 +++++++---
     plugins/factory/scripts/parking.py   |   4 +-
     scripts/sdlc.py                      |  76 +++++++++++++---------
     tests/factory_helpers.py             |   7 +-
     tests/in_process.py                  |  32 ++++++---
     tests/test_autopilot.py              |  24 +++++++
     tests/test_land.py                   |  13 ++--
     tests/test_round_tests.py            |   4 +-
     tests/test_train.py                  | 117 +++++++++++++++++++++++++++++----
     12 files changed, 360 insertions(+), 103 deletions(-)

### Call 4

Command:
    git diff plugins/ scripts/
Exit: 0
Output:
    -            branch = None if tree in listed else _rebase_branch(tree)
    -            if branch and DIR_RE.match(branch):
    -                found.append((tree, branch))
    +            found.append((Path(line[len("worktree ") :]), None))
    +        elif line.startswith("branch refs/heads/") and found:
    +            found[-1] = (found[-1][0], line[len("branch refs/heads/") :])
    +    return found
    +
    +
    +def _change_trees(root: Path) -> list[tuple[Path, str]]:
    +    """(worktree, branch) for each change's checkout, one stopped mid-rebase included: read from
    +    one `worktree list` (385 R8), a rebase probed for only where no branch is out, since a
    +    checkout with one is never mid-rebase. Those on a branch first, as git lists them."""
    +    listed = _checkouts(root)
    +    found = [(t, b) for t, b in listed if b and DIR_RE.match(b)]
    +    for tree, branch in listed:
    +        rebasing = _rebase_branch(tree) if branch is None else None
    +        if rebasing and DIR_RE.match(rebasing):
    +            found.append((tree, rebasing))
         return found

### Call 5

Command:
    git diff tests/ && cat tests/test_git_reads.py
Exit: 0
Output:
         real = subprocess.run

         def run(argv, *args, **kwargs):
    -        mine = not in_process.inside()
    +        mine = children or not in_process.inside()
             if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
                 calls.append(tuple(str(a) for a in argv[1:]))
             return real(argv, *args, **kwargs)
    diff --git a/tests/in_process.py b/tests/in_process.py
    index 014f3df1..6339534e 100644
    --- a/tests/in_process.py
    +++ b/tests/in_process.py
    @@ -32,6 +32,7 @@ REAL_PROCESS_TESTS = frozenset(
             "test_train.py::test_a_train_run_killed_at_its_gate_resumes",
             "test_train.py::test_a_killed_train_run_resumes_on_windows",
             "test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold",
    +        "test_train.py::test_a_read_after_a_child_is_gits",
             "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
    ...
    </persisted-output>

### Call 6

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_git_reads.py tests/test_train.py::test_the_loops_run_with_no_memo tests/test_train.py::test_a_read_after_a_child_is_gits tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_a_driven_train_of_two_starts_few_git_processes tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_the_memo_changes_no_reading tests/test_autopilot.py::test_the_autopilot_loop_runs_with_no_memo tests/test_land.py::test_an_in_process_call_refuses_under_a_held_lock tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................                                                        [100%]
    17 passed in 50.83s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_read_after_a_child_is_gits 2>&1 | tail -5
Exit: 0
Output:
    ■ 001-aa — tier 2, stage: plan
        next: fill in <tmp>/pytest-of-<user>/pytest-1090/test_a_read_after_a_child_is_g0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/intent.md (Problem → Outcome, then /sdlc:spec)
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_read_after_a_child_is_gits - AssertionErro...
    1 failed in 0.95s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_read_after_a_child_is_gits
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.81s

### Call 9

Command:
    m=$(sed -n '/^## Measurements/,/^## [^M]/p' .sdlc/work/385-git-reads-memo/notes.md) && printf '%s\n' "$m" | grep -Eq '^- git processes: before [0-9][0-9,]*, after [0-9][0-9,]*' && printf '%s\n' "$m" | grep -Eq '^- wall: before [0-9][0-9.]* ?s, after [0-9][0-9.]* ?s' && printf '%s\n' "$m" | grep -Eq '^- test_the_step_memos_change_no_step: before [0-9][0-9.]* ?s, after [0-9][0-9.]* ?s'
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 385
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 6298 passed, 62 skipped in 680.66s (0:11:20)

### Call 11

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 24.94s

## Run 2

Session: e0f078c6-1da2-49fd-915a-37a66c5fc57b
Task: decided

### Call 1

Command:
    cat .sdlc/work/385-git-reads-memo/decisions.md; git status --short
Exit: 0
Output:
      - WHY: R3's point is a read made after a wait. A probe makes no wait and no read.
    - [ ] D3 (builder round 1, default): R4 is two tests, not one: `test_the_loops_run_with_no_memo` for the train and `test_the_autopilot_loop_runs_with_no_memo` for autopilot. The train test wraps `_run_one`, `_run_retried` and `_run_end` ins
      - OPTION: two tests, train wrapping the loop's own calls — the train loop never calls `write_train` itself (every write is a step's), so wrapping it would check nothing.
      - OPTION: one test wrapping `write_train`/`write_state`, as the spec says — empty for the train.
      - WHY: autopilot's test needs `test_autopilot.py`'s `Steps` harness.
    - [ ] D4 (builder round 1, finding): `test_the_step_memos_change_no_step` alone went from 16.8 s to 12.0 s on this machine, short of the intent's under-10 s. The rest of its time is spent in per-step processes and fixture git, which this ch
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/holding.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M scripts/sdlc.py
     M tests/factory_helpers.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/385-git-reads-memo/
    ?? tests/test_git_reads.py

### Call 2

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_driven_train_of_two_starts_few_git_processes
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 5.45s

### Call 3

Command:
    uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
Exit: none (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that )
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 4

Command:
    uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

