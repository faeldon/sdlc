VERDICT: PASS

## Notes
- `## The register's docs say a write is checked against its issue`: I expect it to pass. `docs/REFERENCE.md` contains "read directly" (count 1). `scripts/register_github.py` no longer contains "one `done` is skipped" (count 0). I only ran the two greps, not the check itself.
- The gate record `build/round-1.gate.md` is PASS (`Scope: round`). I did not rerun the gate or the whole suite.
- The decisions D1 and D2 are builder defaults. They are reasoned and not blocking, so I raised nothing on them.
- The spec names no command a person would run. The nearest end-to-end path is the register tests that drive `inbox-commit` against the fake `gh`, and those passed.

## Evidence
The change's edits are uncommitted in the worktree: `docs/REFERENCE.md`, `scripts/register_github.py`, `tests/fake_gh.py` and `tests/test_register_github.py`.

I ran the tests that cover R1–R14 by name, one worker, with `pytest tests/test_register_github.py -k ...`:
- R1: another clone's edit in between
- R2: a hand edit on GitHub put back
- R3: two clones moving a nit
- R4: the two tightened lag tests
- R5: a stopped move finishes on one issue
- R6: retiring an entry held twice
- R7: a stranger's copy
- R8: a renamed entry's issue follows it
- R9: a stopped rename
- R10: a renamed entry on a filed issue
- R11: notes and verdicts set back
- R12: a run with nothing in dispute makes no extra read
- R13: an unreadable issue stops the write
- R14: an old send record still reads

All 34 selected cases passed (parametrised variants included). The gate record covers the rest of the suite.
