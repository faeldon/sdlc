VERDICT: PASS

## Notes

I found no security problem in this change, at any severity.

**Trust boundaries the diff touches**
- **The worktree lock** (`sdlc.lock_worktree()`, `closing._step_remove_worktree()`). The lock reason is built from the change's folder name and passed to git as an argument, never through a shell, so nothing can be injected into it. When close locks a worktree again, it reuses the reason it read from `git worktree list --porcelain`, also as an argument. The removal is never forced. A lock someone else set is never released, and a test holds that. When git refuses the removal, the old lock is put back. The factory's forced removal of its spike worktrees (`factory.py:16556`) is untouched and still removes only the spike's own worktree. Nothing else removes a change's worktree (I grepped every `worktree remove` call), so the lock blocks no other path. The lock adds a guard against losing work and opens nothing new.
- **The register's local copy** (`register_github.cached()`). This only hardens it. The copy lives in the git common dir and is read as data alone, and a badly shaped `holders` now reads as no copy, so the reader asks GitHub again. `_holders()` and `fresh()` reach the copy only through `cached()` or `_load()`, and `_load()` already turns a non-dict into `{}`, so `del kept["holders"]` can't raise.
- **`factory._git_call()` for `z` readings.** It now reads bytes and decodes them as UTF-8. A path that isn't valid UTF-8 still raises, exactly as the old text-mode reading did. It is bytes mode, so the Windows encoding rule doesn't apply. Getting `\r` right in paths also stops the change-file readers from reporting the wrong path.
- **The train's checks hash** (`train.checks_unshown()`). This closes a real time-of-check/time-of-use gap at the train's start: edit `checks.md`, put it back, and the train ran the edited checks as approved. Now the check compares the very hash `_member_entry()` records, which `landing.py:2846–2850` later matches before it runs the checks as approved. So the checks the yes covered are the ones that run. Every member entry gets `checks_sha` from `_member_entry()`, so the new `changes[...]["checks_sha"]` lookup can't fail on a missing key. D2 is sound: a batch's own approval still goes through `accept_due()`.

**Low / Info**
- Close releases any lock whose reason starts with `sdlc change`, not only this change's own reason. A lock someone set by hand with a reason that happens to start that way would be released. Even then, git still refuses to remove uncommitted work, so this isn't exploitable.
- When locking again after a refused removal fails, nothing is said. The worktree is then left unlocked but in place, and the close still reports git's refusal. This is Info only.
- D3 (the same `\r` fault in `sdlc.py`'s own NUL-separated readers) is correctly kept out of scope. It is about getting paths right, not a security issue.

- NIT: scripts/closing.py:2142: match the lock against the reason for this change (`lock.startswith(f"{sdlc.WORKTREE_LOCK} {c.name}:")` or `== sdlc.lock_reason(...)`), not the bare prefix, so a hand-set lock that happens to start with `sdlc change` is never released {robustness S low}

**What I checked**
- I read `intent.md` (Tier 1, no spec), `decisions.md`, the gate record (`build/round-1.gate.md`, PASS, `Scope: round`) and the full diff.
- I read the new `tests/test_worktree_lock.py`, the `train --begin` flow at `train.py:880–1020`, and how `landing.py` uses the recorded `checks_sha`.
- I read `register_github._load()`, `fresh()` and `_holders()`, and `sdlc._git_err()`.
- I grepped every `worktree remove` and `--force` call in the scripts and skills.
- I ran no tests; the gate's record covers them.
