---
id: 326
slug: landing-step-memo
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 326 — Each landing step asks git each fact once · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/landing.py`: a new `_git_run(root, args, *, input=None, env=None,
  binary=False)` beside `_land_commit()`, which forgets an open memo before a `write` by
  `factory._git_class()` and otherwise runs `["git", "-C", root, *args]` as the callers do now.
  Every direct git call goes through it: `_land_commit()`'s `commit -F -` (returncode in place of
  `CalledProcessError`), `cmd_land_close()`'s `rebase --onto`, `_relanded_by_person()`'s and
  `_say_fixed()`'s `commit --amend` (two more direct writes R2 reaches though the nit didn't name
  them), the eject's `reset --keep`, `_rebase_settling()`'s `rebase --onto` and `rebase
  --continue`, `cmd_resolve()`'s `rebase --continue`, and `_replay()`'s two binary reads.
  `cmd_land()`, `cmd_land_close()` and `cmd_land_verdicts()` become wrappers that open
  `factory.git_memo()` around their old bodies, renamed `_land_step()`, `_land_close_step()` and
  `_land_verdicts_step()` (the shape `cmd_train()`/`_train_command()` already has), each docstring
  on the wrapper with its closing clause.
  `_git_run()` writes its argv as a list literal starting `"git"` in each `subprocess.run`, so
  `tests/test_modules.py`'s child-env rule reads it as git's.
- `plugins/factory/scripts/factory.py`: `cmd_gate()` the same, opening a memo only with `land`
  (`nullcontext` otherwise), its body `_gate_step()`, defined above it so `cli_gate` stays right
  after its handler (`tests/test_registry.py`); `_git_forget()` as the first line inside
  `gate_slot(...)`; `_run_check()` calls `_git_forget()` before it starts the host's command.
  Docstrings of `git_memo()`, `_git_forget()` and the `_GIT_MEMO` comment name the new openers
  and callers.
- `tests/test_train.py`: R1–R6's tests, beside 310's memo tests, and `STEP_GIT_BOUND`.
- `.sdlc/work/326-landing-step-memo/notes.md` (new): the step counts before and after.
- No doc changes: `AGENTS.md`, `docs/REFERENCE.md` and the factory README don't name the memo.

## Work order

1. **The runner (R1, R2).** `test_the_landings_git_writes_empty_the_memo` and
   `test_landing_starts_git_only_through_its_runner` red (no `_git_run`, direct calls present),
   then `_git_run()` and every caller moved to it. Run the two, then the train and landing tests
   that exercise the commit, resolve and eject by name (`-k "land or resolve or eject"` on
   `tests/test_train.py`).
2. **Host commands and the slot wait (R4).** `test_a_hosts_check_empties_the_memo` red, then the
   forget in `_run_check()`. `test_a_landing_gate_keeps_nothing_across_its_slot_wait` written
   with the step memo absent it is vacuous, so it lands red in slice 3 with the memo opened and
   the slot's forget missing, then green.
3. **The step memos (R3).** `test_each_landing_step_opens_one_memo_for_its_call` red, then the
   four wrappers. Run R3, R4 and 310's memo tests.
4. **Unchanged output and the count (R5, R6).** `test_the_step_memos_change_no_step` (green by
   construction once 1–3 are right. Breaking `_git_run()`'s or `_sdlc()`'s forget on purpose
   left it green: on this train no step reads back, after its own write, an answer it kept
   before it. R1 and R4 are the tests that catch a missing forget; R5 guards each step's output,
   and asserts it compared at least six steps' outputs) and
   `test_a_driven_trains_steps_read_git_within_their_bound`: measure the count with the memo stood
   out and with it on, set `STEP_GIT_BOUND`, write both into its comment and `notes.md`.

## Tests

- R1: `test_the_landings_git_writes_empty_the_memo` (portable): commit, `rebase --onto`,
  `rebase --continue` (a conflict resolved by the test's own git) and `reset --keep`, each under
  an open memo, the ref read through `factory._git()` before and after `landing._git_run()`.
- R2: `test_landing_starts_git_only_through_its_runner` (portable): `ast` over `landing.py`, any
  `subprocess.*` call whose first argument is a list starting `"git"` outside `_git_run`.
- R3: `test_each_landing_step_opens_one_memo_for_its_call`: a train of three driven strict to
  `done`, each of `land`, `gate --land`, `land --close` wrapped to tag the `factory.emit` calls
  made inside it with whether the memo is open, and to check `_GIT_MEMO is None` on return;
  `land-verdicts` called directly mid-train; a build round's `gate` on a change before the train
  must emit with no memo.
- R4: `test_a_hosts_check_empties_the_memo` (portable on `sh`; left unmarked, `_sh` needs `sh`);
  `test_a_landing_gate_keeps_nothing_across_its_slot_wait`: `gate_slot` wrapped to copy the memo
  as it is entered, a stand-in `_run_check` failing if any answer copied then is still in the
  memo as the same object (a key asked again after the forget is a new answer, not a kept one).
- R5: `test_the_step_memos_change_no_step`: two repos, `_three(check="test ! -f bb.txt")`, one
  driven with `factory.git_memo` as `contextlib.nullcontext`, one as shipped; every JSON emitted
  is projected to `next`, `change`, `state`, `verdict`, `refusals` (the repo's path replaced) and
  the two sequences compared.
- R6: `test_a_driven_trains_steps_read_git_within_their_bound`: `git_calls()` counted inside the
  three wrapped steps over a strict drive to `done`, against `STEP_GIT_BOUND`.

## Rollback

`git revert` undoes it all: the change writes nothing outside the repo, adds no state file and
changes no record's shape. A step's memo lives only within its own process call.
