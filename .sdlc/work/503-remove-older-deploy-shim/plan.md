---
id: 503
slug: remove-older-deploy-shim
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 503 — Remove the older-deploy-record shim · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: delete `older_deploy()`; `deploy_record()` returns `{k: v ...}` with the same
  filter (str keys, dict values) and no call; its docstring and the comment above `DEPLOY_RECORD`
  stop naming the shim, the comment saying an entry in any other state is read as written.
  Nothing else changes: `_step_deploy()`, `_open_deploys()`, `deploy_line()`, `deploys_of()`,
  `cmd_deployed()` and `print_status()` already handle an unknown state (read in the spec's
  Design, checked against the code).
- `tests/test_deploy.py`: remove `test_a_deploy_record_from_before_reads_as_deploying_or_stopped`;
  add `test_an_entry_in_a_state_no_reader_knows_is_shown_as_written` (R3) and module constants
  `PENDING` and `OWED` in the old shapes; extend the `entry` parametrize of
  `test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing` with an old `pending` and
  assert the entry is left as written (R5); extend `kind` of
  `test_close_refuses_while_another_deploy_is_open` with `old` (R6); extend
  `test_deployed_removes_the_entry_and_refuses_none` with an old `pending` entry (R7).
- `tests/test_status.py`: a sibling test, `test_an_entry_in_a_state_status_never_writes_is_needs_you`,
  so the shared `_deploys()` fixture and the counts the other tests assert stay as they are (R4).
- `tests/test_board.py`: `test_the_state_and_page_carry_each_open_deploy` gets one old `pending`
  entry beside its stopped one (R4).
- `.sdlc/deprecations.toml`: the `[[shim]]` table goes; the header and commented example stay (R2).
- `docs/REFERENCE.md`: the deploy paragraph's sentence about an earlier plugin's entry is replaced
  by the spec's R8 sentence.
- `.sdlc/work/503-remove-older-deploy-shim/checks.md` (new): *The shim is gone* (R1, R2) and
  *REFERENCE.md says what an old entry does* (R8).

## Work order

1. **The regression tests, red with the shim in.** Write the R3–R7 tests and run them by name
   while `older_deploy()` is still called: each must fail on its assertion, since the shim turns
   `pending` into `deploying` and `owed` into `stopped`. That run is each requirement's broken run:
   the shim is the code the change removes.
2. **Remove the shim.** Delete `older_deploy()` and its call, fix the docstring and comment, remove
   its test and its `[[shim]]` table, together (the deprecations test fails if either goes alone).
   Run the R3–R7 tests and `tests/test_deprecations.py` green.
3. **The doc and the checks.** Replace the REFERENCE.md sentence; write `checks.md`; run both
   checks green, and see each fail with the tree as it was (the old sentence, the shim's name).

## Tests

- R1, R2: `checks.md` *The shim is gone*; and
  `tests/test_deprecations.py::test_this_repos_shims_are_well_formed_and_not_overdue` stays green.
- R3: `tests/test_deploy.py::test_an_entry_in_a_state_no_reader_knows_is_shown_as_written`.
- R4: `tests/test_status.py::test_an_entry_in_a_state_status_never_writes_is_needs_you` and
  `tests/test_board.py::test_the_state_and_page_carry_each_open_deploy`.
- R5: `tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing`,
  its `pending` case.
- R6: `tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open`, its `old` case.
- R7: `tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none`.
- R8: `checks.md` *REFERENCE.md says what an old entry does*.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, and no host's deploy record is
migrated or rewritten, so an old entry reads as before once the shim is back.
