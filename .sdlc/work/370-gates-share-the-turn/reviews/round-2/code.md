VERDICT: PASS

## Notes

All three changes kept from round 1 were made:
- **The `turn` guard:** it is now `turn = not (kind == "gate" and cores is not None and held == 0)`, and `test_only_a_gate_admitted_by_fit_skips_its_turn[accept|agent]` covers it.
- **The README parenthesis:** both the behaviour and docs findings are on the same line, which now reads "(one gate on its fixed weight at a time by default)". `checks.md` R11 covers it.

I found nothing Critical or Required in the D1 rework (`take_plan()` and its copy in `factory_records.py`).

Nits:
- NIT: plugins/factory/scripts/factory.py:5049: `# fmt: skip` on `_take_ticket()`'s signature only keeps a hand-packed parameter list; drop it and let ruff format the signature {style S low}
- NIT: plugins/factory/README.md:313: the edited paragraph wasn't rewrapped, leaving this line (and the `gate_jobs` comment at line 856) much longer than its neighbours {style S low}
- NIT: plugins/factory/scripts/factory.py:5013: a fit gate waiting for cores now holds back its `weight` slots past the turns plus a free turn, one slot more than before 370, when the turn was part of its weight. A step behind it that only just fits therefore waits. Claiming the turn as one of the `weight` slots would restore the old footprint, in both copies {robustness S low}

**Done well:**
- The D1 fix is small and applies at the same point as the ticket's claim, so the `strict` rule covers it without a second condition.
- Its tests run on both modules and include the negative causes (`slots` and none).
- The end-to-end test reproduces a landing gate waiting for cores with a gate that has no history behind it.

**What I ran:**
- `uv run --group dev pytest -q -n 2 tests/test_machine.py -k "only_a_gate_admitted or fit_gate_waiting_on_cores or never_starts_ahead_of_a_fit or with_the_turn_held_still or weight_copies"`: 11 passed.
- I did not run the gate. `build/round-2.gate.md` records PASS with `Scope: round`; its test count is not in the part I read.
