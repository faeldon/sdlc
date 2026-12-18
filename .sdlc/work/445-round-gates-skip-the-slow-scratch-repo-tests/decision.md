DECISION: READY

**Why:** Every Outcome has a test. All five round-1 reviews are `VERDICT: PASS` with no `- CHANGE:` findings. The intent's *Affected* section names `check.sh`, so editing it is covered. The landing gate still runs the full `./check.sh`, so a left-out test only delays a fault. Only minor nits remain, and none of them would make a later run stop. No `notes.md` exists, so there are no undone items.

**Open items:** None.

**Decisions to confirm:**
- SETTLED: D1: The intent's Outcome fixes the trigger list. `tests/round_gate.py` lists the extra modules as `UNTRIGGERED`, and `test_every_load_of_a_left_out_file_is_named` enforces that list. The code and security reviewers passed it, and a fault only a skipped test would catch is caught by the landing's full gate.

**For the person at ship:**
- Look first at `check.sh`. Its `--round` flag and its fail-closed handling of unknown arguments are in the diff, and a plain `./check.sh` must stay the full gate.
- Look next at `tests/conftest.py` and `tests/round_gate.py`, which hold the deselection hook and the trigger map.
- The change adds no published interface.
- Minor nits, all low value, none carried:
  - `left_out("")` treats an empty `SDLC_CHANGED` as nothing changed. The security review found the factory falls back to the full `check` in that case.
  - The end-to-end test shells out to `pytest --co`.
  - The CONTRIBUTING wording.
- The `--round` path was never run through a gate, because the base branch had no `round_check` when round 1 gated. The tests cover it by running `pytest --co` under `--round`.

- IMPACT: none — this only changes which tests this repo's own build-round gate runs. Nothing a host or a release holder receives changes.
