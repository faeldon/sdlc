VERDICT: PASS

## Notes
`checks.md` doesn't exist for this change, so there are no acceptance checks to read.

I ran only `tests/test_failed_gate.py` and one hand-built record. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, `Scope: round`), and I didn't rerun it.

## Evidence
- **Named tests.** `pytest tests/test_failed_gate.py -n 0` gave 27 passed. These include the new remote-block cases from the intent: a tail shaped like 599's land-1, the cut block, the `ERROR` line and the ruff finding.
- **End-to-end path.** I wrote a red gate record by hand in a scratch directory, so nothing in the repo changed. Its tail held:
  - one shard's `1 failed` summary;
  - a stray `FAILED` line;
  - the remote gate's failures block, with three `FAILED` lines, one of them a duplicate;
  - the `Remote gate red (…)` line.
- I ran it with `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT=1` through `python tests/failed_gate.py`, the helper `check.sh --failed` calls. It exited 0 and printed "running pytest alone, on the 2 test ids attempt 1's remote failures block names". So the ids are deduplicated and taken from the block, whatever the shard summary says.
- Under the old reading, `1 failed` against several `FAILED` lines would have named none.
- **Shared constants.** `remote_gate.py` imports `failed_gate` and prints `failed_gate.REMOTE_FAILURES` and `failed_gate.REMOTE_RED`, so the header and end line can't drift apart. Its `--help` still loads.
- **`check.sh` wiring.** `--failed --remote` still asks `failed_gate.py` first and runs `remote_gate.py run --failed` when ids are named. The diff only changes a comment there. The local fallback is unchanged.
