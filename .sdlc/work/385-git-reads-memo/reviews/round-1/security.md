VERDICT: PASS

## Notes

This change speeds things up by keeping git's answers for longer. It adds no new input, command or permission. The security question is whether a kept answer could outlast a ref move, so that a landing lands onto the wrong commit or close misses a worktree it should remove. I found no Critical or High finding.

**Trust boundaries reviewed (STRIDE):**
- **Ref state that other processes change.** Other trains, autopilot steps, agent sessions, a host's check or probe, and `[ui] serve` can all move refs under the factory. The risk is tampering or a wrong landing from a stale `rev-parse` or `worktree list`.
  - The memo is emptied before every child process: `_run_one`, `_run_group`, `run_step`, `_claude`, `command-run`, `_run_unheld`, `_run_setup`, `shots`, `run_probe` and `_serve`.
  - It is emptied again after each `Popen` child ends. `run_probe` uses `finally` for this, so a timeout or exception path is covered too.
  - It is emptied on every lock taken through `_try_lock()` and after every `time.sleep`. Every factory lock is non-blocking: the only `flock` and `msvcrt.locking` calls are in `_try_lock` (I grepped for both). So anything read under a lock is read fresh.
  - `tests/test_git_reads.py`'s AST walk keeps future call sites to this rule.
- **Threads.** The only thread pools are in `autopilot.py`: `run_all` at line 709 and `_run_loop` at 1578. Every caller of `run_all` sits inside `run_loop`, which now runs under `git_memo_off()`, so no worker thread shares the process-wide dict. I grepped for `Thread`, `threading` and `concurrent.futures`.
- **D2, the `train_running()` probe** (`_try_lock(fd, forget=False)`). The probe reads nothing while it holds the lock and releases it at once, so not emptying the memo opens no window.
- **`sdlc.py` `_change_trees()` (R8).** It probes for a rebase only on entries with no `branch` line. A worktree that is mid-rebase is detached, so it shows no branch and is still found. A bare entry is probed, as it was before. The output set is the same.
- **Per-process caches (`_COMMON_DIRS`, `_MAIN_CHECKOUTS`, `sdlc.git_common_dir`).** They are keyed by resolved path and never cache a failure. A checkout's common dir can't change while a process runs.
- **What this change doesn't touch:**
  - It adds no dependencies and handles no secrets.
  - The memo's keep, pass and write classes are unchanged: `_GIT_KEPT` and `_GIT_PASSED` are the same, and no verb was added.
  - It runs nothing new from a host's config. Nothing new reaches a shell.
  - `autopilot.pushed()` now runs its `merge-base --is-ancestor` through `_git_call()`, a keep-class read. That is correct: a push comes from a child process, which empties the memo first.

**Medium and Low findings:**
- **Low:** The R2 test checks that a function calls `_git_forget()` somewhere, not that it calls it before the child starts. A future edit could forget only afterwards and still pass. Every current site forgets first.
- **Low:** A command with no lock still keeps its answers across long stretches of Python work with no child or sleep in between. Reads outside a lock could already race before this change, so this makes no new guarantee false.

- NIT: tests/test_git_reads.py:216: the AST check accepts `_git_forget()` anywhere in a function that starts a child; checking that it comes before the `subprocess.run`/`Popen` call would match R2's "before it starts" {tests M low}

**What I checked and ran:**
- I read `intent.md`, `spec.md`, `decisions.md`, the diff of every script and the AST test's exemptions.
- I grepped for threads, other ways of starting processes (`os.exec`, `os.system`, `subprocess.call` and the like) and other locks.
- The gate record `build/round-1.gate.md` is PASS, with Scope: round. I didn't run the gate myself.
