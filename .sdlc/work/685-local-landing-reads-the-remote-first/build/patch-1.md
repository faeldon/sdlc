I built D4: when a close's pull changes the deploy or cleanup command that `--check`'s question named, the close now refuses, lands nothing and names the change. The new test was red before the fix and is green now, and the full gate passed. I ran no git command, and the work is uncommitted.

# 685 — patch round 1

## What I built

- **D4, the refusal:** `scripts/closing.py`'s `_landing_refusals()` records the local base's tip before the pull. When the run's pull moves the base (`pulled`), the new `_commands_changed()` compares the deploy and cleanup commands at the old base with those at the pulled one. It uses the same `_deploy_plan()`, `_cleanup_plan()` and `_commands()` that `--check` and the run use.
- **What the person sees:** if either command differs, close refuses before its merge, with nothing landed. The refusal names which command changed, with its old and new text (for example `deploy command from 'echo one' to 'echo two'`), and says to run `/sdlc:close --check` again so the question names the new command.
- **When the cleanup counts as changed:** a cleanup that starts or stops running across the pull counts as a change, since `_commands()` gives `None` for one that doesn't run.
- **No loop:** the base stays pulled after the refusal, so `--check` then reads the new command and the next run lands. The test covers both steps.
- **Docs:** `docs/REFERENCE.md`'s *Starting from the remote's base* paragraph gains a sentence on this refusal, rewrapped to 100 columns. `_landing_refusals()`'s docstring names it.

- BUILT: D4: close's run refuses, before its merge and with nothing landed, when its pull changed the deploy or cleanup command its question named. The refusal names which command changed, from what to what, and asks for `/sdlc:close --check` again (`_commands_changed()` in `scripts/closing.py`).

## Test added

`tests/test_base_pull.py::test_a_pull_that_changes_a_command_the_question_named_refuses_the_close`, run once for the deploy command and once for the cleanup command. The test:
1. Runs `--check` and sees `echo one`.
2. Pushes a config naming `echo two` to the remote, and rebases the branch onto it.
3. Runs the close: it pulls, refuses with code 1 and `done` empty, and the refusal names the old command, the new one and `--check`. The base sits at the remote's tip and the worktree is kept.
4. Runs `--check` again, which names `echo two`, and the close then lands.

## Prove it can fail

- **Before the fix:** both cases went red on `assert (0 == 1)`; the close landed with the new command.
- **With the fix in, broken on purpose:** I edited `_commands_changed()` to always return `None`. Both cases went red on the same assertion. I restored it, and they are green.

## Evidence

- `pytest tests/test_base_pull.py -k changes_a_command`: 2 failed before the fix, 2 failed with `_commands_changed()` broken, and 2 passed once restored. With the R3 and R4 tests alongside: 5 passed.
- `pytest tests/test_base_pull.py tests/test_modules.py`: 292 passed.
- `ruff check` and `ruff format --check` on `scripts` and `tests`: clean.
- `sdlc.py accept 685`: passed, no problems, no warnings.
- `factory.py check 685`: static tests 8 passed, remote gate run 52669174758 passed, and `claude plugin validate` printed `✔ Validation passed`.
