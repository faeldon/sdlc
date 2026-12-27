VERDICT: PASS

The round's fix works: after `git mv bb.txt moved.txt`, an eject leaves both paths uncommitted and never commits the old path's staged deletion. I found nothing to change.

## Notes
- `checks.md` has one check, "A put-back's account names a stopped round's edits" (R10). I expect it to pass.
  - The README still holds both phrases the check greps for: "A running or stopped round's edits … come back uncommitted on that commit, never committed" and "the refusal names each path for you to keep or discard".
  - The old wording "a change whose round left edits is never put back" is gone from `tests/test_train.py`.
  - This round didn't touch the README.
- The patch round's gate record (`build/patch-1.gate.md`) is `GATE: PASS` with `Scope: round`. I didn't run the gate or the suite.
- The round's own `D2` fix covers the security Medium that `decision.md` escalated. The Low about `unlink` through a symlinked parent was not in this round's scope, so I didn't look at it.
- The other callers of `_status_entries` (landing.py lines 3183 and 3460, train.py lines 301 and 4256, factory.py line 6227) still use the default `olds=False`, so they read status as before.

## Evidence
- **Diff.** The diff since the base commit changes `_status_entries(root, olds=False)` in `landing.py`.
  - With `olds` on, it also lists a rename's or copy's old path, under the same code as the new path.
  - `train._stray_paths()` turns it on.
  - `landing._amend_record()` turns it on only when `leave` is given.
  - Three test stand-ins got the new optional argument.
  - The diff against that base also shows many deletions of change-folder files (build and review records). They are outside the round's three named paths, and I took them as the folder bookkeeping of the round's opening tree.
- **End-to-end path.** I ran `pytest -k "renamed_path or put_back or left_edits"` on `tests/test_train.py` with `SDLC_CPUS=1`. That ran 8 tests and all passed, in 55.7 seconds.
  - They include the new `test_an_eject_never_commits_a_renamed_path_s_deletion`. A builder runs `git mv bb.txt moved.txt` and its round stops. `train --eject` then ends in state `ejected`.
  - Per the test's assertions, the stacked commit that `undo` names still holds `bb.txt`, and `HEAD:bb.txt` equals the pre-train copy.
  - The worktree status is `D bb.txt` plus `?? moved.txt`, and `edits.paths` is `["bb.txt", "moved.txt"]`. That matches the spec's R4 and R8.
- **Check greps.** I ran the README and test-file greps from `checks.md` read-only. Each README phrase matched once, and the old test-docstring phrase matched zero times.
