---
id: 388
slug: memo-reach
kind: spec
created: 2026-12-15
updated: 2026-12-15
---

# 388 — Extend the git-read memo to the paths tests reach directly · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code before designing:
- `main()` opens `git_memo()` for a whole command (`factory.py:12122`). Only six other places open one:
  - `load_config()` (`factory.py:826`)
  - `cmd_gate()` with `land` (`factory.py:6590`)
  - `landing.cmd_land()`
  - `landing.cmd_land_verdicts()`
  - `landing.cmd_land_close()`
  - `landing.cmd_train()`'s plain reading

  The other 42 of the factory scripts' 48 `cmd_*` functions open none when a test or any in-process caller calls them directly.
- `_base()` (`factory.py:1313`) runs `rev-parse --verify -q <ref>` on every call. Its stdout is the base tip's commit id, which `_base()` throws away.
- `_base_factory()` (`factory.py:915`) calls `_base()` and then `git show <base>:.sdlc/factory.toml` on every call, from 66 call sites across the factory's scripts.
- The loaded modules (`landing.py`, `autopilot.py`, `holding.py`, `parking.py`) are bound to `factory` only after they load. Their source starts with `factory = None`, so a decorator written as `@factory.<name>` can't be applied when they are defined.
- Autopilot's loop runs its steps on `ThreadPoolExecutor` workers under `git_memo_off()`. `_GIT_MEMO` is one global for the whole process.
- `git_memo` is looked up as a module global when a command starts. Tests rely on standing it in with `contextlib.nullcontext` (`test_the_memo_changes_no_reading`, `test_the_step_memos_change_no_step`).

1. **R1. Every command function opens one memo for its call.**
   - Every `cmd_*` function reachable as `factory.cmd_*` or `factory.<module>.cmd_*` runs its whole call under `git_memo()`. This covers `landing`, `autopilot`, `holding` and `parking`.
   - `git_memo` is looked up as `factory`'s global each time the call starts, so a test's stand-in still reaches it.
   - Check: `test_every_command_function_opens_the_memo` (new, `tests/test_git_reads.py`) lists those functions at runtime. It fails on any that lacks the mark the memo's decorator sets, so a `cmd_*` added later without it fails the gate.
2. **R2. A command called directly asks each read once.**
   - `factory.cmd_verdicts()`, called directly from the main checkout on a change in its worktree (with no `main()`), asks git each `keep`-class question once for a root.
   - It leaves `_GIT_MEMO` `None` once it returns.
   - Check: `test_a_command_called_directly_asks_each_read_once` (new, `tests/test_git_reads.py`, `portable`), built like `test_a_factory_command_asks_each_read_once`. It fails if any `keep` call appears twice, or if a memo outlives the call.
3. **R3. Nesting and exceptions keep 385's rules.**
   - A command called inside an open memo shares it and leaves it open.
   - A command that raises still leaves no memo it opened.
   - A command called inside `git_memo_off()` opens its own memo, which ends with the call, so the loops still keep nothing across steps (385 R4).
   - Check: `test_a_command_memo_nests_and_ends_with_its_call` (new, `tests/test_git_reads.py`, `portable`). It fails if the outer memo is replaced or closed, if `_GIT_MEMO` is not `None` after a raising call, or if `_GIT_MEMO` is not `None` again inside the `git_memo_off()` span once the call returns.
4. **R4. A read after a write in a newly covered command sees the write.**
   - A function wrapped by the same decorator the commands use reads a branch tip, commits through `factory._git`, and reads again. The second read is git's new tip.
   - A build round's `cmd_gate()` called directly (now under a memo, where before it had none) still reads a tip moved during its slot wait anew.
   - Check: `test_a_write_inside_a_command_memo_is_seen` (new, `tests/test_git_reads.py`), which fails if either read is the memo's stale answer.
5. **R5. The base branch's `factory.toml` is read once per base commit.**
   - `_base_factory()` reads the file at the base tip's commit id (from the same `rev-parse --verify -q <base>` that `_base()` runs) rather than at the branch name.
   - It keeps the file's text, or that it is absent, for the life of the process. The key is the checkout's git common dir, the commit id and the path, so a test repo's entry can never answer another repo's read.
   - It parses the text on every call, so no caller shares a dict.
   - Called three times with no memo open, it starts one `show`.
   - After a commit to the base branch that changes `factory.toml`, the next call returns the new table.
   - Check: `test_the_base_factory_is_read_once_a_commit` (new, `tests/test_git_reads.py`, `portable`). It fails on a second `show` for the same tip, or on the old table after the base moved.
6. **R6. A fresh in-process step starts with the new cache empty.**
   - The cache R5 adds is named in `tests/in_process.py`'s `RESET`, so an in-process step starts with it empty, as a real child process would.
   - Check: `test_every_module_cache_is_reset_or_named` (`tests/test_land.py`), which already fails on a module-level cache that is neither reset nor exempt.
7. **R7. The memo is the main thread's alone.**
   - On any other thread, `git_memo()` opens no memo and leaves `_GIT_MEMO` as it is. `_git_call()` neither serves a read from the memo nor stores one in it there. A `write` still empties it.
   - This holds for both the new per-command memo and `load_config()`'s existing one, which autopilot's workers can reach.
   - Check: `test_a_worker_thread_never_opens_or_reads_the_memo` (new, `tests/test_git_reads.py`, `portable`). On a `threading.Thread`, it calls `factory.load_config()` and a wrapped function while the main thread holds a memo with an answer in it. It fails if the worker sees `_GIT_MEMO` replaced, gets the main thread's kept answer, or adds an entry to it.
8. **R8. The landing-step test expects every step under a memo.**
   - `test_each_landing_step_opens_one_memo_for_its_call` (`tests/test_train.py`) expects a build round's `gate`, called directly, to emit with a memo open, as every other step does (its 326 R3 exception is retired).
   - The test still fails if any step emits with no memo, or if a memo outlives a `factory.main()` call.
9. **R9. The train bounds are lowered to the new figures.**
   - `TRAIN_GIT_BOUND` (`tests/test_train.py`) is lowered to the train-of-two figure measured on this change plus 10%, and stays strictly below 588. Its comment says how it was measured and drops the "not half" wording.
   - `STEP_GIT_BOUND` is lowered the same way if the measured step figure falls, and is never raised.
   - Check: `test_a_driven_train_of_two_starts_few_git_processes` and `test_a_driven_trains_steps_read_git_within_their_bound`, which fail if the steps go above the new bounds.
10. **R10. The figures are recorded in `notes.md`.**
    - `notes.md` has a `## Measurements` section with the train-of-two and driven-step git counts before and after, as R9 measured them.
    - Check: the `checks.md` section `## Measurements recorded`, whose `sh` block greps `notes.md` for the heading and the words `TRAIN_GIT_BOUND` and `STEP_GIT_BOUND`. Only removing the record breaks it.
11. **R11. Nothing a reading or a step prints changes.**
    - `test_the_memo_changes_no_reading` and `test_the_step_memos_change_no_step` still pass. They stand out `factory.git_memo` with `nullcontext`, which (by R1's lookup when the call starts) now also stands out every command's memo.
    - The rest of `./check.sh` passes, and no test is changed to assume the memo is open or shut beyond the tests named here.

## Design

**One decorator, applied where every caller passes.**
- `factory.py` defines a decorator (the plan names it, e.g. `memo_call`). It wraps a function so that each call runs inside `factory`'s `git_memo()`, read from the module's globals when the call starts. It sets a mark on the wrapper (for R1's test) and keeps `functools.wraps`'s `__wrapped__`.
- `factory.py`'s own `cmd_*` functions carry it as a decorator.
- The loaded modules can't name `factory` while they are defined. So once `factory.py` binds each of `landing`, `autopilot`, `holding` and `parking`, it wraps every `cmd_*` in that module with the same decorator, in place, as part of the binding it already does. That keeps one copy of the rule, with no per-module copy for `tests/test_modules.py` to pin.
- A loaded module's own call to its own `cmd_*` by bare name then reaches the wrapped one, and nesting makes that the same memo.
- The existing explicit `with factory.git_memo()` blocks in `cmd_land`, `cmd_land_verdicts`, `cmd_land_close`, `cmd_train`'s reading and `cmd_gate` become redundant. The plan removes them or leaves them (they nest harmlessly), and updates each docstring that says the memo is "for this call alone" so it names the decorator.
- `load_config()` keeps its own memo, since helpers call it outside any command.

**In a real process nothing changes.** `main()` already holds a memo for the whole command, so the decorator's memo nests into it as the same object. The decorator only matters to in-process callers: tests, the train driver's steps, and any host code that calls a command function directly.

**`_base_factory()` keyed on what it reads.**
- A helper (the plan names it, e.g. `_base_tip(root)`) does what `_base()` does now, but returns the branch name together with the commit id that `rev-parse --verify -q` printed. `_base()` returns that helper's name, unchanged for every caller.
- `_base_factory()` takes the commit id and looks up `(common dir, commit id, ".sdlc/factory.toml")` in a module-level dict. The common dir comes from `_slot_dir()`, which is already cached per process.
- On a miss, it runs `git show <commit id>:.sdlc/factory.toml` and stores the text, or `None` if the show failed.
- A failed show on a commit id that was just verified means the path is absent from that commit's tree. That is fixed for the commit id, so caching it is safe.
- With no common dir (outside git) it caches nothing.
- The text is parsed on every call, so the cached value is never a shared dict.
- The read can't go stale: a commit id names fixed content, and any move of the base branch changes the id the next `rev-parse` returns. Within a memo, that `rev-parse` is subject to 385's emptying rules, as today.
- The dict joins `in_process.RESET`.

**The thread rule.**
- `git_memo()` checks `threading.current_thread() is threading.main_thread()`. On any other thread it yields without touching `_GIT_MEMO`.
- `_git_call()` decides whether a read is `keep`-class only on the main thread. Elsewhere it runs git every time, but still empties the memo before a `write`.
- This makes 385 R4's "steps run on threads that would share one dict" hold by construction, for the new per-command memo and for `load_config()`'s existing one alike. Autopilot's workers reach `load_config()` and `_base_factory()` directly.

**Edge cases.**
- A command called inside the loops' `git_memo_off()` opens a memo that ends with its call (R3). In production the loops' steps are subprocesses anyway.
- A test that stands in `factory._git` (`tests/test_prompts.py`) never reaches the `show` cache's real git. The cache is keyed on a common dir under that test's `tmp_path`, so its stand-in answers can't leak into another test.

## Contracts touched

- **Modules loaded by path** (AGENTS.md *Architecture*): shared reads are called as `factory.<name>` through a live binding, so a test's stand-in reaches them. The decorator looks up `git_memo` in `factory`'s globals at each call. The loaded modules' commands are wrapped through the same binding, and `_base()` and `_base_factory()` are still called as `factory._base` and `factory._base_factory`.
- **`factory.py` never imports `sdlc.py`**: untouched. `sdlc.py` is not edited.
- **`[review] sensitive`**: `landing.py` and `autopilot.py` are sensitive, and the binding wraps their commands, so the change gets the deep review. Their source is barely edited: at most the redundant memo blocks and docstrings.
- **385 R1–R4, the memo's emptying rules**: unchanged. Every `_git_forget()` call site stays, and `test_every_child_process_empties_the_memo` and `test_a_lock_or_a_wait_empties_the_memo` still hold them. Wherever the memo now opens, those rules apply because they live in `_git_call()` and the boundaries, not in who opened it. R7 strengthens R4.
- **The scripts run on Windows** (`tests/test_windows.py`): no new subprocess, no platform module, and `threading` is portable. The new tests are marked `portable` except R4's gate half and R9, which use `uv` the way their neighbours do.
- **No policy invariant needs to change.**

## Alternatives rejected

- **Caching `_base()`'s answer on its own, keyed on the config file's content.** The answer also depends on whether the ref exists:
  - `main` is created after a first call (`_base()` returns `None` before it).
  - A test, or a host, renames or deletes the base branch.

  Any key that skips `rev-parse` can be stale, which breaks the intent's first constraint. `_base()`'s count falls through R1's memo instead, wherever a command is on the stack.
- **Opening the memo in pytest (a `conftest.py` fixture around every test).** This would cut the suite's count while doing nothing for a host's in-process caller. Tests would also run under a memo that production code never opens there, which breaks "no test may depend on the memo being open or shut".
- **Opening it in `@command`'s registration.** `@command` wraps the `cli_*` adapters, which only `main()` calls and which already run under its memo. Tests call `cmd_*`, so this would change nothing.
- **A per-module copy of the decorator in each loaded module.** That is four copies to pin in `tests/test_modules.py`. Wrapping at binding keeps one.
- **A `keep-forever` class in `_git_call()` for any `show <commit id>:<path>`.** It is generic, but its key would have to resolve the argument to a full commit id. A test's `subprocess.run` stand-in could also poison a process-wide store that the harness doesn't key per repo. The narrow cache in `_base_factory()` gets the profiled saving with a key that is safe by construction.
- **Taking `sdlc.py` in here.** `sdlc.py` has no git memo at all, only per-process caches (`_TRUNKS`, `_COMMON_DIRS`). Giving it one is a design of its own, with its own boundary rules, not an extension of this one.

## Verification

- `uv run --group dev pytest -q tests/test_git_reads.py -n auto --dist worksteal` passes, R1–R5 and R7's new tests included.
- `uv run --group dev pytest -q tests/test_train.py -k "memo or git" -n auto --dist worksteal` passes, with the lowered `TRAIN_GIT_BOUND` and `STEP_GIT_BOUND`. The train-of-two count it would print on failure is the figure in `notes.md`.
- `uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named` passes with the new cache in `RESET`.
- `uv run --group dev pytest -q -m portable` passes (what CI's Windows job runs).
- `./check.sh` exits 0: ruff, the format check, the full suite and `claude plugin validate --strict`.
- The `checks.md` section `## Measurements recorded` exits 0.
- **The person's:** the suite-wide re-profile, counted the way the 2026-12-15 profile counted (10 cores, `-n auto`, `--dist load`), compared with 231,968 total git processes, 14,498 `rev-parse --verify` for `_base()` and 8,898 `show …:.sdlc/factory.toml` for `_base_factory()`. Healthy:
  - The total is markedly lower.
  - The `show` count is a small fraction of 8,898 (about one per test repo's base tip).
  - The `rev-parse --verify` count is well under half of 14,498. If it isn't, the remainder comes from helpers that tests call outside any command, which no stale-free design here reaches. The person decides whether that meets the outcome.

  The figures go into `notes.md`'s `## Measurements`. No committed tool takes this profile, so no requirement can name it as its check.

