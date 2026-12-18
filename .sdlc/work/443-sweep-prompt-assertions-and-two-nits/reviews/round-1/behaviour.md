VERDICT: PASS

The change did what the intent says in the places I could run. The named tests pass: 265 passed across `test_prompt_paths.py`, the machine-doc test, `test_stalled.py`, `test_factory_seed.py` and `test_factory_decisions.py`. I read the diff for the `run_mode()` helper. The script, `status` and the board all call it, so they derive `mode` the same way.

- FINDING: The builder reports that the intent's premises are narrower than stated. Only four register-id guards could clash with a slug, and none was red. The `mode` nit never caused a disagreement, because `status` already used the same `runs/` rule. The work is preventive, not a fix, and I agree with that reading.
- FINDING: The builder's open decision is to test `run_mode()` with a `runs/` folder removed, not with a non-factory `runs/` folder. The intent's constraint that `status` output stays as it is supports this. It is the builder's `[default: spec]` call and I leave it open for the landing.

## Notes
- This is a Tier 1 change, so it has no `spec.md` and no `checks.md`. The end-to-end path is `status`, so I ran the closest check I could: the change's own tests. My first end-to-end try, `status --stalled --json`, failed: `--stalled` isn't a `status` flag in this script. The stalled JSON is reached through a different route, and the tests cover it (`test_status_json_and_the_board_read_mode_as_status_does`).
- The gate record `build/round-1.gate.md` is PASS (`./check.sh`, exit 0). I did not run the gate again.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_prompt_paths.py tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_stalled.py tests/test_factory_seed.py tests/test_factory_decisions.py
```
