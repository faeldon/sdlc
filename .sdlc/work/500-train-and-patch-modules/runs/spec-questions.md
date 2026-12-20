
I've drafted the spec as a pure move with 17 numbered requirements; the open questions in the brief are answered below, and six trade-offs are left for you.

The biggest finding: the brief's Problem lists `_amend_patch()` among what moves, but it runs `git commit --amend`, and the brief's own constraint keeps every commit in `landing.py`. I followed the constraint, so `_amend_patch()` and the code that decides what that commit stages stay in `landing.py`.

**Answered from the code**
- **Does `cmd_resolve()` go with the train?** Yes. It reads and writes the train's state (`train_names()`, `write_train()`, `_stacked_now()`, `_train_cleared()`). Its `--onto` is the train's `resolve` step in `TRAIN_STEPS` and `RUN_STEPS` (`landing.py` 4715–4743), and its replay is keyed by the state's kept stages (5386–5387). Outside a train it only rebases onto the base. Its rebase helpers go with it. It calls landing's `_amend_record()`, `_land_refused()`, `_git_run()` and `_status_entries()` through `factory.landing`.
- **Does the patch module take the round's commands from `factory.py` too?** Yes: the commands and their own readers (R4's list, about 700 lines, `factory.py` 8081–8640). From `landing.py` it takes only `patch_unamended()` and `patch_amended()`. These stay in `factory.py`:
  - the round's constants and record readers, because core's copies are pinned to `vars(factory)` and to `factory.patch_state()` (`tests/test_modules.py` 2828–2872);
  - `worktree_tree()` and `_patch_command()`, which the gate calls (7009, 7072);
  - `_patch_cfg()`, which `load_config()` calls (1048).
- **What are the modules called?** `train.py` and `patch_round.py`, bound in `factory.py` as `train` and `patch_round`. Three functions in `factory.py` bind a local `train` (4824, 4867, 4900); they're renamed, and R13 keeps the name free.
- **"Every name still reachable where they reach it."** I read this as: each name is defined once, and tests reach it where it now lives. An alias would leave a test's stand-in on a copy the code never calls, so R7 forbids aliases.
- **Pins that would have broken silently.** Several checks name `landing.py` by file and would stop covering the moved code without a word:
  - `test_landing_starts_git_only_through_its_runner` and `test_every_landing_call_to_an_own_script_command_is_pinned`;
  - the explicit file lists in `test_windows.py` and in `test_modules.py`'s `FACTORY_SCRIPTS`;
  - the round gate's `_LANDING` list;
  - the `GIT_OVERRIDES` and `GIT_PASSED` rows for `cmd_resolve`;
  - `test_board.py`'s `TRAIN_STATE` and `TRAIN_RUN_LOCK` pins, and the `landed_tip` pin.

  R8, R10, R11 and R12 carry each one over.

**Left for you**
- **The reading of "commits" (Contracts touched).** The design counts the stacking rebase and its `--continue` as branch moves, as `AGENTS.md` does, so they move to `train.py`. If you count a rebase as committing, `cmd_resolve()` and its helpers (about 400 lines) stay in `landing.py`, and `train.py` is about 1,800 lines.
- **Review depth for `patch_round.py`.** It's left off `[review] sensitive`. The cost is that `patch_unamended()` and `patch_amended()`, about 10 lines each, drop from full to light review. Listing it would put about 700 currently-light lines under full depth.
- **Round-gate trigger for `patch_round.py`.** It goes in `UNTRIGGERED`, so a patch-round change doesn't bring back about 160 s of slow tests per round. The landing's full gate still runs them. Making it a trigger instead gives earlier coverage at that cost.
- **The heat indicator's `TOP`.** Two more files in `.sdlc/function-heat.py` likely push its output past `EVIDENCE_LIMIT` at `TOP = 10`. I estimated this and couldn't run it. The design lowers `TOP` only as far as the size test needs, so each file's top-ten hotspot list shrinks; going below 8 asks you first.
- **The test-diff check (R17).** It compares the change's diff of `tests/` against `main`'s merge base. If this change lands in a train stacked on others that removed or edited an `assert` in the same test files, it could flag their lines. That's unlikely; the check prints the lines so the cause is visible.
- **Brief vs. design.** The Problem's list (`_amend_patch()`) disagrees with the Constraint (the commit stays in `landing.py`). The Constraint won, as described above.

**Nits and design notes:** none were offered and none are taken in, so the spec has no `Nits taken in:` line. No design notes were named, so none were read.
