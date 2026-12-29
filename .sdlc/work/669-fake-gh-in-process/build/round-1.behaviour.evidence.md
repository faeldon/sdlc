# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b2207980-e2ca-4bb7-b2f0-28e2983c02b2
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/669-fake-gh-in-process/.sdlc/work/669-fake-gh-in-process && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: a24cf8d5bb4c671cb14832a2637e3fae265b9ae1
    Untracked: 2
    Changed: 3468df69e3f3ac20a6a73e78d70914e863f6682f318417aee8dd06ba3fb62dd0
    Build: c1e1339191201359
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 422.6s, ended 2026-12-29T01:40:09Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/669-fake-gh-in-process && git status --short | head -20; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20; export SDLC_BASE=$(git merge-base HEAD main); echo base $SDLC_BASE; cat .sdlc/work/669-fake-gh-in-process/build/round-1.md | head -40
Exit: 0
Output:
    - **R9:** I replaced the own-`_gh` condition with `own is not None`; `test_the_stand_in_is_undone_and_loads_nothing` failed because the stand-in had replaced the test's own `_gh`.
    - **R10:** I removed the mark from `test_a_hanging_gh_is_unknown`; `test_the_real_gh_set_is_named` failed, and that test's teardown failed naming the marker.
    - **R11:** I put back the direct `subprocess.run`; `test_readiness_asks_through_gh_alone` failed because a `gh` process started, and `test_every_gh_process_the_tracker_starts_is_gh_s` failed with `['_gh', 'readiness']`.
    - **R12:** I dropped the newline translation, and `test_the_gate_stub_answers_alike_both_ways` failed. I removed the `world` fixture's stand-in, and `test_a_gate_run_starts_no_gh_process` failed with exit 75 because a `gh` process started.
    - **R13:** before I added the line, `test_every_gate_module_reaches_all` failed with `['tests/fake_gh.py']`.
    - **R14:** I renamed `test_a_hanging_gh_is_unknown`; the check failed with `gone: tests/test_base_ci.py::test_a_hanging_gh_is_unknown`.
    - **R15:** I removed `Tracker._gh` from the doc sentence; the check failed.
    - **R16:** not broken on purpose, to avoid editing a sensitive file even briefly. The check is `git diff --quiet` and passes.

    - FINDING: The spec's Verification says the `real_gh` set "collects to 16 items". It collects to 18: `test_a_failed_reading_is_said_and_kept` has four cases, the signal test three, and the merged pull request adoption test two. The tests an
    - PERSON: re-run the full suite under the 2026-12-29 spawn profiler and compare with that run (fake-`gh` starts down from 16,484, git starts unchanged), the maintainer
    - FINDING: The remote gate warned twice that the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets; raising it by about $90 would carry it there.

    No `- SKIP REVIEW:` line: the diff touches `scripts/trackers/`, a sensitive path, so every reviewer runs. No decisions raised. `notes.md` has nothing. `plan.md` is still the unfilled scaffold; I wrote no plan.

    ## Evidence

    - `uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py`: 9 failed and 2 passed before the stand-in, as expected; 11 passed once built.
    - `uv run --group dev pytest -q -p no:randomly -n 1 tests/test_fake_gh.py tests/test_remote_gate.py tests/test_readiness.py`: 2 failed (the `json.dumps` stand-in), then `tests/test_remote_gate.py` alone gave 141 passed.
    - `uv run --group dev pytest -q -p no:randomly tests/test_register_github.py tests/test_upstream.py tests/test_readiness.py tests/test_base_ci.py tests/test_pr_reading.py tests/test_archive.py`: 477 passed in 190 s.

### Call 3

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_fake_gh.py 2>&1 | tail -8; uv run --group dev pytest -q -p no:randomly -n 1 tests/test_remote_gate.py -k "alike_both_ways or starts_no_gh or names_github or signal" 2>&1 | tail -5; git diff --quiet $SDLC_BASE -- tests/remote_gate.py; echo r16 $?; grep -c "Tracker._gh" docs/CONTRIBUTING.md; grep -c real_gh docs/CONTRIBUTING.md; grep -c REAL_GH_TESTS docs/CONTRIBUTING.md
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 1.43s
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 5.69s
    r16 0
    1
    1
    1

### Call 4

Command:
    export SDLC_BASE=3c47abd044ed5fa19b02693f9d6b09303a399035; git ls-tree --name-only "$SDLC_BASE" tests/ | grep -E '^tests/test_[^/]*\.py$' | while read -r f; do git show "$SDLC_BASE:$f" | grep -oE '^[[:space:]]*def test_[A-Za-z0-9_]+' | sed -E 's/^[[:space:]]*def //' | sort -u | while read -r name; do grep -qE "^[[:space:]]*def ${name}\(" "$f" || echo "gone: $f::$name"; done; done; git diff "$SDLC_BASE" -- 'tests/test_*.py' | grep -E '^-[^-]' | grep -cE 'parametrize|pytest\.param|ids='
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 5

Command:
    export SDLC_BASE=3c47abd044ed5fa19b02693f9d6b09303a399035; git ls-tree --name-only "$SDLC_BASE" tests/ | grep -E '^tests/test_[^/]*\.py$' | while read -r f; do git show "$SDLC_BASE:$f" | grep -oE '^[[:space:]]*def test_[A-Za-z0-9_]+' | sed -E 's/^[[:space:]]*def //' | sort -u | while read -r name; do grep -qE "^[[:space:]]*def ${name}\(" "$f" || echo "gone: $f::$name"; done; done; git diff "$SDLC_BASE" -- 'tests/test_*.py' | grep -E '^-[^-]' | grep -cE 'parametrize|pytest\.param|ids='
Exit: 0
Output:
    0

