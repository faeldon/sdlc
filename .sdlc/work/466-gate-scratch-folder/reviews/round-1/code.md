VERDICT: PASS

## Notes
- This is a Tier 1 change, so there is no `spec.md`. I reviewed the diff against the Outcome bullets in `intent.md`, and each one has code.
- **Behaviour:**
  - `check.sh` refuses a bad `SDLC_SCRATCH` with exit 2 after the argument check and before ruff.
  - A good one exports `TMPDIR`.
  - Unset or empty changes nothing.
  - The environment is passed through, as the Outcome asks, so neither `factory.py` nor `sdlc.py` needed an edit.
- **Tests:** the three cases are tested against a copy of the real `check.sh` with stub `uv` and `claude`, so they run no suite. The stub `uv` records the temp folder Python resolves under the environment each step gets, which is what pytest's `tmp_path_factory` uses.
- **Gate:** I read the round-1 gate record (`GATE: PASS`, `Scope: round`) and ran no commands.
- **Docs:** CONTRIBUTING's *A scratch folder for the suite* uses placeholders only, covers all three platforms, and says the variable is this repo's own. Whether the docs are otherwise still true is the docs reviewer's call.
- **Open question:** the exit code is 2, matching the argument refusal, and the test pins it.
- **Open question:** the test runs `check.sh` with `uv` and `claude` stubbed on `PATH`, not a stub script.
- NIT: check.sh:27: `-w` is true for root even on a read-only folder, and it doesn't check execute permission, so a folder that passes can still fail later at pytest's mkdir. The failure is still visible, so this is minor. {robustness S low}
- NIT: tests/test_round_gate.py:150: `_scratch_run` is a shared helper, but only the new tests use it; naming it for 466 in its docstring would help. {style S low}
