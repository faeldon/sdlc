VERDICT: CHANGES

- CHANGE: [correctness] scripts/retro.py:1502: When no class ran in both windows, `moves` is empty, `followed` is False and `mix` comes out True. That is what happens in the first retrospective after this lands, because every older `Close` commit is "unknown". I ran `_mix_notes` with a previous window of `{unknown: [100, 100]}` and a current one of `{aaaa1111: [100], unknown: [200, 200]}`. It printed "100% slower than the last window, from the machine mix: no class moved as much (none ran in both)". The slowdown there is entirely in the unknown group, so blaming the mix is a guess. When no class has a move in both windows (every value in `moves` is None, or `moves` is empty), don't set `mix` True. Have `_mix_text` say that no class ran in both windows, so it can't be told whether the machine mix made the move, and keep the shares. Add that case to `test_a_trend_from_the_machine_mix_is_named`.
- CHANGE: [correctness] scripts/retro.py:2813: R13 asks for a sub-line per group under each wait and use line, but no test would fail without them. `_mixed()` writes no wait or use rows, and no test in `tests/test_retro.py` asserts the wait sub-lines, the use sub-lines (line 2833) or the "CPU s per run" text from `_per_run`. Extend `test_the_speed_text_names_classes_and_the_mix` with `runs/machine-waits.jsonl` and `runs/machine-use.jsonl` rows on two classes, and assert all three.

## Notes

**Directions R1 and R2.** The CPU model and OS name are not in the class hash. `decisions.md` D1 is answered "follow R2 over R1" (the spec's R2 over the two directions), so I reviewed against that answer and raise nothing on it. D2 and D3 are already open defaults, and I have nothing to add to them.

**Nits**
- NIT: scripts/retro.py:1614: each `use` group under `by_class` has `changes` but no `n`, unlike the pooled step, so a reader can't tell how many changes of that class could have run it {robustness S low}
- NIT: scripts/metrics.py:1750: a tie rounds down, so 24 GB and 16 GB machines with the same cores and arch share a class, as do 48 GB and 32 GB. This follows "nearest power of two", but neither the docstring nor REFERENCE says which way a tie goes {docs S low}

**Done well**
- Keeping `class=` as raw text in `parse_trailers()` is right, and it is tested with a leading-zero class.
- Each machine fact fails on its own, and the failure test checks that every other trailer line is unchanged.

**What I ran**
- `uv run --group dev pytest -q tests/test_retro.py -k "mix or speed_text"`: 6 passed.
- A short `python -c` call of `_mix_notes` and `_mix_text`, which gave the output quoted in the first finding.
- I did not run the gate. `build/round-1.gate.md` records PASS with `Scope: round`, so the full suite still runs at landing.
