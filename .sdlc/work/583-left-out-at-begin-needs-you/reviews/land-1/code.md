VERDICT: PASS

The merge keeps both sides' work. 580's `out["to_resolve"]` and `kept` handling is intact. 583's `_record_left_out` reads only `left`, so the two don't overlap. I found no conflict markers or lost lines in the landing diff.

- **Scope:** the change meets the intent. `train --begin` now writes an `eject` stop with `AFTER: begin`, and a `refusal` row in `runs/ejections.jsonl`, for each change it leaves out. `needs_of()` words that stop from its problem, so it shows under Needs you. The build's `decision.md` records the narrowing to begin's stop only (D2) as the person's call. It also records that the Landing pointer drops its mark when the change has a need. I raised neither again.
- **`_record_land`:** the new `after` parameter applies only to `stop` and `eject`, and other steps still clear it. The change keeps the prior fallback when `after` is `None`, and a rerun rewrites the stop with the newest reason.
- **Tests:** these cover the new behaviour.
  - `test_a_change_left_out_at_begin_records_its_stop`: a refused begin records nothing, a left-out change gets the `begin` stop over a stale `recheck`, and the ejections row has cause `refusal`.
  - `test_a_stop_at_begin_names_its_way_on`: the need wording, with commas turned to `;`.
  - `test_a_change_left_out_at_begin_needs_you`: the board and `status` while the loop runs, at both `test` and `shipped`, and the need going once a later step is recorded.
- **Gate:** `build/land-1.gate.md` reads PASS (`./check.sh --remote`, exit 0).

## Notes
- NIT: `scripts/sdlc.py:8887`: `.replace(", ", "; ").replace(",", ";")` could be one `.replace(",", ";")` that keeps spaces as they are, since `, ` becomes `; `, so the first call only adds `;` plus a space. The two calls give the same result either way, because the second only sees bare commas. {style S low}
- NIT: `tests/test_land.py`: no test runs begin twice for the same change to check that the newest stop replaces the first (the build's F2). {tests S low}
- Done well: the stop reuses the existing `eject` record, so core's rules and the `runs/land-step.md` contract stay unchanged. The tests cover a refused begin and a stale earlier step.
- I ran no tests; I read the gate record and the diff.
