I resolved both files by keeping both sides' changes. No conflict markers remain, and the tests I ran pass.

**`scripts/sdlc.py`, `machine_use()`**
- **Docstring:** I kept 602's `remote_warning` sentence (`run_records.read_remote_warning()`, 602). I kept the earlier change's sentence about `agents` and `small` (598 R9) after it, and the "Read-only: each hold's lock is opened read-only" ending is unchanged.
- **Body:** I kept the earlier change's `machine = _machine_at(...)`, the `room` and `wide` ranges, and the `agents` and `small` keys. I added 602's `"remote_warning": None` to the same `out` dict.

**`tests/test_factory_spike.py`**
- I kept both tests: `test_spike_marks_reads_a_spikes_own_section` (608, marked `portable`) and `test_a_spike_names_its_branch_and_worktree_from_its_id` (602 R17). I put them in that order, with two blank lines between them.

I noticed nothing else worth reporting.

## Evidence

```
$ uv run --quiet --group dev pytest -q tests/test_factory_spike.py
```
Result: 42 passed.

```
$ uv run --quiet --group dev pytest -q -k "machine_use or remote_warning or board" tests
```
Result: 736 passed, 87 skipped, 9960 deselected.

I did not run the full suite.
