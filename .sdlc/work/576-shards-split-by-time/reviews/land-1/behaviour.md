VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change (Tier 1), so there are no acceptance checks to read.
- The intent names no command a person would run. The remote gate needs the GitHub mirror, which I didn't run. I ran the closest path, the change's own tests, and exercised `split()` directly.
- I read the merged diff of `tests/remote_gate.py` against the intent. The 572 and 576 changes sit together without a conflict: `shard_command` keeps the `ids` handling and reads the times, and `shard()` builds pytest's arguments with `pytest_args(ids)` and adds `--junitxml`.
- Measuring cannot change an exit. `keep_times()` and `carry_times()` catch every exception except `Interrupted`, and the shard's exit is still pytest's own code.
- The helper adds the times file to the temp index alone, with `update-index --cacheinfo`. No branch, index or `HEAD` moves.
- I didn't re-run the gate. Its record, `build/land-1.gate.md`, reads `GATE: PASS`.

## Evidence
- `uv run --group dev pytest -q -n 2 tests/test_remote_gate.py` gave 59 passed in 15.4 s.
- I called `split()` from `remote_gate.py` against the real suite's files. With no times (`None` or `{}`) it returns the same split as today's `split(f, 4, set())`. With times for a few files it gave four shards of 28, 27, 27 and 27 files, so a partial map mixes with size-based weights without error.
- `git status` shows only the change's own `runs/` records modified, and nothing under `tests/` or `docs/`.
