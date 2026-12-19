VERDICT: PASS

The spec's scenario now clears in a test. A fit gate waits on cores ahead of a nested check, and the check is admitted at once with no wait. The gate starts only after the command's hold ends.

## Notes
- **Change:** `take_plan()` in `plugins/factory/scripts/factory.py` and the pinned copy in `scripts/factory_records.py` now skip a ticket ahead whose `cause` is `cpu` when `strict`. A non-nested step still waits behind that gate (370 D1).
- **Cores logic:** the diff does not touch `_cpu_busy()` or `_waiting_cores()`. `test_a_nested_check_never_waits_on_cores` passes anyway. With a command hold of 5.8 cores live, the nested check was admitted by fit, took one reading and printed no "waiting for cores" line. The Approach's cores edits turned out not to be needed, and the Outcome's cores bullet is met without them.
- **Open question:** the intent's open question (how a check finds its own session's hold) therefore needs no answer.
- **README:** the factory README gained a sentence on the exception.
- **Gate:** I read the gate record, `build/round-1.gate.md`. It is PASS, scope round, and I did not rerun it.
- **checks.md:** the change has none, so there is nothing to read or expect.
- **Spec:** the change is Tier 1 and has no `spec.md`. The closest path is the tests, and I ran those.

## Evidence
```
$ uv run --group dev pytest tests/test_machine.py -q -n 2 -k "nested or deadlock"
$ uv run --group dev pytest tests/test_modules.py tests/test_gate_queue.py -q -n 2
```
