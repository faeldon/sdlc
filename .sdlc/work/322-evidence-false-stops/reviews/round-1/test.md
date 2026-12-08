VERDICT: CHANGES

- CHANGE: tests/test_evidence_record.py: R6's "back home when the call moved only home" has no test. Add a worktree case: `cd /opt/scratch/host && <cmd>` with no reset line, then `cd <tree> && ls`, then bare `PYTEST`, cited as `cd <path-to-clone> && PYTEST`, expecting no problem. With `_home_calls()` changed so a move home never brings the session back, the selected tests still pass.
- CHANGE: tests/test_evidence_record.py: R6's "refused calls are skipped" has no test. Add a case with a home-led citation: a green `PYTEST` at home, then a refused `PYTEST` and a refused `cd /opt/scratch/host && <cmd>` (exit none, `why=NO_VERDICT`), expecting no problem. Add a second where a bare `PYTEST` that ran green follows only a refused trip, also expecting no problem. With `evidence_problems()` passing `recorded` instead of `calls` to `_home_calls()`, the selected tests still pass.
- CHANGE: tests/test_evidence_record.py: R3 is untested for a citation led by `cd` home. Add one citing `cd <path-to-clone> && PYTEST` whose only run of `PYTEST` was refused, asserting `CITED_REFUSED` and not `CITED_NEVER_RAN`. With the `rest` lookup removed from `_refused_why()`, the selected tests still pass.

## Notes

- **Gate:** `build/round-1.gate.md` records `GATE: PASS`, `./check.sh`, exit 0, tree unchanged. The last 80 lines it keeps show only plugin validation, so it gives no test count.
- **What I ran:** `tests/test_evidence_record.py -k "cd_ or refus or started_with_no_exit or rewrites"`, in the foreground, once for each of the three changes above. Each change was made in memory only, and each run gave 10 passed, 43 deselected. `git status` afterwards lists the same files as before.
- **Well covered:**
  - R1: both refusal wordings, every other no-exit reason, and exit 0 or 1 calls that print the words.
  - R2: the green and red cases through `session_calls()`, for both roles.
  - R3: bare citations.
  - R4: no result and a timeout.
  - R5: the record's bytes and its `Exit:` line.
  - R6: cases (a) to (e). 305's existing test also catches a call that itself moves elsewhere being counted as run at home.
  - R7: the parametrized cause, the `mend_causes` assertion and the marker wording.
  - R8: both prompt files.
- **Checks:** the change has no `checks.md`, and none of the new tests is only an acceptance check.
