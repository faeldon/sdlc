I built all four parts of 753. The full gate is green (`factory.py check 753`), and nothing is committed.

## Slices

1. **The lock.** `_add_worktree()` now locks every worktree that `new` and `checkout` make. The lock's reason starts with the fixed prefix `WORKTREE_LOCK = "sdlc change"`, names the change, and says `/sdlc:close or /sdlc:drop removes it`. If git won't set the lock, `lock_worktree()` prints a `⚠` line on stderr and `new` or `checkout` carries on. `_make_checkout()` also locks a worktree that a failing `post-checkout` hook left standing. In `closing.py`, the new `worktree_lock()` reads the lock from `git worktree list --porcelain`. `_step_remove_worktree()` unlocks only a lock with our prefix, then removes the worktree without `--force`. If git refuses the removal, it puts the same lock back and returns git's refusal. `_checked_out()`'s advice now says to run `git worktree unlock <path>` before `git worktree prune`. `docs/REFERENCE.md` (*Beside `claude --worktree`*) explains the lock and how to remove a worktree by hand.
2. **The register's copy.** If any holder in the local copy isn't shaped the way the tracker writes one, `register_github.cached()` leaves out `holders`, so readers treat it as no copy and ask GitHub again.
3. **The path.** `factory._git_call()` now reads a `z` listing as bytes and decodes them as UTF-8, so a `\r` in a path stays. A `text` reading still runs exactly as before.
4. **The hash.** `train.checks_unshown()` now takes the `checks_sha` that the train's entry recorded and compares that. It no longer reads the file a second time.

## Tests added
- **`tests/test_worktree_lock.py` (new, 11 tests):**
  - `new` and `checkout` lock the worktree, and a plain `git worktree remove` refuses it.
  - A lock that can't be set stops nothing.
  - Close removes a locked worktree, an unlocked one from before this change, and a dropped change's worktree.
  - A lock someone else set stays.
  - A refused removal leaves the worktree locked as it was.
  - A close stopped after the unlock is finished by a rerun.
  - The advice works on a locked worktree.
  - A worktree left by a failing hook is locked.
- **`tests/test_register_github.py`:** `test_a_damaged_copy_counts_as_no_copy`, with 7 cases that each damage one field of a real holder.
- **`tests/test_git_reads.py`:** `test_git_z_keeps_a_carriage_return_in_a_path`.
- **`tests/test_train_loop.py`:** `test_begin_compares_what_was_shown_with_the_hash_it_recorded`.
- **Two older tests** force-removed a change's worktree with git directly, which a lock now refuses. They now run `git worktree unlock` first: `test_land_question.py::test_the_shown_record_keeps_each_change_until_it_is_gone` and `test_sdlc.py::test_an_abandoned_change_frees_its_number`.

## Broken runs (each put back with Edit, then green)
- **Lock in `_add_worktree()` removed:** `test_new_locks_the_worktree_with_a_reason_naming_the_change` and `test_checkout_locks_the_worktree_it_makes` went red (`None is not None`).
- **Prefix check dropped (`ours = lock is not None`):** `test_a_lock_someone_else_set_is_never_released` went red (`0 == 1`).
- **Lock not put back after a refusal:** `test_a_refused_removal_leaves_the_worktree_locked` went red (the lock was `None`).
- **Unlock skipped:** `test_close_removes_its_locked_worktree`, the dropped-change test and the rerun test went red (`1 == 0`).
- **Lock removed from `_make_checkout()`'s fallback:** `test_a_worktree_a_failing_hook_left_is_locked` went red.
- **Warning removed:** `test_a_lock_that_fails_stops_nothing` went red (`'no lock here' in ''`).
- **Old advice restored:** `test_checkout_s_advice_works_on_a_locked_worktree` went red on the missing `git worktree unlock` text.
- **Register, `comments` checks removed:** the three `comments` cases went red with the nit's own `KeyError` and `AttributeError`.
- **Register, `number`/`labels` checks removed:** the other three went red with `KeyError: 'number'` and two `TypeError`s.
- **Path, newline translation forced on `z` (twice, before and after restructuring):** went red, `'odd\rname.txt' in ['odd\nname.txt']`.
- **Hash, the second `checks_sha(folder)` reading put back:** went red, the train began (`0 == 1`).

No `plan.md`, nothing left in `notes.md`, and no `checks.md`: tests cover every requirement.

- DECISION: [default: spec] Check the copy's holders for `number` and `labels` as well as `comments`. Going ahead with all three unless told otherwise.
  - OPTION: all three, as the tracker's `_holder()` writes them — readers subscript all three, so any damaged copy counts as no copy; a few more lines
  - OPTION: `comments` only, as the Approach says — matches the Approach; a holder with no `number` or `labels` still crashes `view()`
  - WHY: the test showed `{"number": 1}` still crashing on `KeyError: 'labels'` with only `comments` checked, so the Outcome wouldn't hold
- DECISION: [default: spec] A batch that approves itself (`--by auto`) also uses the recorded hash, to tell whether the change has checks. Going ahead unless told otherwise.
  - OPTION: the recorded hash — one reading for both; the `accept_due()` rule itself is unchanged
  - OPTION: hash the file again for `auto` alone — the old double reading stays on that path
  - WHY: the Approach says the batch "keeps its own rule", and that rule is `accept_due()`; the hash only decides whether there are checks at all
- FINDING: `sdlc.py`'s own NUL-separated readers have the same `\r` fault. `_git_paths()` reads with `encoding="utf-8"` in text mode, and so do the `_git(..., "-z")` reads at about lines 4970–4971 and 7850 and the `run(...)` reads around 8273 and 8825–8867. A path holding `\r` comes back with `\n` in it there. Per the Approach, this is out of scope for this change.
- UNTESTABLE: none

## Evidence

- **New and changed tests:**
  - `uv run --group dev pytest -q tests/test_worktree_lock.py`: 11 passed.
  - `pytest -q tests/test_register_github.py -k damaged_copy`: 7 passed.
  - `pytest -q tests/test_git_reads.py -k carriage`: 1 passed.
  - `pytest -q tests/test_train_loop.py -k "hash_it_recorded or checks_differ or approves_itself"`: 8 passed.
- **First full run:** `factory.py check 753` was red, with three failures:
  - an unused fixture argument;
  - `worktree_lock` should live in `closing.py`, its only caller;
  - `test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one` stubs `subprocess.run` with text output.
- **Fixes:** I dropped the arguments, moved the function, and kept the `text` reading in text mode.
- **After the fixes:** `pytest -q` over `test_worktree_lock`, `test_modules`, `test_suite_shape`, `test_git_reads`, `test_windows`, `test_register_github` and that agent test: 919 passed.
- **Second full run:** `factory.py check 753` was green; `claude plugin validate --strict` passed.
- **Rerun:** a third run said the code had already passed (exit 0).
- **Lint:** `ruff check` and `ruff format --check` on `scripts`, `plugins` and `tests`: clean.
- **Docs search:** `git grep -n "worktree prune\|cleanupPeriodDays\|worktree remove" -- README.md docs plugins/factory/README.md skills`. The only matches outside REFERENCE.md are in close's and drop's skills, which describe what the step does and don't need the lock; I brought REFERENCE.md in line.
