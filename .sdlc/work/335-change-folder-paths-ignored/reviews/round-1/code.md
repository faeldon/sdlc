VERDICT: PASS

## Notes

I found no Critical or Required issues. All 15 requirements have code, and each is covered by a test.

- `ship`'s check runs before its first write (`_tick_confirmed`, the stamp and the staging).
- `landing.py` is untouched.
- The new git call passes `env=git_env()` and `encoding="utf-8"`.
- `sdlc.py` names no factory record literally.
- The outside-git skip is already on the ledger as the open default D1, and I don't raise it again.

- NIT: scripts/sdlc.py:9034: `seed_command()`'s docstring still says `/sdlc:setup` is named "while `.sdlc/work/` is ignored", but `next_up()` now passes `ignored=True` for an ignored part of a change's folder too; say both {docs S low}
- NIT: scripts/sdlc.py:963: `_ours()` accepts only the top-level names in `PROBE_PATHS`, so the plugin's own `decision-<n>.md` (a restarted run's archived decision) is never checked at ship, and a rule matching only that file would drop it. This follows R9's wording; matching it too would close the gap {robustness S low}
- NIT: scripts/sdlc.py:744: when `.sdlc/work/` itself is ignored, `config` warns twice, adding a second warning about `000-probe` paths. `new`, `vet` and `readiness` give today's message alone; append the second warning only when `ignored` is false {robustness S low}

**Done well**
- One reader and one message serve every caller.
- Ship checks both the files on disk and the fixed probe list, so it also catches a rule on a record the landing amends in later.
- Dotfiles are left alone, so a `.DS_Store` rule never blocks a ship.

**Tests and commands run**
- `uv run --group dev pytest -q tests/test_folder_ignores.py`: 14 passed.
- `uv run --group dev pytest -q "tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record"`: 1 passed.
- I read the gate record `build/round-1.gate.md`: PASS, exit 0, `Scope: round`. The part of its output I saw shows no test count.
