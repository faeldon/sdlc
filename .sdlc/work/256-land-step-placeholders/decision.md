DECISION: READY

**Why**: `_record_land()` now passes each problem through `_placeholders(p, root)`, as the intent's Approach asked. `landing.py` is untouched. The new test checks the exact marks, the repo's `forbidden()` scan, and that `read_land_step()` reads the lines back. All three round-1 reviewers returned PASS, and the gate record shows `GATE: PASS`. The reviewers found nothing to change, and there is no `decisions.md` and no open default.

**Open items**
- None. No CHANGE is unresolved.

**Decisions to confirm**
- None. There is no blocking decision and no open default.

**For the person at ship**
- Look first at `_record_land()` in `plugins/factory/scripts/factory.py`, and at `tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine`.
- The change touches no published interface.
- Two reviewers ran only the new test; none reran the full suite, and I could not check the gate record myself. It rests on the reviewers' reading of `build/round-1.gate.md`.

- IMPACT: patch — a landing's stop record no longer carries this machine's absolute paths, so the change only makes the factory's output cleaner.

- UNDONE: pre-existing: plugins/factory/scripts/landing.py:1846: `plain` there is the `refusals` value from `closed`. If that value were ever a plain string rather than a list, `_record_land()` would iterate it character by character. I did not check what `closed` returns, so this is only a possible problem, and not part of this change. → seed: Check that `closed`'s `refusals` is always a list before `_record_land()` iterates it
