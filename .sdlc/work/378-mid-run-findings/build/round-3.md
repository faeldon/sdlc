## Builder report: round 2 rework, 378-mid-run-findings

I made the one kept docs fix, and the factory docs tests pass (36 passed). Nothing is committed.

- **docs, `plugins/factory/README.md:209`:** the list of risk signals that stop a batch approving itself now reads "… an open or assumed decision, a finding no person has read, a default the approver settled, …". That matches the separate `finding` signal `land_signals()` gives since round 1's rework. A whitespace-joined grep of the README finds the new wording.

The fix is confined to the README; the code, tests, `plan.md` and `notes.md` are unchanged. The two `[default]` decisions and three `PERSON` steps from round 1 still stand, and I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'an open or assumed decision, a finding no person has read, a default the approver settled'
$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py
