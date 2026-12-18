---
id: 451
slug: a-handed-off-close-lets-the-lock-go-after-its-close-commit
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 451 — A handed-off close lets the main lock go once its Close commit is made · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Here, "parent" is the close running main's script that took `_main_lock()` before its merge, and "child" is the close that runs the merged code (`_handoff(..., "merged", ...)`). The tests named here go in `tests/test_train.py`, next to the existing handoff tests.

1. **R1.** A parent asks for the release only when it holds the lock itself. `_handoff()` passes `LOCK_RELEASE_ENV`, holding a fresh token, next to `LOCK_HELD_ENV` only when three things are true: its caller gave it a `release`, this thread holds the lock file at depth exactly 1, and that hold is the thread's own OS lock, not one `_inherit_lock()` recorded. Otherwise it passes `LOCK_HELD_ENV` alone, as now, or nothing when the lock isn't held, which is the `home` handoff. Check: `test_the_handoff_asks_for_the_release_only_on_its_own_hold` (portable). It records the child's environment as the existing test does in four cases: no hold, its own hold, an inherited hold, and a nested hold (depth 2). It fails if the variable appears in any case but the second.
2. **R2.** A child that was asked says so once its `Close` commit is made, and not before. A close given both variables does three things after its `remove folder` step succeeds and its own hold is closed, before `_step_tell_issues()` or any later step runs. First it sets its inherited depth for the lock file to 0. Then it writes exactly one line to stderr, `RELEASE_LINE` followed by the token, and flushes it. It writes nothing when a step before that fails, the `remove folder` step included. Check: `test_a_handed_off_close_says_it_let_go_after_its_close_commit` (portable, in-process, a holder thread standing in for the parent, as in `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock`). At the moment the line is written, main's tip is the `Close` commit, the thread's depth is 0, and `_step_tell_issues()` hasn't run. The line appears once. A variant whose `_close_commit()` fails writes no line.
3. **R3.** A child that wasn't asked keeps today's behaviour. A close given `LOCK_HELD_ENV` alone, as an older parent sends it, never writes the line and keeps its inherited depth until the process ends. The same holds when the token is empty. Check: an assertion added to `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock`: stderr holds no `RELEASE_LINE`, and the depth is still 1 after `cmd_close()` returns.
4. **R4.** After it lets go, every lock the child takes is a real one. Once the line is written, a `_main_lock()` in the child takes the OS lock and waits while another holder has it. Check: `test_after_the_release_the_childs_lock_is_real` (portable). The holder thread lets go when it sees the line and takes the lock again, then the child enters `_main_lock()` (the deploy record's rewrite, or a direct call). The child must still be waiting after 0.5 s, and must finish once the holder lets go.
5. **R5.** The parent lets go when it reads the line, and only then. `_handoff()` reads the child's stderr as it arrives, on the thread that holds the lock, and drains stdout on another thread so neither pipe can fill. When it reads a line that is exactly `RELEASE_LINE` plus its own token, it calls `release` once. A line with another token, a partial line, or a second release line releases nothing. The release line is never counted as the child's last word when `_handoff()` works out why a child failed. The report it prints and the exit code it returns are the child's, as now. Check: `test_the_parent_lets_go_when_the_child_says_so` (portable). `sdlc._script_cmd` is replaced by `[sys.executable]`, and a stub `scripts/sdlc.py` under a scratch main prints the line, waits for a file, then prints a report. While the stub waits, another thread takes `_main_lock()` within 10 s. `_handoff()` then returns the stub's exit code, and its stdout is the stub's report with `ran` added.
6. **R6.** A child that never says so leaves the parent holding until it exits. When a stub exits 0 or non-zero without the line, or prints the line with a wrong token, the lock stays held until the child has exited. `_run_close_steps()`'s `with` then lets it go, as now. Check: `test_a_child_that_never_says_so_is_held_until_it_exits` (portable, the R5 stub in three shapes). While the stub waits, a second thread's `_main_lock()` hasn't returned after 0.5 s. It returns only after the stub exits.
7. **R7.** A parent that fails or is interrupted while waiting stops the child first. If any exception leaves `_handoff()`'s wait, `KeyboardInterrupt` included, the parent kills the child and waits for it before the exception goes on, as `subprocess.run` does today. Only after that does the caller's `with` let the lock go. Check: `test_a_parent_that_fails_while_waiting_stops_the_child` (portable). The stub writes its pid and then sleeps, and the test makes the parent raise while waiting: its `release` raises when the line comes, in a stub that prints one. When the exception reaches the test, the stub's process has exited (`Popen.poll()` is not None, reached through a wrapper around `Popen`).
8. **R8.** Neither variable reaches anything the child starts. `cmd_close()` pops `LOCK_RELEASE_ENV` next to `LOCK_HELD_ENV`, before `main_root()`'s first git call. Check: the `carried` assertion in `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` is extended to the new variable. No subprocess of the close sees either.
9. **R9.** End to end, the lock is free while the child pushes and deploys, and its rewrite of the deploy record waits on a real lock. A scratch copy of the plugin is set up like `test_a_close_that_hands_off_runs_under_the_parents_hold`. It has a local bare `origin`, `[git] push = ["close"]`, a `pre-push` hook that waits on file A, and `[commands] land_deploy` set to a command that waits on file B. The test closes a change that edits `scripts/` through `uv`, and checks four things in order:
   - While the push waits, the test process takes `_main_lock()` within 10 s, then lets it go and writes A.
   - While the deploy waits, the test takes the lock again and writes B. While the test still holds the lock, the deploy record still shows the change as `pending` after 1 s.
   - Once the test lets go, the close exits 0 with `ran: merged code`, `push` and `deploy` in `done`, and no deploy record entry left.
   - Main's first-parent subjects start with `Close …` and then `ship …`.

   Check: `test_a_handed_off_close_frees_the_lock_after_its_close_commit` (`real_processes`, skipped without `uv`).
10. **R10.** On Windows, the process that took the lock is the one that lets it go. The parent unlocks its own descriptor through `release`, and no lock is handed between processes. The new `subprocess.Popen` names `encoding="utf-8"`, and no module for a single platform is imported at the top of the file. Check: `tests/test_windows.py`'s existing scans (`test_every_text_subprocess_names_its_encoding`, `test_no_shell_true_anywhere`, `test_no_script_imports_a_one_platform_module_at_the_top`), plus R1–R7's tests marked `portable`, which CI's Windows job runs.
11. **R11.** The docs say the hold ends at the child's `Close` commit. AGENTS.md's *Closing* paragraph says a handoff inherits the hold through `LOCK_HELD_ENV` until the child's `Close` commit, when the child says so and the parent lets go. The same goes for `closing.py`'s module docstring, the comment above `_LOCK_DEPTH`, and the docstrings of `_inherit_lock()`, `_handoff()`, `cmd_close()` and `_run_close_steps()`. None of them still says the child holds the lock for its whole life when it was asked to release. Check: the `checks.md` section `## The docs say the hold ends at the child's Close commit`. It uses `grep` to find `LOCK_RELEASE_ENV` in AGENTS.md and in each named docstring, and to confirm `_inherit_lock()`'s docstring doesn't say "for the life of the process" without a qualifier.

## Design

**What I took as given, and checked in the code.** Close is three processes in this repo:
- The first is the skill's own script. It hands off "home" before taking any lock, so it passes nothing (`cmd_close()`, line 1155).
- The second is main's script. It takes `_main_lock()` at the merge, then hands off "merged" from inside its `ExitStack` hold (`_run_close_steps()`, 1389–1416).
- The third is the merged code. It inherits depth 1 (`_inherit_lock()`) and runs every remaining step.

The second process lets go only when the third exits, because `subprocess.run` blocks. Depth is thread-local, and `_main_lock()` takes the OS lock only at depth 0. A host's close never hands off, because `_own_repo()` is false there. A close that finds main already merged doesn't hand off either, because `_merged_scripts()` sees no move.

**The signal is one line on the child's stderr.** It is `RELEASE_LINE` (`"SDLC-LOCK-RELEASED "`) followed by the token the parent put in `LOCK_RELEASE_ENV` (`"SDLC_LOCK_RELEASE"`, a `secrets.token_hex(8)`). The child's stderr is free for this: its report goes to stdout, and every command it starts captures its own output. The token means a stray or copied line releases nothing, and the child only says something when it was asked.

**Parent side, in `_handoff(main, argv, ran, report, release=None)`.**
- It asks only under R1's three conditions. To tell its own OS lock from an inherited one, `_inherit_lock()` records the key in a thread-local set (`_LOCK_DEPTH.inherited`).
- `_run_close_steps()` passes `release=hold.close` on the "merged" handoff. The "home" call passes nothing, so it is unchanged.
- In place of `subprocess.run`, it starts a `subprocess.Popen` with both pipes, `encoding="utf-8"` and the same environment as now.
- A `threading.Thread` reads stdout into a list. The calling thread reads stderr line by line. On the first exact match it calls `release()`, so `_main_lock()`'s `finally` runs on the thread that entered it, keeping `_lock_depth()` correct. Every other line is kept for the `why` it already works out.
- At the end of stderr it joins the reader and calls `wait()`.
- The whole wait sits in `try: … except BaseException: proc.kill(); proc.wait(); raise` (R7), as `subprocess.run` does today.
- `hold.close()` on an `ExitStack` already closed is a no-op, so the `with` that ends after `_handoff()` returns does nothing when the line came, and lets go as now when it didn't (R6).

**Child side.**
- `cmd_close()` pops `LOCK_RELEASE_ENV` with `LOCK_HELD_ENV` (R8) and passes it to `_inherit_lock(main, held, release=token)`. That stores the token for the key in a thread-local, but only when the hold is inherited.
- A new `_hand_back(home)` takes the token out. If it was set and the depth is exactly 1, it sets the depth to 0, removes the key from `inherited`, and then prints the line with `flush=True`. Zeroing the depth before printing is the intent's constraint. With any other depth it does nothing, so the parent's hold stands until the process exits, which is the safe failure.
- `_run_close_steps()` calls `_hand_back(main)` immediately after each of its two `hold.close()` calls: after `remove folder`, and at `remove worktree` for a drop's `record`. It is idempotent, so the second call does nothing.
- So the line comes only once the `Close` commit is on main, before `_step_tell_issues()`, the worktree, the branch, the push, the deploy and the cleanup.
- The deploy's `pending` entry is written inside `_step_remove_folder()`, under the hold and before the release. So another close's merge is still refused by `_step_merge()`'s `_open_deploys()` while this deploy is open (448 R9). Without a deploy, another close may merge once the lock is free, just as a host's close already allows.
- After the release, `_step_deploy()`'s `with _main_lock(c.main)` takes a real OS lock (R4, R9).

**Versions.** The parent is the base branch's script and the child is the merged code. If the parent is new and the child old, the child ignores the variable and never prints, so the parent holds until it exits: today's behaviour, and `LOCK_HELD_ENV`, which the old child pops, guards it. If the parent is old and the child new, the child is never asked, so behaviour is also today's (R3). Release happens only when both are this code or later. This change's own landing therefore still holds the lock to the end, and the next landing that touches `scripts/` is the first to release early.

**Names.** `LOCK_RELEASE_ENV`, `RELEASE_LINE` and `_hand_back` go in `closing.py` and are added to `CLOSING_NAMES` in `tests/test_modules.py`. Its `test_close_push_and_the_lock_live_in_closing` keeps them there.

**A limit that doesn't change.** If the parent is killed by a signal it can't catch before the line, the OS frees its lock while the child still counts its inherited hold. That is true today and the change doesn't make it worse. Dealing with it would need the child to watch its parent, which the intent doesn't ask for.

**Boundaries.**
- Always: the release comes after the `Close` commit, from the process that took the lock. A child that isn't asked, or whose depth is unexpected, keeps today's hold.
- Asks first: nothing new. Close's own question still covers every step.
- Never: a new file, a hand-over of the OS lock between processes, a timeout on the wait, or a change to the `home` handoff, to a host's close, or to any step's order.

## Contracts touched

- **Close holds `_main_lock()` from its merge to its `Close` commit, and a handoff inherits it through `LOCK_HELD_ENV` (AGENTS.md, *Closing*).** The span is kept. The child signals only after `remove folder` succeeds, and the parent lets go only on that signal, so nothing can come between the merge and the `Close` commit. What changes is the policy text: "inherits it" becomes "inherits it until the child's `Close` commit" (R11). That narrows the rule to the guarded span and widens nothing, but it is an edit to AGENTS.md, so it's said here.
- **`closed_changes()` reads each `Close` commit's first parent as its change.** This still holds because no `File` commit can land before the `Close` commit, which R9's subject check pins.
- **The deploy record (448 R8, R9).** `pending` is still written under the hold with the `Close` commit, and the rewrite after the deploy still runs under `_main_lock()`, now a real one. `_open_deploys()` still refuses another close's merge while a deploy is open.
- **The scripts run on Windows.** There is no `fcntl` or `msvcrt` import at the top, the `Popen` is a text one and names `encoding="utf-8"`, there is no `shell=`, and the lock is let go by the process that took it (R10).
- **Variables are taken out of the child's environment before any subprocess** (`cmd_close()`'s pop), now two of them (R8).
- **Writes before a WAIT, and the writes made with no WAIT.** There are none new: the signal is a line on a pipe, not a file in the git common dir.
- **`[review] sensitive`.** `scripts/closing.py` is listed, so this change gets the deep review and the security reviewer.
- **Two versions of the plugin's code in one run** (REVIEW.md). This is the parent and child pair, and it is covered under *Versions*.

## Alternatives rejected

- **A file in the git common dir that the parent polls.** A stale file left by a killed run could release a later parent unless it carries a token and gets cleaned up. It would also be a new write to list next to AGENTS.md's three, add polling latency, and depend on Windows letting a file be deleted while another process has it open. The stderr line has none of these problems and costs one reader thread.
- **A dedicated pipe through `pass_fds`.** `pass_fds` is POSIX-only, and passing a handle on Windows needs `STARTUPINFO` handle lists. A dedicated pipe buys nothing over stderr, which the child doesn't otherwise use.
- **A marker on stdout.** Stdout is the child's JSON report, which `_handoff()` parses whole, and mixing in a marker would mean parsing it line by line.
- **The child taking the lock itself (the subtraction).** The parent would let go before the handoff and the child would take its own lock. Between the two, a `File` commit could come between the merge and the `Close` commit, which breaks the contract. An OS lock can't be handed over atomically, least of all an `msvcrt` lock.
- **Not handing off after the merge, or handing off before it.** Then the merged code wouldn't be what makes the `Close` commit, which is the reason the handoff exists (a change closes on its own close).
- **The parent detaching once it gets the line.** Skills read the parent's stdout as close's report and its exit code as close's outcome, so the parent has to stay until the child is done.
- **Holding the lock until the push.** This is the intent's third open question, and it's left to you below. The Outcome asks for the same release point as a host's close.
- **A timeout on the wait.** Nobody asked for one, and a close the parent abandons midway would leave a half-finished landing.

## Verification

- `uv run --group dev pytest tests/test_train.py -q -k "handoff or hand_back or release or lets_go or says_so or stops_the_child or frees_the_lock"`: every R1–R9 test passes. The `real_processes` test skips only when `uv` is missing.
- `uv run --group dev pytest -q -m portable`: passes. It includes R1–R7 and `tests/test_windows.py`'s scans, which CI's Windows job runs too.
- `uv run --group dev pytest tests/test_modules.py -q`: passes with the new names in `CLOSING_NAMES`.
- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all pass.
- `checks.md`'s `## The docs say the hold ends at the child's Close commit` exits 0, run by ship's `accept` or the factory's `precheck`/`accept`.
- The person's check: after this change lands, the first close of a later change that touches `scripts/` should show the release. While that close is in its push or deploy, run `uv run --quiet --script scripts/sdlc.py inbox-commit` in another session (or file a seed). It should commit at once instead of waiting for the close to end. This change's own close won't show it, because its parent is the old code (*Versions*).

