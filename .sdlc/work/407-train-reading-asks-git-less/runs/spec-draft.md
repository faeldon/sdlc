---
id: 407
slug: train-reading-asks-git-less
kind: spec
created: 2026-12-16
updated: 2026-12-16
---

# 407 — The train's plain reading asks git less · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-16-15

R1. The change's `notes.md` holds a `## Reading profile (before)` section, taken on the base
branch's code before any cut. Its subject is the green train of three that
`test_a_driven_train_reads_git_within_its_bound` drives (`_three(tmp_path, check="true")`,
`drive_train(..., strict=True)`). For each plain reading it gives the step the reading named
(`next`, `change`), the git processes the reading started, the memo hits it had, and those
processes broken down by calling function. The calling function is the nearest frame in
`landing.py` or `factory.py` under `_git_call()`, with each call's `_git_class()` (`keep`, `pass`,
`write`). It also gives a total that matches the 352 measured in 310's notes, or says why it
differs. The check is `checks.md`'s section **Reading profile**: it greps `notes.md` for the
heading and finds one table row per reading.

R2. `notes.md` has a `## Cuts` section. Each cut made names the rows of the before profile it
answers and the git processes it saves on that train. A `## Reading profile (after)` section, in
the same shape, is taken on the finished code. The check is `checks.md`'s section **Cuts named**:
it greps for both headings and for at least one `Rows:` line under `## Cuts`.

R3. The plain readings of that train of three start fewer git processes: the after count is at
most 316, 10% below the 352. `READING_GIT_BOUND` in `tests/test_train.py` is set to that count
plus 5% (its margin now, 370 over 352), rounded up, and its comment gives the new figure.
`test_a_driven_train_reads_git_within_its_bound` fails when a later change gives the readings back
what this change cut.

R4. `TRAIN_GIT_BOUND` is set to the new count of
`test_a_driven_train_of_two_starts_few_git_processes` plus 10%, rounded up, and comes out lower
than 559 (that count includes the train's readings). `STEP_GIT_BOUND` is set to the new count of
`test_a_driven_trains_steps_read_git_within_their_bound` plus 10%, rounded up, when that count
fell. When it didn't fall, the bound stays at 156 and `notes.md` gives the figure. Neither bound is
ever raised. Each comment gives its new figure and names this change's notes. The two tests are
the check.

R5. For the same repo and state, each reading prints the same JSON and writes the same state file
and `runs/land-step.md` records as before. Two checks cover this. First,
`test_the_memo_changes_no_reading` and every other test in `tests/test_train.py`,
`tests/test_git_reads.py` and `tests/test_autopilot.py` pass, with their assertions unchanged.
Second, `checks.md`'s section **Train tests unchanged** diffs `tests/test_train.py` against the
merge base. Among the removed lines (`-`), the only ones allowed are the three bound constants and
the comments just above them.

R6. No answer outlives a write, and nothing is kept between processes. The diff adds no
module-level cache and no attribute that holds a git answer. It adds no key to the train's state,
the state file or any other file. Every git read still goes through `factory._git_call()` (`_git`,
`_git_z`, `_git_run`), so 385 R1–R4 hold as they stand. There are two checks.
`tests/test_git_reads.py` passes unchanged, which covers a write, a child process, a lock and a
wait emptying the memo, and every command function opening the memo. `checks.md`'s section
**Nothing kept** greps the diff of `plugins/factory/scripts/` for an added top-level assignment
(`^\+[A-Za-z_][A-Za-z0-9_]* *(: [^=]+)?= `) and for an added `state[...]`, `mine[...]` or
`mine.update(` key that isn't already in the base file. Both greps must come back empty.

R7. `notes.md` has a `## Test durations` section. It gives the summed durations of
`tests/test_train.py` from `uv run --group dev pytest tests/test_train.py -q -n 0 --durations=0`,
taken on the base branch before the cut and on the finished change, on the same machine, and says
which machine. The check is `checks.md`'s section **Test durations**: it greps for the heading and
for two `s` totals.

R8 (nit 2026-12-16-15). A carried fix that the builder reports `FIX: ALREADY MADE` is finished
with: after `land-fix --commit`, `runs/land-fix-carried` is gone from the change's folder, and it
isn't in the tree of the change's landed commit. The check is a new test in
`tests/test_train.py`, `test_a_carried_fix_already_made_is_done_with`. It begins a person's train
over a change that carries a fix (`_carries()`), has the builder reply `ALREADY_MADE_REPLY`,
drives the train to `done`, and asserts the file is absent from the worktree and from
`ls-tree -r` of the change's `Close` commit's tree. It fails if the already-made branch of
`cmd_land_fix()` stops removing the file (line 2647).

R9. `./check.sh` passes.

## Design

### Assumptions, checked in the code

- `cmd_train()` with no flags goes into `_train_command()`, then `_train_reading()` (landing.py,
  lines 3110–3428). It is wrapped by `memo_call`, so each reading has one memo of git's answers
  (`factory._GIT_MEMO`). `train --run` runs each reading as a process of its own, under
  `git_memo_off()` in the loop. The tests' `drive_train` calls it in-process, one memo per call.
- The memo keeps `keep`-class reads (`rev-parse`, `show`, `log`, `merge-base`, `rev-list`,
  `cat-file`, `diff` naming two revisions, `branch --show-current`, `worktree list --porcelain`).
  It always runs `pass`-class reads and empties itself before a `write`, a child process, a lock
  and a sleep (`_git_forget()`, factory.py lines 545–689). Whatever the profile shows, this change
  leaves those rules as they are.
- `_slot_dir()`'s `_COMMON_DIRS` is the one kept value that outlives a memo. It is a checkout's
  constant, pinned by `test_the_factory_keeps_a_checkouts_constants`. This change adds nothing
  like it (R6).

### Where a reading's git calls come from (candidates from the code, not findings)

Reading the code shows these sources. The profile (R1) decides which of them matter:

- **Fixed cost per reading.** `factory.worktrees()` and `_change_checkouts()` (one
  `worktree list`, memoised, then one `branch --show-current` per checkout in the repo, the train's
  or not), plus `current_branch()`'s `--git-path` fallback for a detached checkout. `_ungated()` and
  `_train_gate()` read the base's `[commands] check` (`_base_check()`, a `show`), and
  `load_config()` reads the base's `factory.toml`.
- **Step 1, every live change.** `_landing_commit()` makes three calls (`rev-parse`, `log -1`,
  `show <sha>:intent.md`), and a change without `pre` also gets a `merge-base`.
- **Step 2, every live change.** `factory._rebasing()` makes two `rev-parse --git-path` calls,
  which the memo keeps but which are asked again after any boundary. There is also a `rev-parse` of
  the branch and a `_tree_changed()` `diff --quiet`.
- **Step 3.** `_train_build()` calls `build_due()` for every live change (`_base_command()`,
  `_changed_paths()`, `_sensitive()`) once the gate is green.
- **Step 4, every live change with a landing round.** `land_verdict()`, then `checks_clearance()`,
  which may start a child process and so empty the memo for every read after it.
- **`done()`.** `_train_waits()` calls `_rebasing()` and `_record_land()` (`load_config()`,
  `read_train()`) for every committed live change after the one named.

### The kinds of cut allowed

Each cut is one of three kinds, and must name its profile rows (R2):

1. **Asked only where it's read.** A question asked of every live change whose answer only the
   change the reading names can use (for example, `build_due()` for changes the build step never
   reaches) is asked lazily. The order in which the reading's decisions are made stays the same, so
   the step it chooses can't change.
2. **Asked before a boundary, not after.** When a boundary in the reading (a child process, a
   lock) empties the memo and a later read repeats one asked before it, the read may move ahead of
   the boundary only when its answer is keyed by a commit id (`log -1 <sha>`, `show <sha>:<path>`,
   `diff <sha> <sha>`, `merge-base <sha> <sha>`), which no write can change. A read of a ref, the
   index, the worktree or a `--git-path` is never moved past a boundary.
3. **One question for several.** Two calls whose answers one git process gives (as 388 R5 did with
   `_base_tip()`'s `rev-parse --verify`) become one, with each answer parsed exactly as before.

When the profile shows that a kind of cut saves nothing, that kind isn't used. The decision rules
in `_train_reading()` (the five numbered steps), `_train_gate()`'s bisection and
`_train_build()`'s ancestry test stay as they are. Only how many times they ask git changes.

### Measuring

The profile comes from a throwaway local harness: `git_calls()` plus a `traceback` walk under
`_git_call()`, run on the driver's train. It isn't committed. `notes.md` records how it was taken,
so the after profile is taken the same way. The before profile is taken on the base branch's code,
in this worktree, before any cut.

### Docs

If a cut changes what `cmd_train()`'s docstring, or that of any function the change edits, says
about the memo or about what a reading asks, the docstring is corrected in the same change. The
same goes for AGENTS.md's train and memo sentences and the factory README. Each name the diff
touches is grepped for in those docs (REVIEW.md, *A doc's claim the change made false*).

### Boundaries

- **Always:** take the profile before cutting; keep every reading's JSON, state file and records
  the same for the same state; keep every read inside the memo's rules; lower the bounds to the
  measured figures with their margins.
- **Ask first:** a cut that would need a new state field, a new on-disk record, or a change to
  `_git_class()` or `_git_forget()`'s call sites; any change to the reading's JSON fields; any
  change to a step's decision rule. Each of these is a decision for the person, not part of this
  change.
- **Never:** keep a git answer between processes; let an answer survive a write, a child process, a
  lock or a wait; weaken or edit an existing train or memo test's assertions; touch the steps'
  (`land`, `gate --land`, `land --close`) own logic to move `STEP_GIT_BOUND`.

## Contracts touched

- **`[review] sensitive` names `landing.py`.** Ship's fresh review runs. The diff stays as small as
  the profile allows. Each cut has its own `## Cuts` entry in `notes.md` naming its profile rows
  and what it saves, so the review can tell the cuts apart in the one commit the factory lands.
- **The git memo (310, 385 R1–R4, 388 R1, R7).** No answer outlives the call that opened the memo,
  and a write, a child process, a lock or a sleep empties it. The design adds no cache and changes
  neither `_git_class()` nor any `_git_forget()` call site. Cut kind 2 moves only reads keyed by a
  commit id, whose answer no write could change. `tests/test_git_reads.py` passes unchanged (R6).
- **The train's state lives in the git common dir, never in a tree.** No state field is added and
  no file is written that isn't written today (R6).
- **The reading's JSON is read by the land skill, `_run_loop()` and the board.** Its fields and
  their meaning are unchanged (R5). The `"changes"` map, `ungated`, `limit` and the rest are built
  as before.
- **Modules loaded by path.** `landing.py` calls what it shares as `factory.<name>`, so a test's
  stand-in (`git_calls()`'s wrapper of `_git_call`) still reaches every call, and the counts stay
  honest.
- **The base branch.** Any new git call takes `base` from the state, never a literal `main`
  (`test_no_git_call_names_main_itself`).
- **The scripts run on Windows.** If a read is merged into another, any new `subprocess` call names
  `encoding="utf-8"`, and paths compared with git's output are `as_posix()`.
- **Two versions of the plugin's code in one run (REVIEW.md).** `train --run` runs each reading as
  a fresh process of the script by path. No reading keeps anything that a landed edit to
  `landing.py` could leave stale.

No invariant needs to change.

## Alternatives rejected

- **Keeping answers between readings in the state file or a side file** (a landed change's commits,
  the batch's order, a stacked commit's `_landing_commit()` verdict). Commit objects can't change,
  but the intent rules out anything kept on disk between processes. A recorded verdict would also
  be a second source of truth beside git, which a forged or stale state could mislead. That would
  be a policy change for the person.
- **A memo that outlives one call, or one kept across a boundary for commit-keyed reads only.** It
  would move 385's rule, the property `test_git_reads.py` holds, and it would make every boundary
  site harder to reason about. Kind 2 gets the same saving inside the reading, with the rule kept.
- **Folding the reading into `train --run`'s loop so the loop keeps one memo.** The loop runs under
  `git_memo_off()` on purpose (385 R4): it lives for minutes beside other processes.
- **Cutting `_train_waits()`'s records.** They are the board's only source for a waiting change's
  `WAITS:`. Dropping or batching them changes what `runs/land-step.md` holds (R5). Asking git less
  for them is allowed; writing them less isn't.
- **Committing the profiling harness to `tests/`.** It's a one-off measurement, and the bounds
  already guard the result. A committed tool would be a feature the intent didn't ask for.
- **Making the train tests faster by narrowing what they drive.** This change makes the code ask
  less. It doesn't make the tests do less, and every assertion stays (R5).

## Verification

- `uv run --group dev pytest tests/test_train.py -q -n auto --dist worksteal -k "git or memo or
  carried_fix_already_made"`: every test passes, and the three bound tests' assertions hold with
  the lowered constants.
- `uv run --group dev pytest tests/test_git_reads.py tests/test_train.py tests/test_autopilot.py
  -q -n auto --dist worksteal`: all pass.
- `uv run --group dev pytest tests/test_train.py -q -n 0 --durations=0`: the summed durations,
  before and after, are copied into `notes.md` (R7). Healthy means after is no greater than before.
- The `checks.md` sections **Reading profile**, **Cuts named**, **Train tests unchanged**,
  **Nothing kept** and **Test durations**, run through `accept`, all exit 0.
- `./check.sh`: ruff, format, the full suite and `claude plugin validate --strict`, all green.
- **The person's:** read `notes.md`'s before and after profiles and its `## Cuts` against the diff.
  When this lands, the next real landing's `train --run` should finish with the same steps in its
  log as before. No paid run is needed.

