VERDICT: PASS

## Notes

- No findings. The rework to `tests/test_evidence_record.py` adds the `Bash` case my round 1 nit asked for, so I don't raise that nit again. `test_a_call_the_stream_marks_as_never_run_is_refused` and `test_a_marked_refusal_is_cited_as_refused_through_the_record` are each parametrised over `PowerShell` and `Bash`, which pins D1's decision that both tools read the marker the same way.
- Done well: `_marked` takes the tool as a parameter, so both shells share one stream shape. The `Bash` case also covers the unmarked control and citation through the written record, not only `_refused()`.
- Ran: `uv run --group dev pytest -q tests/test_evidence_record.py -k "marked or powershell"`, 8 passed.
- Gate: read `build/round-2.gate.md`, PASS (`./check.sh`, exit 0). I didn't run the gate.
