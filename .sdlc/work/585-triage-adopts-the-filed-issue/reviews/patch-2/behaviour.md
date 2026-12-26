VERDICT: PASS

The round fixes the red landing gate. In `_Run.filed()`, `scripts/register_github.py` no longer passes the `landed` callback that 587 removed from `once()`, so the `TypeError` is gone. The change keeps the old check in 587's form. If the fresh read already shows the kind label, it records the `adopt:` key as `done` first, so no second label edit is sent. If the label isn't there, `once()` runs the edit as normal.

## Notes
- `intent-leaves-its-own-issue-off-closes`: I expect a pass. It greps `skills/intent/SKILL.md`, which this round didn't touch.
- `triage-says-it-adopts`: I expect a pass. It greps `skills/triage/SKILL.md`, which this round didn't touch.
- `reference-names-the-filed-issue`: I expect a pass. It greps `docs/REFERENCE.md`, which this round didn't touch.
- `contributing-names-the-tracker-calls`: I expect a pass. It greps `docs/CONTRIBUTING.md`, which this round didn't touch.
- I did not run the whole suite. `land-2.gate.md` records the gate's earlier red result. The builder reports a passing remote gate (run 51929705132), but I did not check that record.
- The diff also touches factory run records (`runs/`, `plan.md`, and the deleted `land-2.gate.md`). I took these to be the factory's own bookkeeping and did not review them.

## Evidence
- I read the diff against `b8fc22c`. The only code change is `scripts/register_github.py`, in `_Run.filed()`. I also read `once(key, call)` in the same file. It takes two arguments, so the call now matches its signature.
- I ran `pytest -n 1` on `tests/test_register_github.py`, all of `tests/test_intake.py`, and `tests/test_archive.py::test_sync_and_close_keep_the_filed_text`. That covers the 17 failing tests the gate named. Result: 74 passed in 85 seconds.
- The stopped-run test, `test_an_adoption_stopped_part_way_finishes_once`, is in that run and passed. The builder says it fails when the new check is removed.
