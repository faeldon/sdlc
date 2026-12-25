I merged `tests/remote_gate.py` with all three changes kept. The 59 tests in `tests/test_remote_gate.py` pass, and ruff check and format are clean.

**What came from each side**
- **572 (kept as it was):**
  - the `FULL_GATE`, `FAILED_GATE` and `LOCAL_GATES` constants;
  - `FAILED_LINE` and `IDS_ENV`;
  - `failed_ids()` and `pytest_args()`;
  - the `ids` parameter of `shard_command`.
- **576 (kept as it was):**
  - the times constants `TIMES_PATH`, `TIMES_FILE`, `TIME_TAG` and `TIME_LINE`;
  - `read_times()` and `junit_times()`;
  - the time-aware `split()`, which merged cleanly.
- **Where both touched `shard_command`:** it keeps 572's `ids` handling and 576's read of the measured times from `TIMES_PATH`. The times go into `split()` along with the light set.
- **Where both touched `shard()`:** it reads `Failed:` ids from the scratch commit, as 572 does, and builds pytest's arguments with `pytest_args(ids)`. It also runs pytest with `--junitxml`, as 576 does, and prints one `remote-gate-time` line per file it ran. A file the round left out is skipped. A bisect run with ids still reports its times.

**Changes outside the conflict**
- I dropped 576's `_changed_of` helper and wrote its one-line body inline in `shard()`. The 572 side already had `shard_command` read `runner_changed` directly.
- I split the long `argv` line in two to pass the 100-column limit.
- `ruff format` reformatted something in the file, and I didn't check what.

Nothing was left out of either spec, and I saw nothing else worth reporting.

## Evidence

```
$ grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/remote_gate.py   (no matches)
$ uv run --group dev ruff check tests/remote_gate.py && uv run --group dev ruff format --check tests/remote_gate.py && uv run --group dev pytest -q -n 2 tests/test_remote_gate.py
59 passed in 15.52s
```
