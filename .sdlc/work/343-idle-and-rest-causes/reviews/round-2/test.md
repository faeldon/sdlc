VERDICT: PASS

## Notes

- NIT: tests/test_metrics.py:2139: `test_every_lead_cause_field_is_documented` searches all of REFERENCE.md, but R11 names its *Metrics* section; cut the text to that section first {tests S low}
- NIT: tests/test_retro.py:3022: the `_lead_text(plain) == _lead_text(before)` assert compares an empty `idle_causes` with a missing one, which render alike; assert the expected sentence text instead {tests S low}

**The kept change is done.** `test_close_splits_a_factory_changes_idle` now has a second case, opened at `2026-10-01T10:25Z` with the `IDLE_ASKED` dialog, in its own repo. It asserts `idle=10`, `idle_asked=0`, `idle_decide=5`, `idle_gate=2`, `idle_slot=1` and `idle_rest=2`. Without the `max(first, opened)` clamp the split would start at 10:00 and count the 10:22 to 10:25 dialog as `idle_asked=3`, so the case would fail. The builder reports it did fail that way with the clamp removed; I didn't repeat that, since I edit no code.

**The rework is otherwise sound.** The added `opened` argument of `_idle_shipped()` defaults to 09:00, so the R5 and R6 tests keep their old setup.

**checks.md:** the change has none, and no requirement needs one.

**Gate record** (`build/round-2.gate.md`): `GATE: PASS`, attempt 1, `Verdict: PASS`, `Exit: 0`, `Scope: round`, `Tree: unchanged`. The lines I read show no pytest count.

**What I ran:** `uv run --group dev pytest -q tests/test_archive.py -k idle` gave `3 passed, 186 deselected in 51.33s`.
