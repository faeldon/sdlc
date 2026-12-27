VERDICT: PASS

Both changes kept from round 1 were made.

- **`git.base`:** `cmd_readiness()` now marks `git.base` as required and missing only when the base is null (`unset` or `refused`). A base that is set but absent from the clone reports `ok` and stops nothing. `tests/test_readiness.py` has new tests for a configured base branch that doesn't exist locally, a repo with no commits, and Step 2's asking cases.
- **`docs/CONTRIBUTING.md`:** The `land_facts` bullet is re-wrapped to 98 columns or less. "A `base` the host doesn't have yet…" and "Only `pr-check --setup`" each start a line. Lines elsewhere in the file are still over 100 columns, but those lines weren't in this diff.

## Notes
- NIT: docs/REFERENCE.md:1368: {docs S low} The `sending`/`done` paragraph could say that a rerun now resends a post that isn't on the issue, when an older verdict or older notes are there. This is optional, because the paragraph's claim that a stopped run "writes nothing twice and finishes" is still true.
- Done well: the new `cmd_readiness()` comment says why a base this clone lacks isn't setup's to ask. The `land_facts` docs now say that such a base needs no pull request.
- Read: AGENTS.md (the sections on setup and readiness), `docs/CONTRIBUTING.md` (the `land_facts` bullet), `docs/REFERENCE.md` (the register paragraph), the `cmd_readiness` diff, and the test names in `tests/test_readiness.py`. I ran no tests. The gate is the script's.
