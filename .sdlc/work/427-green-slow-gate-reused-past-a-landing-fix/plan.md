# Plan

> How the builder means to build change 427, written after reading the code: the files it
> changes, the order of its slices, the tests that prove each outcome, and what a revert leaves.

## What the code does now

- `landing._train_build()` returns None (no build) only when a PASS in `state["builds"]` sits on
  a commit that has the tip's stacked commit as an ancestor; else `build` at the tip.
- `state["builds"]` is filled by `_read_builds()` from each live change's *current* landing
  round's `build/land-<n>.build.md`, and lives in the train's state, which `--stop` removes.
- A landing review that keeps a change ejects it (`land_verdict()` → `stop` → `ejecting(...,
  "review")`), its branch put back (`_put_back()`); the fix is made only by the *next* train,
  begun with `--fix`, and a fix opens a new landing round (`land-<n+1>`). Within one train every
  stored fix is made in step 2, before the gate and the build of step 3. So the green build the
  issue (#381) wants reused is always in an earlier train's record: the tip change's own
  `build/land-<k>.build.md`, k below the round under way, vouched, its attempt's `Build:` the old
  stacked commit's first 16 hex digits. The old commit stays an object of the repo (reflog), so
  git can still read it, until a `gc` prunes it.

## Files to change

- `plugins/factory/scripts/landing.py`: `_train_build()` asks a new `_reusable_build()` before it
  names `build`; a new `_stack_matches()` (the same base commit, the same changes in the same
  order) and `_reuse_build()` (the vouched record). Reuse `factory._vouch()`, `factory.vouched()`,
  `factory.read_gate_file()`, `factory.land_build_path()`, `factory.land_round()`,
  `factory._base_command()`, `factory._sensitive()`, `factory.risk_paths()`, `factory._git_z()`,
  `factory.work_rel()`.
- `_train_reading()`: the reading carries `reused` when the train reused a build this reading;
  the loop (`_run_loop()`) prints `train: build reused from land-<k> on <change>`.
- `plugins/factory/README.md` (the landing paragraph), `docs/REFERENCE.md` (*Three commands*).
- `tests/test_train.py`: the tests below.

## How a reuse is decided

With no PASS covering the tip and no attempt on its stacked commit `T`, for each PASS attempt in
the tip change's vouched `build/land-<k>.build.md` files, newest first (never a reused attempt,
so a record always names a build that ran), with the same `Command:` as the base's `build`:

1. its `Build:` resolves to one commit `X` (`rev-parse --verify <hash>^{commit}`), else skip;
2. `X` and `T` each sit exactly `m` commits above the train's `base_tip` (m = live changes,
   `rev-list --count`, `X~m == base_tip`), commit `k` from the top introducing change
   `live[m-1-k]`'s folder (its `intent.md` there, not in the commit below): the same base, the
   same changes in the same order; else skip;
3. `build_when` set and a valid regex, else no reuse at all;
4. every path `git diff --name-only -z --no-renames X T` names outside `.sdlc/work/` (as
   `build_due()` reads a change) misses `build_when` and the base's `[review] sensitive`.

Then a PASS attempt is appended to the tip's current build record through `factory._vouch()`:
`Build: <T>`, `Exit: reused`, `Reused: land-<k> attempt <i>, build <X>`, no `Seconds:` (it took
none), its tail `build: reused from land-<k>`. `_read_builds()` then records it like any attempt
on `T`, and the ancestor rule covers the tip.

## Work order

1. **Reuse after a docs-only fix**, the path end to end: train of one touching `src/`, its review
   kept and ejected; rerun with a fix to `docs/`; no `build` step, the record reused, the reading
   and the loop's output say so.
2. **Full runs**: the same with a fix to `src/`, to a sensitive path, the base moved before the
   rerun, a second change added to the batch.
3. Docs.

## Tests

- `test_a_docs_only_fix_reuses_the_green_build`: outcome 1 (reuse, record, vouched, output).
- `test_a_fix_the_green_build_cant_cover_runs_it_in_full` parametrized `build-when`,
  `sensitive`, `moved-base`, `changed-batch`: outcome 2's full runs. Each case was checked to fail
  with its rule taken out of `_reusable_build()`. Both tests read the record from the change's
  landed commit (`_newest_build_record()`), since close removes the worktree.
- Round 1 (each checked to fail with its rule taken out):
  `test_no_reuse_without_a_valid_build_when` (`build_when` unset, `(`);
  `test_an_earlier_build_the_reuse_cant_take_runs_it_in_full` (an unvouched record, a vouched
  FAIL, another `Command:`, an attempt that was itself a reuse);
  `test_a_stack_matches_only_the_same_changes_in_the_same_order` (`_stack_matches()` on a real
  two-commit stack: reordered, another change below the tip, one left out, another base);
  `test_train_run_says_a_build_was_reused` (the loop's line, through a stand-in reading).
- Existing `test_a_red_build_stops_the_train`, `test_a_train_of_one_runs_the_build_before_it_lands`
  and `test_no_build_runs_unless_a_change_calls_for_it` still pass: nothing else changed.

## Rollback

`git revert` undoes it all. Build records written with a `Reused:` attempt stay in landed
changes' history; nothing reads that line but this change's code, and the attempt reads as a
PASS either way.
