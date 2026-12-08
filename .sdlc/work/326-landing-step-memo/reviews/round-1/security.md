VERDICT: PASS

## Notes

**Trust boundaries the change touches.** This change adds no new input and no new way to run anything. It changes when the factory trusts git answers it has already stored. The risk is tampering or a wrong ref: a landing step reads a ref it kept from before something moved it, then commits, rebases or resets against the wrong commit. A host's check, a git hook, `sdlc.py` or another worktree's close could each move one. I went through every place a process starts inside the four steps that now open a memo:

- **The landing's own git calls** (`landing._git_run()`): they empty the memo before anything `_git_class()` calls a `write`. That covers the commit, `commit --amend` (in `_relanded_by_person()` and `_say_fixed()`), both `rebase --onto` calls, both `rebase --continue` calls and `reset --keep`. Since `_git_class()` counts any argv it doesn't recognise as a write, it errs toward emptying the memo. The two binary reads (`show`, `cat-file blob`) are never stored.
- **`factory._git()` / `_git_call()`:** these are unchanged and already empty the memo before a write.
- **`_sdlc()`:** it already empties the memo before `sdlc.py` runs (factory.py:8338). That covers `ship`, `close` and `next-entry`.
- **Host commands:** `_run_check()` now empties the memo before `[commands] check` or `build` runs, so whatever a hook commits is seen afterwards. In `cmd_gate()`, `_tree_hashes()` runs both before and after the check, and both readings are taken with the memo freshly emptied. So the "tree unchanged" check can't be fooled by a stored answer.
- **The gate slot wait:** the memo is emptied once the slot is taken, so nothing stored before a wait of up to `SLOT_WAIT` is used after it.
- **Other `subprocess` calls in landing.py:** I grepped for them. The only two are `_run_one()` and `_run_group()`, which start child steps of the train loop, and the loop holds no memo. Nothing else in landing.py calls `_sh(`, `_claude(` or `_run_setup(`. The direct git calls left in `factory.py` (`_hand_paths()`'s `hash-object`, `read_train()`'s `diff --diff-filter=U`, `deleted_sides()`'s `ls-files --stage`) move no ref.
- **The records ledger:** `vouched()` reads the file from disk, and the memo holds only git answers, so a vouch written during a step is never served stale.
- **The memo's lifetime:** `git_memo()`'s `finally` empties it on every way out of a step, an exception included. Each step runs in its own process under `train --run`, so a stored answer can't carry from one step to the next.

**Error handling.** `_land_commit()` used to rely on `check=True` and catch `CalledProcessError`. Now it checks `returncode` and keeps `except OSError`. It still gives the same words, plus a fallback when git exits with no output. That fallback leaks nothing: it uses git's own stderr and stdout, cut to the last 500 characters, as before.

**What I left out.** No secrets, no dependencies, no model output and no permission or authorization paths are touched. The R2 AST test is a good structural control: a direct git write added to `landing.py` later fails the gate rather than reading a stale answer.

**Checked:** `intent.md`, `spec.md`, the full diff of `factory.py` and `landing.py`, every `subprocess` call in both modules and whether a landing step can reach it, and `_sdlc()`'s memo emptying. The gate record `build/round-1.gate.md` shows PASS, with `./round-check.sh` in round scope. There is no `decisions.md` in the change folder. I ran no tests.
