# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ed85b315-4ac7-44b5-a47c-8c95c5fef826
Task: review

### Call 1

Command:
    cd .sdlc/work/502-tests-that-can-fail && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
        in the diff. The check lives in a helper that a test calls on a `tmp_path` copy, and that test
        asserts the file is written and the failure raised. The module docstring says the copies are
        snapshots, re-recorded and reviewed in a diff, no longer the script "as it was before the move".
    15. **R15.** `test_release_publish_and_measuring_never_read_the_register` (`tests/test_nits.py`),
        keeping the name AGENTS.md cites, runs the code instead of grepping it. It uses a fixture whose
        register holds entries and whose history has something to release. It stands in
        `inbox_entries`, `nit_entries` and `bug_entries` with functions that raise, plus a read guard
        that raises on the register's path. Under them it runs `cmd_unreleased`, `cmd_release` with
        `check_only`, `cmd_publish` with `check_only`, and `closing.measure_change`, and asserts none
        raises. As a control, it asserts that `analyze()` raises under the same stand-ins. The skills'
        text check stays. On the code as it stands now, this test fails.
    16. **R16.** `unreleased()`, given no `open_ids`, takes the open changes from the change folders
        alone (`change_dirs()` and each `intent.md`'s `stage:`), never through `analyze()`. A folder
        whose stage is shipped or dropped is not open, and one whose stage can't be read is. A test on
        a fixture with an open, a shipped, a dropped and an unreadable folder asserts that the new list
        equals the one `analyze()["open"]` gives. R15's test then passes. `status` keeps passing its own
        `open_ids`.
    17. **R17.** `test_retro_commit_never_opens_the_memo` (`tests/test_retro.py`) becomes
        `test_retro_commit_never_holds_the_memo_across_its_writes`, which states 429 R12 as narrowed
        (see Contracts touched). It runs `cmd_retro_commit` on a fixture and records whether

### Call 2

Command:
    sed -n 120,260p spec.md; cat checks.md; cat build/round-1.gate.md | head -30; git -C ../../.. status --short | head -30
Exit: 0
Output:
     M tests/test_config_resolution.py
     M tests/test_evidence_record.py
     M tests/test_factory_depth.py
     M tests/test_factory_docs.py
     M tests/test_factory_edits.py
     M tests/test_factory_gate.py
     M tests/test_factory_seed.py
     M tests/test_gate_queue.py
     M tests/test_git_template.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_nits.py
     M tests/test_output_checks.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_round_gate.py
     M tests/train_driver.py
    ?? .sdlc/work/502-tests-that-can-fail/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/502-tests-that-can-fail && N=.sdlc/work/502-tests-that-can-fail/notes.md; grep -n '^## \|^Tests \|^- `tests' $N | head -40; grep -c '| `test_' $N; grep -n 'A test that can fail' docs/CONTRIBUTING.md; git diff --stat -- scripts check.sh | tail -5
Exit: 0
Output:
    3:## Can it fail
    41:Tests before: 7527 tests (7458 passed, 69 skipped) in 539.45s, one run of `factory.py check 502`
    43:Tests after: 7536 tests (7467 passed, 69 skipped) in 453.42s, the same command on the same
    50:## Drifted tests
    55:- `tests/test_factory_docs.py`: rewritten. `test_a_doc_naming_a_changed_path_calls_it_in` passed
    63:- `tests/test_factory_edits.py`: rewritten. `test_a_reviewer_is_not_watched` now shows the
    67:- `tests/test_indicators.py`: kept. Pure unit tests of `scripts/indicators.py` against literal
    69:- `tests/test_output_checks.py`: rewritten. `test_vet_leaves_a_dropped_or_scaffold_change_alone`
    74:- `tests/test_patch_round.py`: rewritten. Deleted the autopilot refusals of `patch` and of every
    79:- `tests/train_driver.py`: rewritten. The driver skipped the resolver on a `replayed` reading
    82:- `tests/test_config_resolution.py`: kept. Each test drives `cmd_config` or `load_config` on real
    85:- `tests/test_factory_depth.py`: rewritten. Deleted `test_build_question_names_the_precheck`:
    92:- `tests/test_factory_seed.py`: rewritten. Deleted `test_seed_question_offers_two_to_four_answers`:
    99:- `tests/test_suite_shape.py`: kept. Each test checks the real conftest fixtures, and the ones
    104:## Left for later
    13
    186:### A test that can fail
     scripts/board.html | 15 +++++++++++----
     scripts/sdlc.py    | 25 ++++++++++++++++++++++---
     2 files changed, 33 insertions(+), 7 deletions(-)

### Call 4

Command:
    N=.sdlc/work/502-tests-that-can-fail/notes.md; sed -n 41,44p $N | cut -c1-200; uv run --group dev pytest -q -n 2 tests/test_round_gate.py tests/test_nits.py tests/test_retro.py tests/test_prompts.py tests/test_git_template.py -k "check_sh or register or memo or recorded or hook or open_change or unreleased" 2>&1 | tail -8
Exit: 0
Output:
    Tests before: 7527 tests (7458 passed, 69 skipped) in 539.45s, one run of `factory.py check 502`
    on a gate's share of this machine, before the first edit.
    Tests after: 7536 tests (7467 passed, 69 skipped) in 453.42s, the same command on the same
    machine after the last edit (an earlier run after the last code edit read 428.76s). Nine tests
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 60%]
    ...............................................                          [100%]
    119 passed in 8.04s

### Call 5

Command:
    for p in 'It asserts on its own stand-in.' 'Its expected value comes from the code under test.' "Its assertion can't fail." 'It reads source text where the claim is behaviour.' "Its fake's output is exactly what it asserts" 'Its name claims X, but nothing in it would notice X breaking.'; do tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "$p" && echo ok || echo MISSING "$p"; done; grep -n "_open_change_names" scripts/sdlc.py | head
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    ok
    8878:def _open_change_names(home: Path) -> list[str]:
    8899:    them, the open changes come from the change folders alone (`_open_change_names()`), never
    8923:        open_ids = _open_change_names(home)

### Call 6

Command:
    uv run --group dev pytest -q -n 2 tests/test_nits.py -k "never_read_the_register" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 31.37s

