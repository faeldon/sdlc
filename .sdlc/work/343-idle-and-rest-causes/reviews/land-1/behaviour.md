VERDICT: PASS

The change's end-to-end path does what the spec says after the rebase onto `770e58ac`. I found nothing to change.

## Notes

- **Checks:** the change folder has no `checks.md` or `decisions.md`, so there is no acceptance check to predict.
- **Gate:** `build/land-1.gate.md` records a full `./check.sh` pass on the rebased build. That is the spec's first Verification command, so I didn't run it again.
- **Named tests:** the 21 tests my `-k` filter picked from the spec's four test files pass. They include the real-close tests for the idle and ready-wait splits.
- **Drift:** `breaking`, `refresh` and `report` are all empty, as the spec expects.
- **Replay over past closes:**
  - For 168 past factory closes, the five `idle_*` fields add up to `idle` and the six `wait_*` fields add up to `ready_wait`. No field is negative, and `idle` is within a minute of the value recorded at close.
  - On the history as it is, the old and new `lead_view()` give the same ready causes and the same report text, and `idle_causes` is empty.
  - With the last five lead lines swapped for new-form ones, the report adds "Idle by cause (of 5): …" after the ready sentence.
- **Limit of the replay:** it passed only a stand-in event with no `answer` events, so `asked` is 0 in its idle figures. The close tests cover that cause.
- **Not run:** the spec's three checks for the person need a later real close and retrospective.

## Evidence

$ uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py -n 4 -k "idle or decide_waits or round_gates or answer_tasks or ready_split or ready_wait or ready_causes or lead_trailer or lead_shares or cause_field or no_split_without_events or before_the_times"
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --group dev python <tmp>//tmp.INoRCadyFt/e2e.py "$PWD" <tmp>//tmp.INoRCadyFt/base
