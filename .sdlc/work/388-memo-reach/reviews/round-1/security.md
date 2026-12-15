VERDICT: PASS

## Notes

I found nothing Critical, High or Medium. This change is about speed. Its only security question is whether caching git's answers could give a stale policy read, which could let a change escape the base branch's `factory.toml` or `[git] base` policy. I checked that question at each trust boundary the diff touches.

**Trust boundaries checked**
- **The base branch's policy (`_base_factory()`, `_base()`).** `factory.toml` on the base branch decides what a change may do unasked, so a stale read here would matter. The new `_BASE_FILES` cache (`factory.py:957`) is keyed by `(common dir, commit id, path)`. The commit id comes from a fresh `rev-parse --verify -q <ref>` on every call, and that call still follows 385's emptying rules. A commit id names fixed content, so a cached text can't go stale. A base branch that moves gets a new id and is read again. The common dir keeps one repo's entry from answering another repo's read. The text is parsed on every call, so no caller shares a policy dict it could change.
  - Showing `<commit id>:path` instead of `<branch>:path` is slightly safer: the policy is read at exactly the commit that was verified, so nothing can move between the check and the read.
  - Tampering: the cache lives only in the process. Nothing is stored on disk, so no checkout or worktree can plant an entry.
- **The memo now covers every `cmd_*` (`memo_call`, `_memo_commands`).** In a real process, `main()` already held one memo for the whole command, so the decorator nests into that same memo. Nothing in production gets a wider span. In-process callers (tests, the train driver's steps) now get the span `main()` always had.
  - The emptying rules live in `_git_call()` (on writes) and at the boundaries: child processes, `_sdlc()`, `_run_check()`, locks, sleeps, and `cmd_gate`'s slot taken. Those rules don't depend on who opened the memo.
  - The paths that wait or hand off still empty the memo: `cmd_agent`'s session (a child process), `cmd_command_run`, and `train --run`'s loop (`git_memo_off()`).
  - Removing the explicit `with factory.git_memo()` blocks from `landing.py` (a sensitive path) changes no behaviour. The binding wraps those same functions.
- **Threads (R7).** Worker threads now neither read from nor store into the main thread's memo. That closes a path where an autopilot worker could have been served an answer the main thread cached. A worker's write still empties the memo, which is the safe direction.
- **Injection.** No new subprocess, shell or path built from untrusted input. `show` now takes git's own commit id rather than a branch name from config, which is narrower than before.
- **Secrets, dependencies, destructive operations.** None are added. `functools` and `threading` come from the standard library.

**Low / Info**
- In `_git_call()` (`factory.py:672`), a worker thread's write calls `_GIT_MEMO.clear()` on the main thread's dict while the main thread may be using it. Under the GIL `dict.clear()` is atomic, and the worst outcome is one extra git read on the main thread. This is not exploitable.
- `decisions.md` D1 (a test that depends on the session's `BASH_MAX_TIMEOUT_MS`) is the builder's finding, not a security one. I don't raise it again.

**What I checked and ran:** I read `intent.md`, `spec.md`, `decisions.md` and the gate record `build/round-1.gate.md` (round scope, PASS). I read the diff of `factory.py`, `landing.py` and `tests/in_process.py`, and the `_git_forget()` and `_git()` helpers. I ran no tests and not the gate.
