I read the spec and the diffs for `landing.py`, `factory.py`, `check.sh` and `tests/conftest.py`. I haven't run any tests. I also didn't read the `factory_records.py`, `metrics.py`, `retro.py` or docs diffs, or the new tests. That includes R10 to R13 and the tests behind R2 to R6, so this verdict covers only the part I read.

VERDICT: PASS

## Notes

- **What I covered:** R1 to R9 in the code I read, plus the `check.sh` and `conftest.py` split.
- **Done well:**
  - A single `reusable_gate()` decides every reuse, as R2 asks.
  - The newest attempt on a matching tree decides, so an older PASS never overrules a later FAIL.
  - Unvouched records are skipped rather than stopping the run.
  - The reused PASS is vouched before it is written, and `_reuse_gate()` mirrors `_reuse_build()`.
  - `--rest` and `--round` use the same `round_gate.deselect()` output, swapped, so the two can't overlap or leave a gap. Exit 5 counts as a pass only when nothing was left out.
- NIT: plugins/factory/scripts/landing.py:4081: `reusable_gate()` loops over every live change to call `build_due()`. It runs once per `_train_gate()` iteration, so it repeats git work in a large train. Compute it once per reading. {refactor S low}
- DECISION: [default: spec] (the builder's D1/D2 are still open) `reusable_gate()` refuses an attempt that ran with untracked paths outside the change folders. This is an extra condition that R2 doesn't list (`Untracked:` line, D1/D2). I agree with keeping it, since it protects 217's guarantee that a check reading `git ls-files` judges what is committed. The spec should name the condition when the person approves.
  - OPTION: keep the refusal — preserves 217; the reuse fires less often
  - OPTION: drop it — the reuse fires more often; a check reading the index could pass the round and fail on the landed commit
  - WHY: R5 and the guarantee that nothing lands less checked than `check` rest on the refusal.

I ran no tests and no commands beyond `git diff` and reading files. Two `git diff` calls exited 75 with the machine's slots short, and the same command ran on the third try.
