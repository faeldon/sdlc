The tests pass. My full `retro` run on the repo's own history was too slow and was moved to the background, so I'm not using it as evidence. I'm writing up the verdict from the tests.

VERDICT: PASS

The new splits behave as the intent says. The 17 retro tests selected on `approval` or `rework` pass. They cover the five approval classes, autopilot kept apart from `auto` and `person`, rework links counted under the reworked change, and a young version shown as `not_yet`. I read the diff of `scripts/retro.py` against the Approach:
- `_approval()` and `APPROVALS` return `person`, `auto`, `autopilot`, `shipped` or `unrecorded`, never guessed.
- `bugs.rate.window.by_approval` sits beside `by_way` and `by_hand`.
- `process.rework` gains `by_approval` and `by_version`. `_version_split()` is shared with `_version_rates()`, so the horizon rule is not copied.
- The report renders both new tables.
- `_declared_links()` was pulled out of `_rework()` without changing what it does.

## Notes
- `checks.md` doesn't exist for this change (Tier 1), so there is nothing to read or predict.
- The gate record `build/land-1.gate.md` is `GATE: PASS` with exit 0. I did not run the gate again.
- I did not see the new tables on a real report. `sdlc.py retro` on this repo's full history ran past the 420 s foreground limit and was moved to the background. The harness cut it off, and the 1009 bytes it wrote showed none of the new tables. I take the tests, which build scratch histories, as the end-to-end evidence.
- D1 to D3 in `decisions.md` are all settled, so I raised no decisions.

## Evidence

```
$ uv run --group dev pytest tests/test_retro.py -q -k "approval or rework" -p no:cacheprovider
```
