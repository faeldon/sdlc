---
id: 385
slug: git-reads-memo
kind: spec
created: 2026-12-15
updated: 2026-12-15
---

# 385 — Cache repeated git reads per command · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, each checked in the code: `factory.py`'s `git_memo()`, `_git_call()`, `_git_class()` and `_git_forget()` stay the memo's one mechanism (`factory.py:543–627`). `landing.py` and `autopilot.py` reach it as `factory.<name>`. `sdlc.py`'s `_git()` (`sdlc.py:815`) handles reads and writes alike, and many writers skip it, so it gets no memo. Every lock the factory takes goes through `_try_lock()`'s non-blocking `flock`/`msvcrt.locking`, and every wait is a `time.sleep` poll, so a wait is always a sleep. Autopilot's `run_loop()` runs its steps in a `ThreadPoolExecutor` (`autopilot.py:1569`), so more than one thread asks git at the same time there.

1. **R1. A factory command keeps git's read-only answers for its whole run.** `factory.main()` opens `git_memo()` from `repo_root()` on, around `change_root()` and the command's `run`, looked up as the module global so a test's stand-in reaches it. `test_a_factory_command_asks_each_read_once` runs `factory.main()` in-process on a read-only command that calls `load_config()` and `_base()` more than once (for example `factory.py config`). It fails if any `keep`-class argv (`_git_class()`) runs twice for the same root.
2. **R2. Every child process empties the memo before it starts.** A child started with `Popen` empties it again once it has ended. `test_every_child_process_empties_the_memo` parses each `plugins/factory/scripts/*.py` with `ast`. It fails on any function that calls `subprocess.run` or `subprocess.Popen` but calls neither `_git_forget()` nor `factory._git_forget()`. Three functions are exempt: `_git_call()`, `landing._git_run()` and `landing._git_env()`. Anything else must be in the test's own `NO_REF_MOVES` dict, with the reason it can't move a ref: `claude --version`, the memory-pressure reader, `taskkill`, `hash-object --stdin-paths` (no `-w`), and the index reads `_conflicted()` and `ls-files --stage`. This covers `landing._run_one()`, `landing._run_group()`, `autopilot.run_step()`, the agent session, `command-run`'s two calls, `_run_setup()`, `shots()` and `run_probe()`, which empty nothing today.
3. **R3. A wait or a lock empties the memo.** `_try_lock()` empties it each time it takes a lock, and every function that calls `time.sleep` empties it after the sleep. `test_a_lock_or_a_wait_empties_the_memo` opens a memo, reads `HEAD` through `factory._git()`, and moves `HEAD` with the test's own git. It then takes a lock through `_try_lock()` and reads again. That read must be git's new tip. The same AST walk as R2 fails on any function that calls `time.sleep` without calling `_git_forget()`.
4. **R4. The two long-running loops keep nothing.** `landing._run_loop()` (`train --run`) and `autopilot.run_loop()` run their whole body with the memo closed, through a new `factory.git_memo_off()` that sets `_GIT_MEMO` to `None` for its span and restores the outer value, emptied, afterwards. Each step still gets its own memo, in its own process. `test_the_loops_run_with_no_memo` wraps each loop's `write_state`/`write_train` and fails if `factory._GIT_MEMO` is not `None` at any call.
5. **R5. A read after a child process gets git's current answer.** `test_a_read_after_a_child_is_gits` is marked `real_processes` and listed in `REAL_PROCESS_TESTS`. Under an open memo it reads a branch tip, then runs a real `landing._run_one()` child that commits on that branch, then reads again. The second read must equal the test's own `git rev-parse`.
6. **R6. An in-process step behaves like a real child towards the memo.** In `tests/in_process.py`, `_as_a_child(step=True)` no longer refuses when `_GIT_MEMO` is open. It saves the parent's memo, starts the step with `_GIT_MEMO = None` (so the step's own `main()` opens a fresh one), and on the way out, an exception included, restores the parent's memo emptied. `EXEMPT["_GIT_MEMO"]`'s reason is reworded to match. `test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents` replaces the `_GIT_MEMO` half of `test_an_in_process_call_refuses_under_a_held_lock`. It checks three things: the step sees `None` on entry, a tip the step moved is read anew by the parent afterwards, and the parent's memo object is the same one, now empty.
7. **R7. The factory reads a checkout's common dir and main checkout once per process.** `_slot_dir()` caches by resolved checkout in `_COMMON_DIRS`, and `main_checkout()` in `_MAIN_CHECKOUTS`. A failed read is never cached, as `sdlc.main_root()` already rules. Both go in `in_process.RESET` as `("factory", …)` entries, and `_bound()` learns to resolve `factory`. `test_the_factory_keeps_a_checkouts_constants` fails if a second call starts git, or if a call outside git is cached. `test_every_module_cache_is_reset_or_named` also seeds both caches and fails if an in-process call doesn't empty them.
8. **R8. `sdlc.py`'s `_change_trees()` lists worktrees once and probes for a rebase only where HEAD is detached.** It parses one `worktree list --porcelain`. It calls `_rebase_branch()` only for an entry with no `branch` line, because a checkout with a branch out is never mid-rebase. `test_change_dirs_lists_worktrees_once` builds a main checkout, two change worktrees and one stopped mid-rebase. It fails if `change_dirs()` returns anything other than those three folders, if it starts more than one `worktree list`, or if `rev-parse --git-path` runs in any checkout but the detached one.
9. **R9. `sdlc.py` reads a checkout's common dir once per process.** A new `git_common_dir(root)` caches by resolved checkout in `_COMMON_DIRS`, never caching a failure. `main_root()` and the four direct readers (`sdlc.py:3844`, `:3870`, `:4013`, `:4104`) all go through it. `_COMMON_DIRS` goes in `in_process.RESET`. `test_the_common_dir_is_read_in_one_place` fails if `--git-common-dir` appears anywhere in `sdlc.py` outside `git_common_dir()`, or if two calls for one checkout start git twice.
10. **R10. Nothing a host can see changes.** `test_the_memo_changes_no_reading` and `test_the_step_memos_change_no_step` pass with `git_memo` stood out everywhere, `main()`'s memo included. `test_each_landing_step_opens_one_memo_for_its_call` keeps its emit-side check, that each landing step emits with a memo open. Its return-side check moves to `main()`: the test fails if any memo outlives a `factory.main()` call. A step's own memo, opened inside `main()`'s, is the same memo and closes only with `main()`. The rest of `./check.sh` passes unchanged.
11. **R11. A driven train takes at most half its old git processes.** Shape: `test_the_step_memos_change_no_step`'s memo-on train of two, `--check "test ! -f bb.txt"`, driven to `done`. `test_a_driven_train_of_two_starts_few_git_processes` counts every git process that train starts, in-process steps included (a `git_calls` variant that also counts calls made while `in_process.inside()`). It fails above `TRAIN_GIT_BOUND`. That constant is set to the measured count plus 10%, and must be no more than half of the same count taken on the base branch before the change. Both figures go in the constant's comment.
12. **R12. The change records its figures.** `notes.md` has a `## Measurements` section that gives, before and after the change, the whole suite's git process count and wall time under `-n auto` (measured as in Verification), and `test_the_step_memos_change_no_step`'s time alone. A `checks.md` section, `## The measurements are recorded`, exits 0 while that section holds the words `git processes` and `wall` and both a `before` and an `after` figure for each.

## Design

**One memo, a command long, emptied at every boundary it can't see across.** `factory.main()` opens `git_memo()` around everything after `take_markers()`, so `repo_root()`, `change_root()` and the command share it. `git_memo()` already nests: an inner `with` is the same memo. So the existing scoped openings (`load_config()`, `cmd_gate(land=True)`, the four landing steps and `cmd_train`'s reading) stay as they are. They still matter when a test calls a `cmd_*` function directly, bypassing `main()`. `_base_factory()`'s `show <base>:.sdlc/factory.toml`, `_base()`'s `rev-parse --verify`, and `main_checkout()`'s `worktree list --porcelain` are all `keep`-class, so each is asked once per command until a write. No reader changes.

Under a command-long memo, a kept answer could outlive a change made by something else:

- **This process's own git writes.** Already handled: `_git_call()` and `landing._git_run()` empty the memo before any `write`-class argv.
- **A child process** (R2): `sdlc.py`, a host's check, an agent session, a loop step, a probe, `[ui] serve`. `subprocess.run` blocks the only thread that reads, so emptying before it starts is enough. A `Popen` child runs alongside the parent, so the memo is emptied again once it has ended. The AST test makes this hold for every call site added later, the way `test_landing_starts_git_only_through_its_runner` (326 R2) does for git calls.
- **Another process, during a wait** (R3). Every factory lock is non-blocking with a sleep poll, so emptying the memo in `_try_lock()` on success, and after every `time.sleep`, closes the window. A read after taking the train run lock, autopilot's lock or a machine slot is always git's. `cmd_gate`'s existing empty-after-slot (`factory.py:6456`) stays.
- **The two long-running loops** (R4). `train --run` runs for minutes and `autopilot --run` for hours. Autopilot's runs steps on worker threads, which would share and mutate one process-wide dict. `git_memo_off()` closes the memo for each loop's body. Their reads are few, while each step, a process of its own, opens its own memo in `main()`. A thread-safe memo would cost more than it saves here.

Reads of the working tree and the index stay `pass`, as `_git_class()` already rules. This change adds no verbs to `_GIT_KEPT`.

**Per-process constants** (R7, R9). A checkout's common dir, and the first entry of `worktree list` (the main checkout), can't change while a command runs. The factory polls `_slot_dir()` inside `machine_slots()`, and each poll's sleep empties the memo, so the memo alone wouldn't save those reads. `_COMMON_DIRS` and `_MAIN_CHECKOUTS` copy the shape of `sdlc.py`'s `_MAIN_ROOTS`: keyed by `root.resolve()`, filled only on success. In `sdlc.py`, `git_common_dir()` holds the one `rev-parse --path-format=absolute --git-common-dir`, and `main_root()` becomes `git_common_dir(root).parent`. Each process keeps its own copy, so `factory.py` still never imports `sdlc.py`.

**`sdlc.py`'s change folders** (R8). `_change_trees()` calls `worktrees()`, which reads the porcelain, and then reads it again itself. It also runs `_rebase_branch()`, two `rev-parse --git-path` calls, for every checkout that isn't on a change branch, the main checkout included. The fix reads the porcelain once, collects each entry's path and `branch` or `detached` line in one pass, and probes only detached entries. `worktrees()` keeps its signature and its pinned copy in `factory.py`. The new pass is a private helper beside it.

**The in-process harness** (R6). The refusal was there because a real child never shares its parent's memo. Once `main()` holds one for `train --run`, every in-process step would hit the refusal. The harness now does what the process boundary does: the step starts with no memo, and the parent finds its memo emptied, just as R2 empties it after a real child. Each `RESET` entry for `factory` is emptied before each call, like `sdlc`'s.

**The tests that change shape.** `test_each_landing_step_opens_one_memo_for_its_call` (326 R3) asserted that a step's memo was gone when the step returned. Under `main()` a step's memo is `main()`'s, so the assertion moves to `main()`'s return (R10). The measured figures go in `notes.md` (R12) and in the comment on `TRAIN_GIT_BOUND` (R11). `STEP_GIT_BOUND` (175) stays and should now pass with room to spare. Lowering it is the builder's choice, noted.

**Edge cases.**

- A command that fails or raises: `git_memo()`'s `finally` already empties the memo.
- A `keep` read that failed: kept as a failure, as today. Any write or child empties it, so a branch made afterwards is seen.
- Autopilot's step threads: they run under `git_memo_off()` (R4), and `git_memo_off()` is entered only on the main thread, before the pool starts.

## Contracts touched

- **`factory.py` never imports `sdlc.py`.** Each script keeps its own memo and constants, and nothing is shared through a file or the environment.
- **Modules loaded by path.** `landing.py` and `autopilot.py` reach `git_memo_off()` and `_git_forget()` as `factory.<name>`, through their bound globals. Neither imports `factory.py`.
- **`[review] sensitive`: `landing.py` and `autopilot.py`.** Both are edited (the loops, `_run_one`, `_run_group`, `run_step`, `run_probe`), so the change gets the deep review. Their landing and autopilot behaviour stays byte-for-byte the same under R10.
- **The train's and close's locks are read fresh.** Close's `_main_lock()` lives in `sdlc.py`, which keeps no memo. The factory's own locks empty the memo when taken (R3).
- **REVIEW.md, "Git state read after the step that changed it".** This is the failure this change could cause. R2 through R5 are its checks, and R10 shows the landing's readings unchanged.
- **REVIEW.md, "A path compared as text".** The cache keys are `root.resolve()`, the same as `_MAIN_ROOTS`. Paths read from git's porcelain are compared as `Path`s, as today.
- **`in_process.RESET` / `test_every_module_cache_is_reset_or_named`.** The three new caches go in `RESET`, and `_GIT_MEMO`'s `EXEMPT` reason is reworded (R6, R7, R9).
- **`git.base`: never write `main` into a git call.** New tests take their branch from fixtures. `test_no_git_call_names_main_itself` still applies to `sdlc.py`.
- **The scripts run on Windows.** Nothing platform-specific is added. `_try_lock()`'s empty goes after the platform branches, on the shared success path. The new tests that use no POSIX fakes are marked `portable`.
- **The factory's host commands.** Which host commands run, and when, is unchanged. Only the memo around them changes.

No invariant needs to change.

## Alternatives rejected

- **Opening the memo only around each command's reading phases** (intent's open question 1, the other choice). This is the current approach, extended. Every hot reader (`_base`, `_base_factory`, `_all_checkouts`) is called from dozens of sites, each needing its own `with`, and a site forgotten later costs time silently. With `main()` the rule lives in one place, and R2/R3's AST checks make every boundary safe mechanically.
- **A memo in `sdlc.py`.** Its `_git()` carries writes as well as reads, and many writers skip it (`_git_input`, `_git_err`, `_git_env`, `_push`, the trackers, host commands, close under `_main_lock()`). Classifying them all would mean a copy of `_git_class()` to pin and a hand-kept list of writers. The hot `sdlc.py` reads are fixed structurally instead (R8) or are per-checkout constants (R9).
- **Caching `change_dirs()`'s result per command.** `new` adds a worktree and `close` removes one in the middle of a command, so a kept list would need invalidating at each of `sdlc.py`'s writers, which brings back the previous alternative's problem. After R8 a `change_dirs()` call costs one git process.
- **A thread-safe memo for autopilot's loop.** It would save a handful of reads in a loop that waits minutes on agent sessions. It would also put a lock around every git read in every command (R4).
- **Adding verbs to `_GIT_KEPT`** (`for-each-ref`, `ls-tree`, read-form `config`). Each one is a new way to read stale data. The intent's figures show the cost lies in verbs already kept. That belongs in a later change, if a profile after this one shows an unrecognised read is hot.
- **Cutting the test fixtures' own `init`/`add`/`commit`** (9% of the suite's spawns, intent's open question 4). That is test-harness work with no host-visible effect and different risks, so it is better as a fixture-template change after this one.

## Verification

- `./check.sh`: ruff, the format check and pytest all green, then `claude plugin validate --strict` ok. The new tests (R1–R9, R11) are among those passed.
- `uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step --durations=1`. Healthy: one pass, its time under 10 s on the machine the baseline was taken on (it was 14–16 s). This one is the person's to read, because a wall time depends on the machine. R11's bound is its unattended proxy.
- Counting the suite's git processes, as the 2026-12-15 baseline was taken. Put a `git` shim first on `PATH` that appends one line to a log file and `exec`s the real git. Then run `time uv run --group dev pytest -q -n auto` and `wc -l` the log. Do this on the base branch and on the change, on the same machine (10 cores). Healthy: the change's count is markedly below 274,170 and its wall time below 695 s. Both pairs go into `notes.md`'s `## Measurements` (R12). This is the person's check, since it measures the machine as well as the code.
- `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.

