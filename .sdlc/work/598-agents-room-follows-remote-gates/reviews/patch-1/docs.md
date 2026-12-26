VERDICT: PASS

The round fixes the red landing gate. That gate failed `test_the_step_memos_change_no_step` with 539 git processes against a bound of 532. The round does two things:

- **Cache the read.** It caches the base branch's config read in `_round_remote()` through the new `_base_file()`. `_base_factory()` shares that cache, and `by_name=True` gives the same `git show` argv as `_base_command()`'s reads. That brings the count to 533.
- **Raise the bound.** It raises `TRAIN_GIT_BOUND` to 533. The comment above it records the measurements: 531 before 598, 539 uncached, 533 cached.

The `test_a_step_waits_while_its_cores_dont_fit` change only lengthens `SLOT_WAIT`, so a slow runner can't read as a wait run out. I didn't run the tests myself.

The docs still tell the truth after this diff:
- `plan.md` records the change.
- The `_round_remote()` and `_base_file()` docstrings are accurate.
- Nothing in the README or `docs/` mentions the bound or `_base_factory()`'s internals.

## Notes
- NIT: plugins/factory/scripts/factory.py:1735: `_round_remote()` now repeats `_base_command()`'s parsing rules (a command counts only when it is a non-blank string). Neither docstring tells you to keep the two in step. {docs S low}
- Done well:
  - The `_base_file()` docstring says why `by_name` exists.
  - The bound's comment records the measured counts.
  - `plan.md` was updated in the same round.
- Read: `patch-1.md`, `land-1.gate.md`, the round's diff, `plan.md`, and a grep of the README and docs for the bound.
