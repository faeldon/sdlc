VERDICT: PASS

Each Outcome bullet has a test that would fail without the change. I ran `tests/test_failed_gate.py` myself: 27 passed. The gate record (`build/round-1.gate.md`) reads `GATE: PASS`, and `./check.sh --round --remote` exited 0.

- CHANGE: none.

## Notes
- **Block names its ids:** `test_a_remote_failures_block_names_its_ids_whatever_the_shard_summary_says` builds a tail shaped like 599's land-1 attempt. It has one shard's `1 failed` summary, then a block of 20 ids with a duplicate, then the `Remote gate red` line. It asserts all 20 ids come back, in order and once each, so it fails if the block is ignored. The old reading would refuse that tail on the count.
- **Blocks that must not be trusted:** `test_a_remote_block_it_cannot_trust_names_none` covers five cases: cut, `ERROR` with and without a colon, a ruff finding, and `Would reformat:`. Each block also holds `FAILED` lines, so it would return ids if the refusal rules were removed. The test also checks the refusal reason.
- **No `FAILED` line:** `test_a_remote_block_with_no_failed_line_names_none` covers an empty block.
- **Header and end line are shared:** `test_the_remote_block_s_lines_are_the_ones_remote_gate_prints` pins `summary()`'s header to the shared constant. `remote_gate.py` now builds both the header and the `Remote gate red (` line from those constants, so the two files can't drift apart.
- **Local reading unchanged:** the local-record tests already in the file still pass. The remote branch runs only when the exact header line is in the tail.
- **`checks.md`:** the change has none, and none is needed.
- **Evidence record:** I found nothing in it that contradicts the report.
- NIT: docs/CONTRIBUTING.md:158: the edited sentence runs past the 100-column wrap used in the rest of the file {style S low}
- Test command: `uv run --group dev pytest tests/test_failed_gate.py -q`, 27 passed.
