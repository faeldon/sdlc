# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d1f371a7-e7e9-49bf-a288-dea22616a670
Task: review

### Call 1

Command:
    cd .sdlc/work/789-a-patch-round-owns-only-its-own-edits && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    grep -qzE 'STOP,[[:space:]]+WHY:[[:space:]]+and[[:space:]]+STOP-TREE:' plugins/factory/README.md
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: bab5dd8bf7c8b0c10269937131341d802ba2b276
    Changed: b85f42a32e464a357b59a62b2b7ecc2aa741113c4333aa8dfd6e24ad4a9f39bf
    Build: dd85083339c26ffe
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 437.7s, ended 2026-12-31T04:52:16Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/789-a-patch-round-owns-only-its-own-edits && for p in 'its[[:space:]]+end[[:space:]]+tree' 'changed[[:space:]]+after[[:space:]]+it[[:space:]]+ended' 'takes[[:space:]]+in[[:space:]]+the[[:space:]]+edits' 'DONE,[[:space:]]+REVIEWED:[[:space:]]+yes[[:space:]]+or[[:space:]]+no[[:space:]]+and[[:space:]]+DONE-TREE:' 'STOP,[[:space:]]+WHY:[[:space:]]+and[[:space:]]+STOP-TREE:'; do grep -qzE "$p" plugins/factory/README.md && echo ok || echo FAIL "$p"; done; grep -qF '| `done` | nothing: `patch-verdicts --record` wrote its done record, its snapshot and `DONE-TREE:`' plugins/factory/README.md && echo ok; grep -qF 'with `STOP-TREE:`' plugins/factory/README.md && echo ok
    timeout 800 uv run --group dev pytest -q -x tests/test_patch_round.py tests/test_land_base.py tests/test_train_patch.py -k "tree or after_a_round or owns or taken or takes_in or stopped or unmade or never_clean or batch_clears or line_ending or recorded_before or later_round" 2>&1 | tail -8
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ...............................................                          [100%]
    47 passed, 159 deselected in 72.68s (0:01:12)

### Call 3

Command:
    for t in test_every_done_patch_round_records_its_tree test_a_stopped_round_records_its_tree_when_git_can_write_it test_an_edit_after_a_round_to_a_file_it_never_changed_is_none_of_its test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree test_a_path_a_later_round_changed_lands_with_that_round test_a_later_round_takes_in_a_stopped_rounds_edits test_a_stopped_rounds_edit_not_taken_in_is_refused test_a_round_recorded_before_its_tree_reads_as_before test_a_round_tree_git_cant_read_is_never_clean test_no_batch_clears_itself_over_an_edit_its_rounds_dont_own test_a_converted_line_ending_is_no_edit_after_a_round test_a_round_after_a_put_back_takes_in_the_stopped_train_rounds_edits; do printf "%s " $t; grep -l "def $t" tests/*.py | tr '\n' ' '; echo; done
Exit: 0
Output:
    test_every_done_patch_round_records_its_tree tests/test_patch_round.py
    test_a_stopped_round_records_its_tree_when_git_can_write_it tests/test_patch_round.py
    test_an_edit_after_a_round_to_a_file_it_never_changed_is_none_of_its tests/test_land_base.py
    test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree tests/test_land_base.py
    test_a_path_a_later_round_changed_lands_with_that_round tests/test_land_base.py
    test_a_later_round_takes_in_a_stopped_rounds_edits tests/test_land_base.py
    test_a_stopped_rounds_edit_not_taken_in_is_refused tests/test_land_base.py
    test_a_round_recorded_before_its_tree_reads_as_before tests/test_land_base.py
    test_a_round_tree_git_cant_read_is_never_clean tests/test_land_base.py
    test_no_batch_clears_itself_over_an_edit_its_rounds_dont_own tests/test_land_base.py
    test_a_converted_line_ending_is_no_edit_after_a_round tests/test_land_base.py
    test_a_round_after_a_put_back_takes_in_the_stopped_train_rounds_edits tests/test_train_patch.py

