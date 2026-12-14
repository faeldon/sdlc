VERDICT: PASS

## Notes

All the changes kept last round were made:

- **Mix note with no shared class:** `mix` is now None in that case. `_mix_text` says it can't be told whether the machine mix made the move, and keeps each window's shares. Case (e) covers it.
- **Wait and use sub-lines:** the Speed text test now has rows on two classes. It asserts both kinds of sub-line and the "CPU s per run" text.
- **The other test findings:** the tests now check real `cores` and `mem_gb` values and record any subprocess call. They also pin the SHA-256 input and cover the one-group guard both ways.
- **The two `REFERENCE.md` fixes:** both are in.

I found nothing the rework broke.

**Directions R1 and R2.** `decisions.md` D1 is answered "follow R2 over R1", meaning the spec's R2 over both directions. I reviewed against that answer and raise nothing on it.

**Nits**
- NIT: scripts/retro.py:1614: each `use` group under `by_class` has `changes` but no `n`, unlike the pooled step, so a reader can't tell how many changes of that class could have run it {robustness S low}
- NIT: scripts/metrics.py:1750: a tie rounds down, so 24 GB and 16 GB machines with the same cores and arch share a class, as do 48 GB and 32 GB. This follows "nearest power of two", but neither the docstring nor REFERENCE says which way a tie goes {docs S low}

**Done well**
- Making `mix` three-valued (True, False, None) is better than guessing. The first retrospective after this lands will not blame the machine mix for a slowdown it can't compare.

**What I ran**
- `uv run --group dev pytest -q -n 2 tests/test_retro.py -k "mix or speed_text or by_machine or per_core"`: 7 passed.
- I did not run the gate. `build/round-2.gate.md` records PASS with `Scope: round`, so the full suite still runs at landing.
