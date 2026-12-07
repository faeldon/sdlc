VERDICT: CHANGES

- CHANGE: [correctness] scripts/factory_records.py:1109: `pipeline_counts()` sets `accepts` to every attempt in `build/land-accept.md`. `precheck` now writes there too (PASS, FAIL and held). The retrospective's `landing.accept_stops` (`scripts/retro.py:1300`) would therefore count one "stop for the person" for nearly every factory change with checks, although nobody was stopped. That inflates the figure this change is meant to reduce, and makes `docs/REFERENCE.md:1578` ("each a stop for the person") false. Fix: have `precheck`'s attempts, run and held alike, carry a marker line in the record (for example `By: precheck`, written through `_write_accept()`), and leave those out of `accepts`. Add a test with one precheck attempt and one landing attempt that expects `accepts == 1`, and say in REFERENCE.md that a precheck attempt isn't counted.
- CHANGE: [correctness] scripts/metrics.py:1811: the five `wait_*` fields don't always add up to `ready_wait`. Each of the first four is rounded to minutes on its own, and `max(0, …)` hides the overflow. For example, `ready_wait` of 120s with checks, asked and train at 40s each writes `ready_wait=2 wait_checks=1 wait_asked=1 wait_train=1 wait_slot=0 wait_rest=0`, which sums to 3 (I ran `lead_trailer()` with those values). This breaks R2, R3, the intent's Outcome and the new docstring and REFERENCE.md text, and it skews the retrospective's shares on short waits. Fix: round cumulatively, so each field is `_minutes(running total through this cause) - _minutes(running total before it)` and `wait_rest` is `ready_wait` minus the rounded running total through `slot`, never negative. Add this case to `test_lead_trailer_writes_the_split_after_ready_wait`.

## Notes

- NIT: scripts/factory_records.py:1272: `train_spans()` leaves a `began` with no end open until every later close, even after a later train has begun. Only one train can be under way, so a lost end row (`_log_train()` swallows `OSError`, or the state file is removed by hand) would put all later changes' waits under `train`. End an open span at the next different `began` {robustness S med}
- NIT: plugins/factory/skills/build/SKILL.md:719: the new `precheck` paragraph has a line well past the wrap width of its neighbours {style S low}

**Done well**
- `ready_split()` is pure, and its test covers overlap, clipping and the slot cap.
- `precheck` shares `_accept_attempt()` and `_write_accept()` with `accept`, so there is one vouched writer.
- It records no landing step.
- A held, failed or stale record reads as "not passed" everywhere I traced it, and `test_a_failed_held_or_stale_precheck_lands_as_today` covers all four cases.

**What I checked**
- I read `build/round-1.gate.md`: `./check.sh` passed with exit 0 and the tree unchanged. The tail I read shows no test count.
- I ran no tests and not the gate. The one command beyond reading was a direct call to `metrics.lead_trailer()` to confirm the rounding finding.
- D1–D3 are open defaults, and I reviewed against them.
