VERDICT: PASS

## Notes

I found no security problems in this change. It only touches this repo's own gate helpers under `tests/`, plus a comment in `check.sh` and a paragraph in `docs/CONTRIBUTING.md`. Nothing reaches a host.

**Trust boundary:** the one new input is the red gate record's tail: remote runner log lines that `report_red()` writes into a record file on this machine. `named()` now reads the "The remote gate's failures:" block in that tail.

**What could go wrong (STRIDE), and why it can't here:**
- **Injection:** the ids never reach a shell, a path or `eval`. They go to pytest's `--failed` filter through `conftest.py`, or into the scratch commit's `Failed:` lines through an argument list. That is the same path a local record's ids already took (572 R11). An id is cut to one line by `splitlines()`, so it can't add lines to the commit message.
- **A faked block:** a test that prints its own "The remote gate's failures:" header appears among the shard lines, which `report_red()` prints before `summary()`. `_remote()` reads the last header in the tail, which is the real one. The real block cannot be cut out of the 80-line tail: `SUMMARY_MAX` is 60, plus the header and the `Remote gate red` line.
- **Wrongly clearing a bisect** (too few ids named): this is a correctness risk, not a security one. A bisect's pass settles only the bisect, and the train's tip is still gated by the full `check` or `land_remote`. Blocks that are cut, or that hold an `ERROR` line or a ruff or format finding, still name no ids and run the whole check. The builder's open decision D1 (a shard that fails without printing a `FAILED` line) covers the rest. That point is the person's and correctness's, not mine.
- **Secrets and data:** the change adds no secrets and no new logging or output. It adds no dependencies: standard library only, and it writes nothing.
- **Destructive operations:** none.

**Done well:** the header and end line are now one pair of constants, defined in `failed_gate.py` and used by `remote_gate.py`, so the writer and the reader can't drift apart. A test pins the pair.

**What I checked and ran:** I read `intent.md`, `decisions.md`, the diff, and the build record (`round-1.gate.md`: PASS, `./check.sh --round --remote`, scope round). I traced where the ids go: `Gate.attempt()` and `report_red()` in `remote_gate.py`, and `_failed_ids()` in `conftest.py`. I ran `uv run --group dev pytest tests/test_failed_gate.py -q -p no:xdist`: 27 passed.
