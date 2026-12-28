VERDICT: PASS

I found no Critical or Required findings. I reviewed the diff against `intent.md`; the change has no `spec.md` or `plan.md`.

## Notes

- **Requirements covered:**
  - `named()` now reads the remote gate's failures block when it is there. It returns the ids in order, once each, whatever the shard summaries say.
  - A cut block, an `ERROR` line, a ruff finding, a `Would reformat:` line, or no `FAILED` line each name none, each with its own reason.
  - A tail with no block is read as before.
  - `--failed --remote` needed no change: `remote_gate.py` already calls `failed_gate.named()` (line 888).
- **Tests:** `tests/test_failed_gate.py` has one test shaped like 599's land-1 tail, five refusal cases, a no-`FAILED` case, and a test that `remote_gate.summary()` opens with the header `named()` looks for. Each can fail without the code; the builder broke the code to show it.
- **Contract:** the refusal patterns in `UNNAMED` match the ones `remote_gate.SUMMARY_LINE` collects (`ERROR `, `ERROR: `, `Would reformat: `, `path:line:col: CODE`). So an error or lint line the remote gate prints in its block is always refused.
- **Constants:** the header and end line are now `failed_gate.REMOTE_FAILURES` and `REMOTE_RED`, which `remote_gate.py` prints from, so the reader and the printer can't drift apart.
- **Decision D1 (the builder's FINDING):** a shard that fails without printing a `FAILED` line (timeout, crash, coverage failure) isn't in the block, so `named()` could name too few ids. The old single-shard count had the same gap. The builder left the fix out; I agree, because the block can't map ids back to shards. Left for the person.
- **Gate and my runs:** the gate record `build/round-1.gate.md` is PASS. I ran `tests/test_failed_gate.py` alone: 27 passed. I did not run the gate, the whole suite or any `checks.md` section.

I have no nits.
