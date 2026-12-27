Both kept changes from round 1 are done: the README wording and the required arguments. The put-back tests pass and ruff is clean. I didn't run the full check this round, so the gate will run again on this rework.

- **docs (kept), `plugins/factory/README.md`:** the bracketed sentence now opens "where a round's code won't apply", so the reset by hand belongs only to the patch rounds' refusal, which names it for both `--eject` and `--stop`. The left-edits sentence below it was already right and is unchanged: change or discard the edits, then `--eject` again; after `--stop`, set them aside or discard them, then the same reset. `skills/land/resume.md` already scoped the reset this way, so it needed no edit.
- **code (nit), `plugins/factory/scripts/train.py`:** `_round_diffs()` now requires `caller` and `head` by keyword, with no defaults, so a new caller can't silently get the eject's wording. `_put_back()` passes them by name, and the one test that calls `_round_diffs()` directly (`test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop`) now passes them too.

**Proof:** these changes add no requirement and no new test logic: the README edit is prose, and the signature change gives tests nothing to break. The round-1 tests that cover the two ways on are unchanged and still pass.

**Runs:** five put-back tests by name, all passed, including the two round-1 tests and the set-aside test whose call changed. Ruff check and format check on both files are clean.

The `[default: spec]` decision from round 1, on how the eject's patch-rounds refusal is worded, is still open.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them tests/test_train.py::test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop tests/test_train.py::test_a_put_back_keeps_the_train_s_patches tests/test_train.py::test_a_put_back_carries_done_and_left_rounds_together
$ uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py
$ uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
```
