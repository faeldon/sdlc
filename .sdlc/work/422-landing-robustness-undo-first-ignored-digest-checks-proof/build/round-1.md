I built all three fixes; the changes are uncommitted in the worktree. The new and nearby tests pass, and ruff is clean on the touched files. I didn't run the full suite: the gate does that.

One part works only for some changes: a stopped or ejected change goes back to its commit from before the move only if that commit was already its own landing commit. I raised this as a default decision below.

## Slices built
1. **Ignored files never move a build's digest.** A new `_landing_hashes()` in `factory.py` takes `_tree_hashes()` and drops what `landing._unlanded()` says can never land. Three places now use it: the gate's before/after compare, `accept_build()`'s digest, and `cmd_snapshot()`, which had its own copy of that filter. Nothing is deleted; such a path is only not counted.
2. **The arbiter counts a `checks.md` proof.** `arbiter.md` now uses the code reviewer's and approver's words: "neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)". It also says to drop a request for a suite test for such a requirement.
3. **The train records its undo before moving a branch.** `_train_begin()` now builds its state before any far-behind change moves. `_bring_up_behind()` then:
   - records each such change's `moved = {from, undo, state}` and writes the state before the first move;
   - after each move, records `fresh_branch()`'s own state and undo and writes again.
   
   `_put_back()` now returns a change to the commit `_back_to()` picks. That is the commit from before the move when that commit was the change's own landing commit (`relanded`), else `pre`, as before. When the stop can't undo the move, `--stop` shows the move's undo as `moved_undo`. If every change is left out, the temporary state is removed without logging a train. `pre` still means what it did, because `on`, `_replay()` and `_train_waits()` rely on it.

## Tests added
- `test_a_gate_leaves_out_what_the_base_ignores`: a gate that writes only a file the base branch ignores passes, and the file stays. A gate writing a file the base doesn't ignore still fails.
- `test_the_accept_digest_leaves_out_what_the_base_ignores`: an ignored file written after the build leaves the digest unchanged; an unignored one changes it.
- `test_the_arbiter_counts_a_checks_md_proof`: pins the shared clause in the code reviewer's, approver's and arbiter's briefs.
- `test_a_begin_killed_after_a_move_leaves_its_undo`: a `fresh_branch` stand-in moves the branch, then raises. The recorded `moved.from` and `moved.undo` are in the train state, `--stop` shows the undo, and running it restores the original commit with the work still there.
- `test_a_put_back_returns_a_moved_change_to_before_its_move`: a change that already has a landing commit and has fallen far behind is rebased by the next train's begin. `--stop` puts it back at its commit from before the move.

Each new test failed first for the reason expected (no train state after the kill, no `moved` key, an unchanged digest assertion failing, the gate failing, the arbiter missing the clause).

**Named runs, all passing:**
- `tests/test_factory_gate.py` plus the new and neighbouring tests: 103 passed.
- `tests/test_land.py -k "behind or stop or eject or put_back or accept or begin or ignore or digest"`: 40 passed.
- `tests/test_train.py -k "stop or eject or begin or put_back"`: 56 passed.
- `tests/test_modules.py tests/test_git_reads.py`: 160 passed, in a piped run not cited below.

## plan.md
I wrote it before any code. Since then I added an "As built" paragraph covering:
- the shape of `moved`;
- the case of a change with no landing commit before its move;
- that the recorded undo is `sdlc.py base`'s own `reset --keep`, which refuses when the base and the uncommitted work edited the same file. The crash test therefore moves the base by commits that touch only other files.

Nothing was left in `notes.md`.

- DECISION: [default] When a far-behind change had no landing commit before its move (the usual case: fast-forwarded with its work uncommitted), an ejection or stop puts it back at its landing commit on the base it was moved to, and `--stop` shows the move's undo as `moved_undo`; only a change whose commit before the move was its own landing commit goes back to that commit. Going ahead with this unless told otherwise.
  - OPTION: keep the change at its landing commit and show the move's undo — no work is put at risk; the branch stays on the newer base
  - OPTION: always reset to the commit from before the move — matches the intent's wording, but a `reset --keep` back to the old commit would take the landing commit's work out of the tree
  - WHY: before its move, such a change had no commit holding its work, so the reset the intent describes would drop that work from the tree

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_factory_gate.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_factory_gate.py tests/test_skills.py
$ uv run --group dev pytest -q tests/test_factory_gate.py tests/test_skills.py::test_the_arbiter_counts_a_checks_md_proof tests/test_land.py::test_the_accept_digest_leaves_out_what_the_base_ignores tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_path_the_base_ignores_is_never_unreviewed
$ uv run --group dev pytest -q tests/test_land.py -k "behind or stop or eject or put_back or accept or begin or ignore or digest"
$ uv run --group dev pytest -q tests/test_train.py -k "stop or eject or begin or put_back"
```
