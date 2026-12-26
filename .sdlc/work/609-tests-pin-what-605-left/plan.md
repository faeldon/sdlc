# Plan

> How 609 is built: three separate test-side edits, no production code.

## Files to change

- `tests/test_metrics.py`: `test_a_shell_edit_is_known_by_its_command` also calls
  `metrics._shell()` as `PowerShell` for each `PS_WRITES` cmdlet case. The table holds Bash-only
  shapes too (`sed -i`, `tee`, a heredoc), so the PowerShell call runs only on the cmdlet rows,
  picked by the command's first word being a `PS_WRITES` name (`metrics.PS_WRITES`, reused).
- `tests/in_process.py`: `EXEMPT` is keyed by name, so the one `_GIT_MEMO` entry is reworded to
  name both memos and why each is safe: `factory.py`'s is set to none for a step and emptied
  after; `sdlc.py`'s is none outside `git_memo()`, which only `retro.py`'s calls open and which
  sets it back to none on the way out, so every in-process call finds it none, as a process does.
- `tests/test_deploy.py`: a test holds the change's own deploy lock (`_held()`, reused) through a
  close from the main checkout, and asserts the report and the record both say the deploy
  `stopped` with no exit and why "its lock couldn't be taken", and that nothing ran.
- `.sdlc/work/609-tests-pin-what-605-left/checks.md`: the exemption's wording is pinned there,
  since only a revert of the wording could fail it.

`scripts/closing.py` is not touched: the existing `_held()` reaches `_note_deploying()`'s
unheld branch with no seam.

## Work order

1. The PowerShell rows in the metrics test; prove it by making `PS_WRITES` apply to `Bash` alone.
2. The deploy test; prove it by changing `_note_deploying()`'s why, then by taking the lock
   regardless.
3. The exemption's wording, and its check in `checks.md`.

## Tests

- Outcome 1 (PowerShell cmdlet known as an edit): `test_a_shell_edit_is_known_by_its_command`.
- Outcome 2 (`sdlc.py`'s memo has its reason): `checks.md`, *The memo exemption names both
  scripts*.
- Outcome 3 (the record's why on a lock not taken):
  `test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped`.

## Rollback

Nothing outside the repo: `git revert` undoes it all.
