VERDICT: PASS

I found no Critical or Required findings. I read the diff and the gate record, and I ran no tests myself. The gate record (`build/round-1.gate.md`) shows `GATE: PASS`.

- **Stopped-round snapshot:** `_record_patch_end()` now writes the snapshot on a stop. It is vouched before it is written, and it is skipped, leaving the stop record alone, when there is no base branch or `_landing_hashes()` raises `OSError`.
- **Readers of the snapshot:** `done_patches()` and `patch_snapshot()` still start from done rounds, so a stopped round never reads as done. `_patch_wrote()` is the only reader of a stopped round's snapshot.
- **Landing check:** `_patch_wrote()` no longer takes a `done` flag. It answers from the round's own vouched snapshot or from the aside record's tree (`ASIDE-TREE:`). With neither record, or one git can't read, the round counts as having written nothing, so the file is refused.
- **Costs and comment order:** `parse_costs()` is now the one parser behind `cost()` and `costs_of()`. `_comment_order()` is the one comment order behind `view()`, `_posted()` and `_newest()`. D1's default, a comment with no id last among its time, fits the spec.
- **Tests and docs:** the `issue()` docstring and the README were updated. I didn't read the new tests in full. By name they cover a file added after an unfinished round, a stopped round with no snapshot, a stopped snapshot that never makes the round done, and a stop with no base branch.

## Notes
- NIT: `plugins/factory/scripts/factory.py`: `cost_rows()` still parses `runs/costs.jsonl` itself, so "parsed in one place" isn't fully met. The builder raised this as D2. It could build on `parse_costs()["rows"]` {refactor S med}
- Done well: `_patch_wrote()` has a single code path for done, stopped and set-aside rounds. Its docstring says why the stopped snapshot is read only there.
- Ran: no tests or commands beyond reading the diff and the gate record.
