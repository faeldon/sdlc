VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:5592: R1 says `turn: false` is written only for a `gate` the cores check governs, and every other ticket gets `true`. `turn = not (cores is not None and held == 0)` never looks at `kind`, so an `accept` or `agent` step admitted by fit also writes `turn: false`. Slot picking is unaffected today because `slot_pick()` ignores `turn` for those kinds, but the ticket says something the spec rules out. Fix: after `kind` is normalised, use `turn = not (kind == "gate" and cores is not None and held == 0)`. The spec's Design line gives the shorter expression, but R1 is the requirement. Add a test in `tests/test_machine.py` where an `accept` and an agent step admitted by fit write `turn: true`. No current test would fail without the guard.

## Notes

- NIT: plugins/factory/scripts/factory.py:5049: `# fmt: skip` on `_take_ticket()`'s signature only keeps a hand-packed parameter list; drop it and let ruff format the signature {style S low}
- NIT: plugins/factory/README.md:313: the edited paragraph wasn't rewrapped, leaving this line (and the `gate_jobs` comment at line 856) much longer than its neighbours {style S low}

**For the docs reviewer:** `plugins/factory/README.md:306` still says "(one gate at a time by default)", which is no longer true for gates admitted by fit. R11's list doesn't include this sentence.

**Done well:**
- The skip is decided once, and it is flipped back together with the weight on the mid-wait fallback.
- The copies in `factory_records.py` changed in step, and the copy test now compares both `turn` values.
- `read_ticket()` treats anything but a JSON `false` as needing a turn, so the hand gate and older writers behave as before.

**What I ran:**
- The `checks.md` R11 block, run through `sh -c`: exit 0.
- `uv run --group dev pytest -q -n 4 tests/test_machine.py -k "370 or turn or fit or gate"`: 64 passed.
- I did not run the gate. Its round-1 record says PASS with `Scope: round`.
