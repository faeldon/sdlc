I'm reviewing change 665. I've read the spec, the build report, a green gate record and the diffs to `machine_pool.py` and `run_records.py`. I found no blocking problem, so I'm giving the verdict now.

VERDICT: PASS

- DECISION: [default: spec] `urgent_by` stays None for a `land` ticket. The builder's default stands, but R12's literal wording differs from it.
  - OPTION: None for `land` — the reason shows only where `urgent` is shown
  - OPTION: `marked` on a land ticket too — matches R12 literally, but describes a level the ticket doesn't rank at
  - WHY: `status` and the board print `urgent_by` only after `urgent`, so a value on a land ticket would never show.

## Notes
- **Correctness:** `slot_wait()` and `take_plan()` share one walk (`_plan_walk`). That makes R4's agreement structural, not only tested.
- **R6/R7:** `in_line` decides the wait before the memory and CPU branches. `cause` and admission are left as they were, which is what R7 asks.
- **R10:** `wait_moved()` limits slots-wait rewrites, and holds are read at most once per `MEMORY_POLL`. A slot poll runs every 0.25 s, so this keeps the hold glob cheap.
- **Tests:** The builder's report says it broke the code to prove each test can fail. I did not rerun those proofs.
- **Evidence:** The gate record (`build/round-1.gate.md`) is green, with `Scope: round`.
- **Report vs record:** The report's full-suite red (`test_static_gate`, load about 45) is the builder's own. I did not check it against `build/round-1.evidence.md`.
- **Tests edited:** The edit to the 355 expected dict is disclosed and follows from R1.
- **Not run:** I ran no tests myself and ran no `checks.md` section.
- NIT: plugins/factory/scripts/machine_pool.py:~689: the CPU branch calls `_live_holds(where)` on every poll that reaches it. It could reuse the `MEMORY_POLL` throttle that `slots_wait` uses. {robustness S low}
- FINDING: Under R5's order, a gate on its turn with the whole pool held reads `turn-held`, never `pool-full`. The builder reported this and it is expected.
- FINDING: 661 hasn't landed. Whichever of 661 and this change lands second must rebase `board.html` and `tests/test_board.py`.
