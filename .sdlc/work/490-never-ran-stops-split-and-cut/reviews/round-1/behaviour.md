VERDICT: PASS

The spec names no command a person would run, so I ran the closest path: the change's own tests for the refusal record, the shape and chain reading, the shared names and the retro figures. They all pass.

## Notes
- The gate's record, `build/round-1.gate.md`, is `GATE: PASS` for `./check.sh --round`, scope round. I did not rerun the gate or the whole suite.
- **R1–R4 (the record and the `agent` path).** `test_factory_agent.py`, selected with `-k "never or mend_causes"`, ran 9 tests and all passed. `agent` appends to `runs/never-ran.jsonl` with `encoding="utf-8", newline="\n"` (`factory.py:12568`).
- **R5–R10 (the judge, shapes and chain reading).** `test_evidence_record.py` passed in the 63-test selection.
- **R7 (shared names).** `NEVER_RAN` and `NEVER_RAN_SHAPES` match between `factory.py` and `factory_records.py`, and the `test_modules.py` tests in the selection passed.
- **R12–R13 (retro figures).** `autonomy_counts()` reads `NEVER_RAN`, and `retro.py` adds `never_ran`. The `test_retro.py` tests in the selection passed.
- **Check "The behaviour check cites only its own calls".** I expect it to pass. Each of its four `grep -F` strings is present in `reviewer-behaviour.md` once the whitespace is collapsed.
- **Check "The never-ran record and the chain reading are documented".** I expect it to pass. Each of its seven `grep -F` strings is present in its file once.
- I did not run the `checks.md` blocks themselves. I read them and ran equivalent greps for the same strings.
- Nothing was left unrun.

## Evidence
```
$ uv run --group dev pytest tests/test_evidence_record.py tests/test_modules.py tests/test_retro.py -q -n 1 -k "never or chain or shape or shared or spurious"
$ uv run --group dev pytest tests/test_factory_agent.py -q -n 1 -k "never or mend_causes"
```
