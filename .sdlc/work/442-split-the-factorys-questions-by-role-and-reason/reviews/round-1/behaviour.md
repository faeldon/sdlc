VERDICT: PASS

I found no failure. The change does what the spec says, as far as the named tests exercise it. I did not run the retro against a real repo's history.

## Notes
- **Gate:** the gate record `build/round-1.gate.md` says PASS, from `./check.sh` with exit 0. I did not rerun the gate.
- **End-to-end path:** the spec names no command a person would run beyond `retro`, so I ran the nearest tests that exercise it.
  - These cover R1–R13: the reason in every shape, the reason line under its ledger line, the readers ignoring it, `autonomy_counts()`'s splits, old ledgers reading as before, the retro's `autonomy.asked` keys and the report line, the `RECORD_NAMES` pins, and the instruction-row check.
  - All 83 selected tests passed.
- **checks.md, "Reasons are taught and described":**
  - I did not run it. I read its `sh` block and ran an equivalent grep over the same files and strings, which printed nothing missing. So I expect the check to exit 0.
  - The block covers the builder and seven reviewer prompts, the factory README, the `factory.py` docstring and `docs/REFERENCE.md`.
- **Not run:** nothing was left unrun.

## Evidence
```
$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_retro.py tests/test_factory_decisions.py tests/test_supervisor.py tests/test_modules.py -k "reason or autonomy or ledger or instruction or row_of or pin or questions"
```
