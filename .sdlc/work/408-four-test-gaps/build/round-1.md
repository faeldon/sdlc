I've built all four fixes as uncommitted work in the worktree, and no plugin script changed. The four new or changed tests pass by name, ruff is clean, and the comment's acceptance check passes. One wider run had a failure, which I explain under "Runs".

**The four fixes** (a Tier 1 change, but it touches five files, so I wrote `plan.md`):
1. **`_git` in `tests/test_retro.py`.** A failing git call now raises an `AssertionError` that names the command, its exit code and git's stderr. New test `test_a_failing_git_call_says_what_git_said`. It failed first with a bare `CalledProcessError`, then passed after the fix.
2. **`run_digest()`'s round-check argument**, at all four call sites:
   - New test `test_a_round_check_on_the_base_is_the_same_run_from_start_to_release` in `tests/test_holding.py`. The base branch sets `check` and `round_check`; the test runs `start`, then `hold --run`, then the release and `hold --release`. It covers three call sites.
   - New test `test_a_held_seeds_run_carries_the_round_check` in `tests/test_factory_seed.py` covers the fourth, where a seed is held.
   - To prove each test bites, I dropped the argument at each site in turn and restored it with `git checkout`. Every one failed: start (digest mismatch), the release (`starts: False`, "config or gate changed"), `hold --run` ("the run changed since it was shown") and the seed (digest mismatch).
3. **The gate-queue holder.** `test_a_wait_that_switches_cause_says_so_and_splits_its_seconds` no longer lets go of the slot after 1.0 s. A second thread now lets it go once the waiter's ticket has read `slots`, waiting at most 20 s. A waiter that never waits is let go at that limit and fails the unchanged `noted` assertion. To show the difference, I made temporary copies of the old and new test, deleted after, where the waiter starts 1.5 s late. The old version failed exactly as the flake does (`[('memory','memory')]`); the new one passed.
4. **The `SHARED_CHILDREN` comment** in `tests/test_modules.py` now says "a step's share of `[machine] slots`". Only a revert could undo a comment, so `checks.md` has an acceptance check for it rather than a suite test.

**Runs:** the four tests pass by name, ruff check and format are clean on all five files, and the acceptance check exits 0. I also ran all of `test_retro.py` and `test_modules.py` together: 497 passed and 1 failed. The failure was `test_the_architecture_block_stays_small_however_large_the_repo`, the same flake the `_git` nit came from, and it passed when rerun alone. I didn't do a full suite run, since the machine's slots were busy and the gate runs the suite anyway.

**`plan.md`:** one change from the first draft. The comment fix now has a check in `checks.md` instead of none.

**`notes.md`:** one unticked line about that flake, with a fix I haven't tested: turn off `gc.auto` in the retro test's `_repo()`.

- FINDING: The `_git` fix has already shown why `test_the_architecture_block_stays_small_however_large_the_repo` flakes: `git commit -q -m ship 006-change-5 exited 128: fatal: could not parse HEAD`, on a loaded machine. My guess, not checked, is that git's background auto-gc runs while the next commit reads `HEAD`. Fixing it is outside this change; it's in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_retro.py::test_a_failing_git_call_says_what_git_said tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds
$ uv run --group dev ruff check tests/test_retro.py tests/test_holding.py tests/test_factory_seed.py tests/test_gate_queue.py tests/test_modules.py && uv run --group dev ruff format --check tests/test_retro.py tests/test_holding.py tests/test_factory_seed.py tests/test_gate_queue.py tests/test_modules.py
$ tr -s '[:space:]' ' ' < tests/test_modules.py | grep -qF "with a step's share of \`[machine] slots\` (one argument)" && ! grep -qF 'the share of `gate_jobs`' tests/test_modules.py
$ uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
