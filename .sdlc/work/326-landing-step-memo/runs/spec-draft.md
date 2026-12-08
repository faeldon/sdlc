---
id: 326
slug: landing-step-memo
kind: spec
created: 2026-12-08
updated: 2026-12-08
---

# 326 — Each landing step asks git each fact once · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-08-23

1. R1. Every git command `landing.py` starts goes through one runner, `_git_run()`, in `landing.py`. It empties an open memo (`factory._git_forget()`) before any command that `factory._git_class()` classes as `write`. That covers the landing's own writes: `_land_commit()`'s `commit -q -F -`, `cmd_land_close()`'s and `_rebase_settling()`'s `rebase -q --onto`, `_rebase_settling()`'s and `resolve --continue`'s `rebase --continue`, and the eject's `reset -q --keep` (nit 2026-12-08-23). Test: `test_the_landings_git_writes_empty_the_memo` in `tests/test_train.py`, marked `portable`. For each of the four kinds of write it opens `factory.git_memo()` in a scratch repo, reads the ref the write moves through `factory._git()`, runs the write through `landing._git_run()`, and fails unless the next `factory._git()` read returns git's new value.
2. R2. No call in `landing.py` starts git except through `_git_run()`. Test: `test_landing_starts_git_only_through_its_runner`. It parses `landing.py` with `ast` and fails on any `subprocess.run` or `subprocess.Popen` call whose argv is a list starting with `"git"` outside `_git_run()`'s own body. A direct write added later fails the gate instead of reading stale.
3. R3. `land` (`cmd_land()`), `gate --land` (`cmd_gate()` with `land`, `--build` included), `land-verdicts` (`cmd_land_verdicts()`) and `land --close` (`cmd_land_close()`) each open one `factory.git_memo()` for their own call. Nothing of it is left once they return, a refusal's early return included. Test: `test_each_landing_step_opens_one_memo_for_its_call`. It wraps `factory.emit` to record whether `factory._GIT_MEMO` is open when the step emits. It fails unless every one of the four steps emits with a memo open and `factory._GIT_MEMO is None` after it returns. It also fails if a build round's `gate` (no `--land`) emits with one open: that gate is left as it is.
4. R4. A host command never runs while the step's memo still holds answers. `_run_check()` empties an open memo before it starts `[commands] check` or `build`. `cmd_gate()` empties it once its gate slot is taken, so no answer kept before a slot wait (up to `SLOT_WAIT`) is read after it. Tests:
   - `test_a_hosts_check_empties_the_memo`: under an open memo, a ref is read, then moved with the test's own git. After `_run_check(root, "true", True, 1)`, the read must return the new value.
   - `test_a_landing_gate_keeps_nothing_across_its_slot_wait`: a stand-in `_run_check` fails if `factory._GIT_MEMO` holds any key asked before `gate_slot()` was entered.
5. R5. The step memos change no step's output. Test: `test_the_step_memos_change_no_step`, marked `needs_uv`. It drives the same train of three (`_three(tmp_path, check="test ! -f bb.txt")`, which stacks, gates, bisects and ejects) to `done` twice, in two scratch repos. The first run has `factory.git_memo` stood in by `contextlib.nullcontext`, the second runs as shipped. The test fails unless both give the same sequence of readings (`next`, `change`), and each step the driver runs gives the same `state`, `verdict` and `refusals`.
6. R6. The git processes started in this process by the steps a driven train takes (`land`, `gate --land`, `land --close`) stay within `STEP_GIT_BOUND`, a constant in `tests/test_train.py`. Test: `test_a_driven_trains_steps_read_git_within_their_bound`, marked `needs_uv`. It counts the git calls (`git_calls()`) inside each wrapped step over `_three(tmp_path, check="true")` driven `strict` to `done`, the way `_counted_readings()` counts 310's readings, and fails above the bound. The bound is the count measured after the change plus a small headroom, and below the count measured with the memo stood out. The constant's comment states both counts.

## Design

**The runner (R1, R2).** `landing._git_run(root, args, *, input=None, env=None, binary=False)` returns the `subprocess.CompletedProcess` of `["git", "-C", str(root), *args]`:

- It always uses `capture_output=True`, and `encoding="utf-8"` unless `binary`.
- It never sets `check` or `shell`.
- First, `if factory._git_class(args) == "write": factory._git_forget()`. This uses the same classifier `_git_call()` uses, so a command counts as a write by one rule everywhere.
- Reads are run as they are and never kept. These are the binary `show <pre>:<path>` at landing.py:3682 and `cat-file blob` at :3702; they need bytes, which the memo's text answers don't hold.

The callers change only in how they start git:

- `_land_commit()` checks `returncode` instead of catching `CalledProcessError`. It gives the same tail of stderr, else stdout, as its words, and keeps `except OSError` for an absent git.
- The two `rebase --onto` calls and both `rebase --continue` calls pass their `env` through.
- `reset --keep` passes nothing extra.

Today none of these runs inside an open memo (eject and `resolve` are not memo'd steps), so routing them changes nothing they do. After this change, a step that is memo'd stays correct around them.

It lives in `landing.py`, not `factory.py`: only `landing.py` calls it, which is `tests/test_modules.py`'s rule for what lives there. `factory.py`'s own direct git calls are left as they are:

- `_conflicted()`'s `diff --diff-filter=U`
- `ls-files --stage`
- `_hand_digests()`'s `hash-object --stdin-paths`

None of them moves a ref, and none is in the nit.

**The steps (R3).** Each step's body moves into `with factory.git_memo():`, as `cmd_train()` wraps `_train_command()`:

- `cmd_land()` and `cmd_land_close()` are wrapped whole.
- `cmd_land_verdicts()` is wrapped whole. Its `load_config()` already opens a memo, which is reentrant (`git_memo()` yields the open one), so it becomes part of the step's memo.
- `cmd_gate()` opens one only when `land` is set (`git_memo() if land else nullcontext()`). A build round's gate is outside the intent.

Each step ends in `emit` inside the `with`, so the memo is emptied on every return path, an exception included (`git_memo()`'s `finally`).

What each step already writes, and so already empties:

- `cmd_land`: `sdlc.py ship` and `next-entry` through `_sdlc()`, which forgets (310). `git add` through `factory._git()`, a `write`. The commit, now through `_git_run()`. After the commit, the step reads `rev-parse --short HEAD`, which comes after the forget, so it is git's new answer.
- `cmd_land_close`:
  - `_amend_record()`'s `add` and `commit --amend` go through `factory._git()`, both writes.
  - The train's `rebase --onto` now goes through `_git_run()`. `rebase --abort` goes through `factory._git()`.
  - `sdlc.py close` runs through `_sdlc()`, which forgets before it runs. Nothing is kept while it runs, so the reads of `refs/heads/<base>` and `log -1` in `main` afterwards are git's own.
- `gate --land` writes no git state. Its record is vouched by an append to the ledger file, not by git.
- `land-verdicts` only reads git, and writes `runs/land-step.md` with `--record`.

**Host commands and waits (R4).** `_run_check()` calls `_git_forget()` before `subprocess.run`. A host's check, build or git hook may commit or check out. Emptying before is enough: the process is single-threaded, so nothing is kept while the command runs, and every read after it asks git again. `cmd_gate()` calls `_git_forget()` as the first line inside `with gate_slot(...)`. Another worktree's close can move the base branch while this gate waits for a slot, so no answer kept before the wait is read after it.

**The train loop.** The loop is unchanged. `train --run` (`_run_loop()`) runs each step as a subprocess (`_run_one()`, `_run_group()`), so each step's memo is its own process's. The loop holds none: `_train_command()` is memo'd only for a plain reading. A plain reading calls `land_verdict()`, not `cmd_land_verdicts()`, so no step opens a memo inside a reading. A driver that calls steps in the same process (the tests' `drive_train()`) calls them after each reading returns, never inside one.

**Docstrings.** Three docstrings and one comment are updated:

- `git_memo()`'s docstring names its openers: a plain train reading, `load_config()`, and the four steps.
- The `_GIT_MEMO` comment says "one question's span" instead of "one train reading".
- `_git_forget()`'s docstring names its callers: `_git_call()`'s writes, `_sdlc()`, `_run_check()`, `cmd_gate()`'s slot, and `landing._git_run()`.
- Each of the four steps' docstrings gets a closing clause: "git's answers are kept for this call alone (`factory.git_memo()`)".

`AGENTS.md`, `docs/REFERENCE.md` and the factory README don't mention the memo (checked by grep), so none of them changes.

**The notes.** `notes.md` records the in-process git counts of the steps a driven train of three takes, before and after: the figure R6's constant comment states.

## Contracts touched

- **310's memo: it never keeps a working-tree or index read, and never outlives the call that opened it.** `_git_class()` and `_GIT_PASSED` are unchanged. R3's test asserts `_GIT_MEMO is None` after each step returns, and `git_memo()`'s `finally` empties it on an exception. The design stays inside the contract.
- **"Landing, in `scripts/landing.py`, is the one place it commits."** The commit stays in `landing.py`, now through `landing._git_run()`, so it doesn't move. No commit is added anywhere.
- **The records ledger.** A record's `vouched()` and `vouched_text()` read `RECORDS_LEDGER` from disk on every call. The memo holds only git's answers, never a file's text, so a vouch written in a step is always read back fresh. The one ledger-related git answer kept is `_slot_dir()`'s `rev-parse --git-common-dir`, which can't change within a call. Stays inside.
- **Git state read after the step that changed it** (`.sdlc/REVIEW.md`). This is the failure the change risks, and R1, R2 and R4 are each aimed at it: every write the landing starts, every host command, and every slot wait empties the memo first.
- **Modules loaded by path / `tests/test_modules.py`.** `_git_run()` is called only from `landing.py`, so it lives there. It reaches the memo as `factory._git_forget()` and `factory._git_class()` through its binding, never through an import.
- **The scripts run on Windows** (`tests/test_windows.py`):
  - `_git_run()` names `encoding="utf-8"` on its text-mode call and uses no `shell`.
  - Its binary path passes no `encoding`, as the two reads it replaces do today.
  - Every caller passes literal keywords, so the AST checks still see every call.
- **Never name `main` in a git call** (`test_no_git_call_names_main_itself`). The runner takes the args it's given and names no branch.
- **`[review] sensitive`.** `landing.py` is a sensitive path, so ship's fresh review runs. No contract needs to change.

## Alternatives rejected

- **Route the writes through `_git_call()`** (the intent's first open question, second option). `_git_call()` returns `(code, stdout)` and keys answers by `(root, kind, args)`. The landing's writes need `input=` (the commit), `env=` (the rebases), stderr (each failure's words), and bytes (the two reads). Widening `_git_call()` for those would mix the memo's read path with writes it must never keep, and would change a function every reader in `factory.py` relies on.
- **A bare `factory._git_forget()` beside each direct call** (the nit's first option). It fixes today's six calls, but the next direct write someone adds reads stale with nothing to catch it. One runner plus R2's AST test makes it a rule the gate holds.
- **One memo across the train loop** (`train --run`). Its steps are subprocesses, and a memo can't cross processes. A loop-wide memo in the parent would also outlive steps that move refs.
- **A cache on disk shared between processes.** It would outlive the call, which is the contract 310 set, and goes stale as other worktrees land.
- **Opening the memo in the `cli_*` wrappers.** `drive_train()`, the autopilot tests and `_run_loop()`'s children reach the `cmd_*` functions, and the call that should own the memo is the `cmd_*` function.
- **A memo for a build round's gate, `resolve --onto` and `accept` too.** The intent names four steps. Each of these is a harmless addition that a later change can weigh with its own count.
- **Routing `factory.py`'s and `autopilot.py`'s direct git reads through a runner.** They are reads, they never move a ref, and the nit names `landing.py` alone.

## Verification

- `uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"` runs R1–R6's tests and 310's memo tests, all passing.
- `uv run --group dev pytest -q -m portable tests/test_train.py` includes R1's test, passing. That is CI's Windows job's share.
- `./check.sh` is green: ruff, format, the full suite, `claude plugin validate --strict`. Every existing test in `tests/test_train.py`, `tests/test_factory*.py` and `tests/test_autopilot.py` passes as it stood before the change. The diff edits none of them, only adds; ship's review reads that from the diff.
- Healthy output for R6: the test passes with its count well under the count with the memo stood out. `notes.md` and the `STEP_GIT_BOUND` comment give both counts. No check here only a person runs: the change touches no skill and runs no cases.

