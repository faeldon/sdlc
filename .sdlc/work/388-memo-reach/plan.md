---
id: 388
slug: memo-reach
kind: plan
created: 2026-12-15
updated: 2026-12-15
---

# 388 — Extend the git-read memo to the paths tests reach directly · plan

> Written after reading `factory.py`'s memo (`git_memo()`, `git_memo_off()`, `_git_call()`),
> `_base()`, `_base_factory()`, the six `_load_*` binders, the five explicit memo blocks, and the
> tests that pin them (`tests/test_git_reads.py`, `tests/test_train.py`, `tests/in_process.py`,
> `tests/test_land.py`'s cache test, `tests/test_prompts.py`'s `_base`/`_git` stand-ins).

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `memo_call` (new decorator, beside `git_memo()`): runs the call under `git_memo`, looked up
    in this module's globals as the call starts (so `monkeypatch.setattr(factory, "git_memo",
    nullcontext)` still stands it out), `functools.wraps`, and sets `wrapper._memo_call = True`.
  - `_memo_commands(mod)` (new): wraps every `cmd_*` of a loaded module in place with
    `memo_call`; called in `_load_landing()`, `_load_run_state()`, `_load_parking()`,
    `_load_holding()`, `_load_autopilot()`, and once for `evidence` (loaded before the decorator
    exists). Reuses the existing `_Names` binding; no per-module copy.
  - `@memo_call` on each of `factory.py`'s 36 `cmd_*`.
  - `git_memo()`: on a thread other than the main one, yields and touches nothing (R7).
  - `_git_call()`: serves and stores memo answers on the main thread alone; a `write` still
    empties the memo from any thread (R7).
  - `cmd_gate()`: its `with git_memo() if land else nullcontext()` goes; the decorator covers
    both kinds. Docstring updated.
  - `_base_tip(root)` (new): `_base()`'s body, returning `(ref, commit id)` from the same
    `rev-parse --verify -q`. `_base()` returns its ref, unchanged for every caller.
  - `_BASE_FILES` (new module dict) and `_base_factory()`: reads `factory.toml` at the commit id,
    kept under `(common dir from _slot_dir(), commit id, path)`, parsed on every call; nothing
    kept without a common dir (R5).
  - `git_memo()`'s docstring: names `memo_call` as where a direct call's memo opens.
- `plugins/factory/scripts/landing.py`: the explicit `with factory.git_memo()` in `cmd_land`,
  `cmd_land_close`, `cmd_land_verdicts` and `cmd_train`'s plain reading go (the binding's
  decorator now opens one for every call, which nests into `main()`'s); each docstring's "kept
  for this call alone" names the decorator instead. Nothing else.
- `tests/in_process.py`: `("factory", "_BASE_FILES")` in `RESET` (R6).
- `tests/test_git_reads.py`: the new tests for R1, R2, R3, R4 (its write half), R5, R7.
- `tests/test_holding.py`: `_pauses()`'s stand-in for `hold --wait`'s pause empties the memo after
  it, as the real `_pause()` does (385 R3); with `cmd_hold` now under a memo, a stand-in that
  skipped it read a stale tip. It now holds whether a memo is open or not.
- `tests/test_round_tests.py`: `evidence_problems`' and `_resolve_trunk`'s selection caps up by
  one (21 → 22, 39 → 40), the docstring saying why: R2's test calls `cmd_verdicts`, a caller of
  both, so the selector now picks `tests/test_git_reads.py` for them, as earlier changes' tests
  raised these caps.
- `tests/test_land.py`: `test_every_module_cache_is_reset_or_named` seeds `_BASE_FILES` too, so
  it proves the reset empties it.
- `tests/test_train.py`: `test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait` (new,
  R4's gate half, beside the landing gate's slot-wait test, where the build-round fixture
  `_three()` lives); `test_each_landing_step_opens_one_memo_for_its_call` expects `gate` with
  a memo (R8); `TRAIN_GIT_BOUND` and `STEP_GIT_BOUND` lowered to the measured figures plus 10%
  (R9), their comments saying how measured.
- `.sdlc/work/388-memo-reach/notes.md` (new): `## Measurements` (R10).
- `.sdlc/work/388-memo-reach/checks.md` (new): `## Measurements recorded` (R10).

## Work order

1. **The thread rule (R7).** Test first on a `threading.Thread`; then `git_memo()` and
   `_git_call()`. Nothing depends on the decorator yet, so this stands alone.
2. **The decorator and the commands (R1, R3).** `memo_call`, `_memo_commands`, `@memo_call` on
   every `cmd_*`; R1's runtime list test and R3's nesting test. Then remove the redundant memo
   blocks in `cmd_gate` and `landing.py`, docstrings updated.
3. **A direct command asks once, and a write is seen (R2, R4).** `cmd_verdicts` from the main
   checkout; a wrapped function reading, committing through `factory._git`, reading again; a build
   round's `cmd_gate` called directly reading a tip moved in its slot wait anew.
4. **R8.** The landing-step test now expects `gate` under a memo.
5. **`_base_factory()` once a commit (R5, R6).** `_base_tip`, `_BASE_FILES`, `RESET` entry; R5's
   test and the cache test's seed.
6. **Measure and lower the bounds (R9, R10, R11).** Run the two bound tests with each bound set
   to 0, so the assertion prints the count, once before any code change and once after; set each
   bound to the after figure plus 10%; record in `notes.md`; write `checks.md`. Then the full
   gate through `factory.py check 388`.

## Tests

- R1: `test_every_command_function_opens_the_memo` (new, `test_git_reads.py`).
- R2: `test_a_command_called_directly_asks_each_read_once` (new, portable).
- R3: `test_a_command_memo_nests_and_ends_with_its_call` (new, portable).
- R4: `test_a_write_inside_a_command_memo_is_seen` (new, `test_git_reads.py`), and
  `test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait` (new, `test_train.py`), which
  drives a build round's `cmd_gate` directly with a `machine_slots` stand-in that keeps the base's
  tip and then moves it as the slot is entered.
- R5: `test_the_base_factory_is_read_once_a_commit` (new, portable).
- R6: `test_every_module_cache_is_reset_or_named` (`test_land.py`), with `_BASE_FILES` seeded.
- R7: `test_a_worker_thread_never_opens_or_reads_the_memo` (new, portable).
- R8: `test_each_landing_step_opens_one_memo_for_its_call` (`test_train.py`), amended.
- R9: `test_a_driven_train_of_two_starts_few_git_processes`,
  `test_a_driven_trains_steps_read_git_within_their_bound`, with lowered bounds.
- R10: `checks.md`'s `## Measurements recorded`.
- R11: `test_the_memo_changes_no_reading`, `test_the_step_memos_change_no_step`, and the full gate.

## Rollback

`git revert` undoes all of it: the change writes no data outside the repo, publishes nothing,
and renames nothing a host names. The `_BASE_FILES` cache lives in a process's memory alone.
