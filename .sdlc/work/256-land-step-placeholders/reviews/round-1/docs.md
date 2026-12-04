VERDICT: PASS

No doc says anything false after this diff. It only masks absolute paths in the `PROBLEM:` lines that `runs/land-step.md` holds. Nothing in the docs I read describes those lines' contents or how they're written. The new behaviour is covered by the docstring and the test.

## Notes
- No NITs.
- Done well: the change is one call at the single write point, with the reason recorded in the `_record_land()` docstring. The docs it would otherwise touch need no edits.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I grepped REFERENCE.md and the factory README for `land-step`, and read the diff and `intent.md`. I did not run the gate.
