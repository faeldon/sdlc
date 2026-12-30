# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ce2392c-fecb-4436-9283-d01499a98c5d
Task: review

### Call 1

Command:
    cd .sdlc/work/691-landing-tests-split-by-subject && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 3c1c6d9e1aa9e143365127f97c46c826d0e73b1a
    Untracked: 11
    Changed: 93c9276a1598f08997d6348b8d46d94cd41d241a0af732b88ff0d770d1c888e7
    Build: 5bcdaf44a3d97e97
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 601.6s, ended 2026-12-30T17:13:25Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && wc -l tests/train_helpers.py tests/land_helpers.py tests/test_close_lock.py tests/test_train*.py tests/test_land*.py; git status --short | head -30; cat .sdlc/work/691-*/decisions.md | head -30; cat .sdlc/work/691-*/build/round-1.md | head -60
Exit: 0
Stages: 0 0
Output:
    - A change to `closing.py` brings back the lock's tests: taking `scripts/closing.py` out of `test_close_lock.py`'s triggers turned `test_left_out_is_every_file_none_of_whose_triggers_changed` red. I rewrote that test for the new files.
    - The lists bite on faults planted in new files:
      - A stray `real_processes` mark in `test_train_gate.py` turned `test_the_boundary_set_is_named` red.
      - `factory.autopilot` planted in `test_land_checks.py` turned `test_every_load_of_a_left_out_file_is_named` red.
    - -70: `_replaced()` returning `{}` turned `test_an_assumed_default_names_each_line_it_replaced` red, and so did dropping the `(replaces …)` text in `_assumed_shown()`.
    - -71: before the regex change, the two new planted cases failed on their assertion; green after.

    Everything I broke was put back with Edit and rerun green.

    In my agent session (`SDLC_FACTORY_AGENT_SESSION=1`), `test_train_lifecycle.py`'s 11 train tests (errors at setup) and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` (a failure) are refused. They fail the same way on the b

    `notes.md` also says that `_git` stays in two copies and that `test_land_checks.py` is at 2,584 lines, close to the limit. There is no `plan.md`.

    - DECISION: [default: spec] Show who raised a replaced default in the ledger's own words (`raised by security round 1`) rather than reworded (`the security reviewer in round 1`)? Going ahead with the ledger's words.
      - OPTION: the ledger's words — exactly what `decisions.md` holds, for every source, builder and approver included; reads a little terse
      - OPTION: reworded per role — reads as prose; needs a mapping for every source, and `builder round 2` has no natural "reviewer" form
      - WHY: the intent asks for "the ledger's own words for who raised it"
    - PERSON: rebuild the impact map once this lands (`uv run --group dev --with coverage python tests/impact_map.py build`), since it knows tests by file — the maintainer

    ## Evidence

### Call 3

Command:
    export SDLC_FACTORY_AGENT_SESSION=; for f in tests/train_helpers.py tests/land_helpers.py tests/test_close_lock.py tests/test_train_gate.py tests/test_train_loop.py tests/test_train_marshal.py tests/test_train_patch.py tests/test_train_resolve.py tests/test_train.py tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py; do n=$(tail -n +2601 $f | grep -c ''); echo $f $n; done | grep -v ' 0$'; uv run --group dev pytest -q -n 2 tests/test_land_question.py -k "replaced or replaces" tests/test_skills.py -k "push or replaced or replaces" 2>&1 | tail -5; uv run --group dev pytest --collect-only -q 2>&1 | tail -2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................                                                        [100%]
    17 passed in 10.09s

    12040 tests collected in 1.66s

