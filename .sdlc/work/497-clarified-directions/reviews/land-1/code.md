VERDICT: PASS

The landing resolution is sound. I read the conflicted code in `factory.py`, `factory_records.py`, `sdlc.py` and `board.py` in the diff against `41503de`. Both sides' keys are kept: `name` from the base side and `clarified_from` from 497. I found no leftover conflict markers outside the test fixtures that write them on purpose. `read_instructions()` and `instruction_state()` match in `factory.py` and `factory_records.py`, so the pinned copies agree. `instruction_line()` prints `clarified from:` before `how to check:`. `cmd_instruct()` removes all four instruction files after a write.

## Notes
- I did not rerun any tests. I relied on the builder's reported runs in `build/land-1.md` and on the earlier review rounds, which already covered 497's own code.
- Done well: `_tell_from()` and `_instruction_from()` refuse every mismatch before anything is written. Each refusal says how to fix it. `tell --clarified` puts the sub-line last in the finding's indented run and stops at a blank line.
- NIT: `plugins/factory/scripts/factory.py:7915`: `_instruction_from()` allows a multi-line from-file, while `_tell_from()` refuses one. Pick one rule or say why they differ. {robustness S low}
