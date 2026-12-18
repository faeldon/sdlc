VERDICT: PASS

I expect the one check in `checks.md` to pass. The change does what the spec says on every point I could exercise without running the whole suite.

## Notes
- **End-to-end path.** The spec describes a handed-off close whose child says when its `Close` commit is made. The parent then lets the main lock go, and the child's later locks are real ones. I ran the change's own named tests for that path, plus `tests/test_modules.py`. All 7 passed. They cover:
  - `test_a_handed_off_close_frees_the_lock_after_its_close_commit`, where another process takes the lock while the child is still pushing.
  - `test_the_handoff_asks_for_the_release_only_on_its_own_hold`.
  - `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock`.
  - `test_after_the_release_the_childs_lock_is_real`.
  - `test_close_holds_the_lock_from_its_merge_to_its_close`.
- **Code read.**
  - `_handoff()` asks for the release only at depth 1 on the parent's own hold. It reads the child's stderr for an exact line with a fresh token. Any exception kills the child and waits for it, so no child runs on under a hold nobody holds.
  - `_hand_back()` sets the depth to 0 before it prints the line.
  - `_run_close_steps()` calls it after `remove folder`, and also after the hold closes at `remove worktree`, which is a no-op when the first call already ran.
  - With no token (an older parent), `_hand_back()` does nothing and the hold lasts for the life of the process, as before.
  - The `home` handoff passes no `release`, so it is unchanged.
- **Gate.** I did not rerun it. The gate record `build/round-1.gate.md` shows PASS for this round (`Scope: round`).
- **`checks.md`, "The docs say the hold ends at the child's Close commit": I expect it to pass.** I did not run it. I ran only its `_inherit_lock` function-body test, which prints 1 for `for the life of the process` and nothing for `waits on this process, for the life`. Together with the sed in that check, that gives the pass it needs. Reading each clause against the code as it stands:
  - AGENTS.md's *Closing* paragraph contains `inherits it through `LOCK_HELD_ENV` until the child` once its whitespace is flattened, and it names `LOCK_RELEASE_ENV`.
  - The module docstring, the comment above `_LOCK_DEPTH`, and the docstrings of `_inherit_lock()`, `_handoff()`, `cmd_close()` and `_run_close_steps()` all name `LOCK_RELEASE_ENV`.
  - `_inherit_lock()` no longer says "waits on this process, for the life of the process". "for the life of the process" survives only in the "with none, as an older parent passes it, it stands for the life of the process" clause, which the check's sed strips.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_train.py -k "handed_off or handoff or after_the_release or holds_the_lock" tests/test_modules.py 2>&1 | tail -15
$ f=scripts/closing.py; fn() { awk -v s="def $1(" 'index($0, s) == 1 {on = 1; print; next} on && /^(def |@|class )/ {exit} on {print}' "$f" | tr -s '[:space:]' ' '; }; fn _inherit_lock | grep -c 'for the life of the process'; fn _inherit_lock | grep -F 'waits on this process, for the life'; echo done
```
