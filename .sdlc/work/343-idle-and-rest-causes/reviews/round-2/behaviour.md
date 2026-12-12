VERDICT: PASS

The rework made the change kept from round 1. `test_close_splits_a_factory_changes_idle` now also covers a change opened at `2026-10-01T10:25Z` with only the `IDLE_ASKED` dialog. It asserts `idle=10`, `idle_asked=0`, `idle_decide=5`, `idle_gate=2`, `idle_slot=1` and `idle_rest=2`, exactly as asked. I found nothing to change.

## Notes

- **Checks:** the change folder has no `checks.md` or `decisions.md`, so there is no acceptance check to predict.
- **Scope this round:** the rework touched only `tests/test_archive.py`. I ran the close tests for the idle and ready-wait splits again, and all 6 selected tests passed. I didn't repeat round 1's replay of past closes.
- **Gate:** `build/round-2.gate.md` records a pass with `Scope: round`. The full `./check.sh` in the spec's Verification is left to the landing's gate, and I didn't run it.
- **Mutation not repeated:** the builder reports that replacing `max(first, opened)` with `first` makes the new case fail. I didn't try this myself, since I edit no files.
- **Not run:** the spec's three checks for the person need a later real close and retrospective.

## Evidence

$ uv run --group dev pytest -q tests/test_archive.py -k "idle or ready_wait or no_split_without_events or before_the_times"
