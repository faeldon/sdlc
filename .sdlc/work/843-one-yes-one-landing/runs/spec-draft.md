---
id: 843
slug: one-yes-one-landing
kind: spec
created: 2027-01-02
updated: 2027-01-02
---

# 843 — A landing yes starts one landing, autopilot's summary lists the approver's notes, and a refused file keeps its fix · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

**One yes, one landing (2027-01-02-4)**

1. R1. A `train --begin --by person` whose train begins marks the landing question's record (`LAND_SHOWN`) used. The mark is a field `train_began` holding the train's `began`. A later `train --begin --by person` then refuses any change that record's batch names: the change that landed, the one put back, and one the first begin left out. The refusal says the answer was already used, names the train that used it and `/sdlc-factory:land`, pulls nothing and writes no train state. Test: `test_a_persons_answer_begins_one_train` in `tests/test_train.py`, one case for each of the three changes. It fails if the second begin goes ahead or writes state.
2. R2. `train --begin --by person --way direct` on a used record refuses in the same words, before the base is pulled. Test: `test_way_direct_refuses_an_answer_already_used` in `tests/test_land_direct_train.py`.
3. R3. A used record covers no change. When a used record is read, the refusal names every change given, in the used words, never in 835's "didn't ask about" words. Test: `test_a_used_record_covers_no_change` in `tests/test_train.py`. It names one covered change and one uncovered change, and asserts one refusal in the used words naming both.
4. R4. A begin refused before its train starts leaves the record unmarked, and a second begin on it then begins. This holds for each refusal that comes before the mark: a train already under way, not ready, a bad `--impact`, pr-check's refusal, `--way direct` no longer offered. It also holds for a begin whose every change is left out: cases unseen, checks unshown, or a bring-up refused. Test: `test_a_begin_refused_before_its_train_leaves_the_answer` in `tests/test_train.py`, with one case for each kind of refusal. It fails if `train_began` is there after any of them.
5. R5. The mark is written after every refusal and before the train's state is first written. If the mark can't be written, the begin refuses, writes no train state and moves no branch. It can't be written when the write raises, when the record has gone, or when its `asked` is no longer the one the begin read (a newer question was recorded meanwhile). Test: `test_a_begin_that_cant_mark_its_answer_refuses` in `tests/test_train.py`, with three cases: a failing `_write_atomic`, a removed record, and a record rewritten between the read and the mark. It asserts no state file and the record unchanged.
6. R6. If undoing the mark fails, after a begin left every change out, the refusal says that the answer now reads as used and that the person must ask again. Test: a case of `test_a_begin_refused_before_its_train_leaves_the_answer`.
7. R7. Some things go on as today with a used record: a train under way, its resume (`train`, `train --run`), a change the marshal adds, and `--by auto` and `--by autopilot` begins. Neither `--by auto` nor `--by autopilot` writes the mark. Test: `test_a_used_answer_holds_no_train_up` in `tests/test_train.py`. It fails if any of these refuses or writes `train_began`.
8. R8. A record with no `train_began` reads as unused. A record with `train_began` of any other value than absent or `null` (a string, `true`, a number, a list) reads as used. A marked record still reads through `read_shown()`, so `land-check` still leads its next question with what changed since, and the landing's later reads (`cases_unseen()`, `checks_unshown()`, `begin_signals()`) read it as before. `land-check --asking` writes a new record without the mark. Tests in `tests/test_land_question.py`: `test_a_marked_record_still_says_what_changed` and `test_asking_again_writes_an_unused_record`. In `tests/test_train.py`: `test_any_mark_reads_as_used`, parametrized over the values.
9. R9. The docs say an answer starts one landing: the factory README's *Short questions* paragraph, `docs/REFERENCE.md`'s sentence after 835's, the land skill's Step 3 sentence after `--by person refuses`, and `LAND_SHOWN`'s comment naming `train --begin` as its second writer. Check: the `checks.md` section `## The docs say an answer starts one landing`.

**Autopilot's summary lists the approver's notes (2027-01-02-5)**

10. R10. `summary.md`'s `## Landed` section lists, under each landed change's line, the approver's notes its landing commit carries. The commit is the one `factory.closes()` names, and the notes are read with `train.commit_notes()`. Unchecked notes go first, under `landing.UNCHECKED_HEAD`, then the plain notes under `landing.SHOWN_HEAD`, each note a sub-item in the commit's order. The test places three changes `landed`: one through `train_ran()`'s reading, one through `train_wait()`'s, and one through `landed_meanwhile()`. Each has a `Close` on the base whose parent carries notes. Test: `test_the_summary_lists_each_landed_change_s_notes` in `tests/test_autopilot.py`. It fails if any of the three lacks its notes, or if the plain notes come before the unchecked ones.
11. R11. A landed change whose commit carries no notes gets no notes lines. A landed change that `closes()` finds no `Close` for says its notes are unread, never that it has none. Test: `test_the_summary_says_when_a_change_s_notes_are_unread` in `tests/test_autopilot.py`.
12. R12. A note that names the main checkout's absolute path reaches `summary.md` defused, as the rest of the summary is: it names no machine and no host. Test: a case of `test_the_summary_lists_each_landed_change_s_notes`. It asserts the path is absent and its placeholder is present.
13. R13. The factory README's autopilot summary paragraph and the autopilot skill's account of `summary.md` say that what landed comes with each change's approver's notes. Check: the `checks.md` section `## The summary's docs name the notes`.

**A refused file keeps its fix (2027-01-02-3)**

14. R14. This applies at a first landing: `stage: test`, and the rerun after a failed commit. There, `_ship_args()` refuses an untracked stray named in `owners["before"]` in new words. The refusal names the round with `BEFORE_SAID` and the path. It then gives a new way out, `FIRST_BEFORE_WAY`: stage each with `git add` to land it with the round's edit, or move it out of the worktree to leave it out. It ends with `, then rerun the landing`. It never says `remove`. This holds whether or not build round N has a snapshot. The plain line for the board gives the same way out and never says `remove`. The landing still refuses, stages nothing and leaves `stage: test`. Checks:
   - `test_a_file_there_before_a_round_opened_is_none_of_its` in `tests/test_land_base.py`. Its first-landing case where the round changed the file now expects these words. It is the one existing test whose expected words change, and its put-back case keeps 828's.
   - `test_a_first_landing_names_a_file_a_patch_round_changed` in `tests/test_land.py`, for the plain line and the no-snapshot why. It asserts `remove` is absent from both.
15. R15. Following either way out works. Staged with `git add`, the next `land --by person` commits the file as the round left it. The landing's signal names it (`changed since its last review: scratch.txt`), and the commit's `Sdlc-Landed` line carries `unreviewed=1`, so it never lands uncredited. Moved out of the worktree, the next `land` commits the change without it, and the moved copy still holds the round's edit. Test: `test_following_the_first_landing_s_words_keeps_the_round_s_edit` in `tests/test_land_base.py`, parametrized `stage` and `move`.
16. R16. If a stray in `owners["before"]` sits beside an ordinary stray, one refusal names each in its own words. The ordinary stray keeps today's words, and the round's file gets R14's. The plain line gives R14's way out for the round's file and `remove each, or stage it with git add` only for the others. Test: `test_a_first_landing_words_a_round_s_file_and_a_stray_apart` in `tests/test_land.py`.
17. R17. Some cases keep today's exact words and today's `UNSNAPPED` line: a stray the round didn't change, a stray with no patch round, and a stray with no snapshot and no round's path. A put-back keeps 828's words (`BEFORE_SAID`, `BEFORE_WAY`) for a file a round changed, since its amend refuses a staged edit no round made. Check: these existing tests pass unedited:
   - `test_a_stray_there_as_a_patch_round_opened_is_refused` and `test_a_file_added_after_a_round_ended_unfinished_is_refused` in `tests/test_land.py`
   - `test_land_commits_the_builds_new_file_and_refuses_a_stray`, `test_land_without_a_snapshot_refuses_an_untracked_path` and `test_following_the_words_for_a_file_there_before_a_round_lands_it` in `tests/test_land_base.py`
   - the case of `test_a_file_there_before_a_round_opened_is_none_of_its` where the round didn't change the file, and its put-back case
18. R18. The factory README's sentence that a first landing refuses such a file "as it is with no patch round" says two things. A file the round changed is named apart there, to be staged with `git add` to land it, named changed since its last review, or moved out of the worktree to leave it out. The put-back's sentence keeps 828's way. Check: the `checks.md` section `## The first landing's words are documented`.

## Design

**The mark (R1–R8).** The record keeps its one owner, `landing.py`. Two small functions go beside `read_shown()` and `write_shown()`:

- `shown_used(record)` says whether `record` is used: `train_began` present and not `null`. Any malformed value reads as used, so a damaged mark fails closed.
- `mark_shown(root, asked, began)` re-reads `LAND_SHOWN`. It refuses, with why, if the record is gone, won't read, or has an `asked` other than `asked`. Otherwise it writes the same record with `train_began: began`, or without the field when `began` is None, through `factory._write_atomic()`. It returns None or why.

`read_shown()`'s shape check is unchanged: it already ignores keys it doesn't know. So an older copy of the plugin reads a marked record, and a record from before this change reads as unused. `write_shown()` already builds a new dict, so a new question never carries the mark; R8's test pins that. `LAND_SHOWN`'s comment keeps the words `a write with no WAIT, state like the main lock` and names `train --begin`'s mark as its second write. It is still state in the git common dir that dirties no checkout.

**The refusals (R1–R3).** `asked_refusal()` reads `shown_used()` first. On a used record it returns `USED_SAID`, naming every change given and `train_began` when that is text. `way_refusal()` does the same after its `by` and `through_pr()` checks and before its `direct` check. Both return one refusal in the same words, so a used record never reads as "didn't ask about". `uncovered()` is unchanged.

**When the answer is used (R4–R6).** `_train_begin()` keeps its order.

1. Every refusal comes first: `by`, under way, `--signals`, `way_refusal()`, `asked_refusal()`, the pull, pr-check, the offer, the base, ready, the impacts.
2. Then the readings of unseen cases and unshown checks.
3. Then, only for `by == "person"` and with at least one change `moving`, `mark_shown(main, shown["asked"], state["began"])` runs right before `_bring_up_behind()`. Nothing that can refuse runs between it and the state's first write: `_bring_up_behind()` writes the state before any branch moves when a change is far behind, else the final `write_train()` does. Only git reads and dict work come between.
4. If the mark can't be written, the begin refuses with its why and its `pull` lines, as pr-check's refusal does, and writes nothing. The answer stays usable, so a rerun may begin.
5. If the bring-up then leaves every change out, the branch that unlinks the state (`len(left) == len(picked)`) also calls `mark_shown(..., None)`. If that fails, its why joins the refusals (R6).

A begin killed between the mark and the state's first write leaves a used answer with no train. That errs toward one more question and never lands anything unasked; see the questions. A begin killed during the bring-up leaves a train state and a used answer together, which `--stop` cleans up as today.

**One answer, the whole batch.** A change the person left out of the begin (`leave one out` by hand) is in the used record's batch, so it is refused too. The land skill's `leave one out` already asks again from Step 0, which writes a new record.

**What doesn't read the mark (R7).** `train`, `train --run`, the marshal's join, `--by auto` and `--by autopilot` never call `asked_refusal()` and never mark. `cases_unseen()` in `_land_readiness()`, `checks_unshown()` and `begin_signals()` read `changes`, which the mark leaves as it is.

**Test driver.** `tests/train_driver.py`'s `asked_about()` leaves a record as it is when its batch covers the names. It must now also write a fresh record when `shown_used()` is true. Otherwise a test that begins `--by person` twice fails on the new refusal, not on what it tests.

**The summary's notes (R10–R12).** In `write_summary()`'s `## Landed` loop, the `rec` it already looks up gives the commit. When `rec` is found, `factory.train.commit_notes(main, rec["commit"])` is read. Its `unchecked` items go under `  - ` + `UNCHECKED_HEAD`, then its `shown` items under `  - ` + `SHOWN_HEAD`, each as a `    - ` line, and a part with no items is left out. When `rec` is None, the line already says `its commit unknown` and gains `; its approver's notes unread`. This reads every landed change the same way, whichever route placed it `landed`, with no new state. So `train_ran()`, `train_wait()` and `landed_meanwhile()` are unchanged, and the notes `train --run` prints stay the land skill's. The whole text already goes through `factory._placeholders()`, which defuses the notes with the rest. The lookup of the base moves out of the loop, as it reads the same for every change.

**The first landing's words (R14–R18).** In `_ship_args()`, both whys (no snapshot and no round's path; strays) split the paths they would name.

- `before` is those in `(owners or {}).get("before", {})`. `round_owners()` already fills it before the landing commit (its docstring: "before the landing commit, the build's snapshot doesn't name it").
- `rest` is the others.

`rest` keeps today's why, byte for byte. `before` gets one line for each round: `f"{BEFORE_SAID.format(k=k)}: {paths}: {FIRST_BEFORE_WAY}, then rerun the landing"`. `FIRST_BEFORE_WAY` is a new constant beside `BEFORE_WAY`: "stage each with git add to land it with the round's edit, or move it out of the worktree to leave it out". The parts are joined with `; `, `rest` first.

The plain line is `UNSNAPPED` when `before` is empty. Otherwise it is a new `FIRST_BEFORE_PLAIN`: "untracked files a patch round changed, there before it opened: " + `FIRST_BEFORE_WAY` + ", then rerun the landing". With `rest` too, it is followed by the others' way, worded so `remove each` applies only to them (`OTHERS_UNSNAPPED`).

`unmade_said()`, the put-back's wording, is unchanged, and so are `BEFORE_WAY` and its comment. The comment gains a line saying the first landing has its own way, since a staged file there is taken in and named. `_ship_args()`'s docstring says the same.

Why staging is safe at a first landing (R15): the file is then no longer untracked, so `_ship_args()` doesn't see it, and the landing commit takes what is staged. `land_unreviewed()` counts it against the last review's snapshot, so `land_signals()` names it in the `unreviewed` signal (`changed since its last review: …`). That signal keeps a batch from passing itself, and `land_message()` writes `unreviewed=<n>` on its `Sdlc-Landed` line. In a train the refusal ejects the change (`_land_refused()` → `_train_fail()`), so the person lands it again through `/sdlc-factory:land`. That asks a new question naming it; with part 1, the old answer can't be reused. A put-back differs: its amend commits whatever is staged, and `unmade_edits()` refuses a staged edit no round made. So it keeps 828's copy-and-re-add way.

Whether the landing refuses is unchanged: every path that refused before still refuses.

**Boundaries.**

- Always: refuse before any write, and word a patch round's file so its edit can be kept.
- Ask first: nothing new. The land skill's question is the one that grants a new answer, and it names a staged file before its yes.
- Never: tell the person to remove a file a patch round changed, add a time limit, change what lands or which changes need a question, delete the record, read the train log for correctness, or touch `train_ran()`'s output.

**Functions reused, not re-derived:** `read_shown()`, `factory._write_atomic()`, `uncovered()`, `factory.closes()`, `train.commit_notes()`, `landing.NOTES_HEADS`' two heads, `BEFORE_SAID`, `round_owners()`'s `before`, `land_unreviewed()` and the `unreviewed` signal.

## Contracts touched

- **Writes with no WAIT.** `LAND_SHOWN` is already on `tests/test_modules.py`'s list of such writes. The mark is a second write of the same file, state in the git common dir like the main lock. The constant's comment keeps the words and names both writers, so the both-ways comparison still holds with no new list entry.
- **What a WAIT's yes covers.** This tightens it: a yes given to one landing question now begins at most one train. Nothing a yes covered before is refused, except a second begin. A file staged at a first landing after a refusal lands only on a new question that names it changed since its last review.
- **The landing's refusals come before its first write.** Each new refusal comes before any state is written. The mark is the begin's first write after the pull, and the one refusal after it (every change left out) undoes it. R14's words change no refusal's place; the landing still stages nothing.
- **Modules loaded by path.** `shown_used()` and `mark_shown()` live in `landing.py` and are reached from `train.py` as `factory.landing.<name>`. If `tests/test_modules.py`'s list of where functions live covers `landing.py`'s names, they are added there.
- **Autopilot names no machine and no host.** The notes pass through the same `_placeholders()` as the rest of the summary (R12). Autopilot's own behaviour is unchanged: its begins never read the mark, and it still never lands a change directly.
- **`[review] sensitive`.** `landing.py`, `train.py` and `autopilot.py` are all listed, so the change gets the deep review. The review doc's *A new rule blind to a kind already there* is met by R4's and R7's cases, which cover every begin kind and every refusal before the mark, and by R17's. *A state an off-path end leaves that no step clears* is met by the undo in the every-change-left-out branch (R6). *A doc's claim the change made false* is met by R9, R13 and R18.
- **Windows.** No new subprocess. The mark goes through `_write_atomic()`, which already writes with `newline="\n"`.
- No invariant in `AGENTS.md` needs to change.

## Alternatives rejected

- **Delete the record when a train begins.** This needs no field. But `land-check` reads the record to lead the next question with what changed, and the landing reads it during the train: `cases_unseen()` in `_land_readiness()`, and `checks_unshown()` and `begin_signals()` inside the begin. Deleting it would break all four.
- **Compare the record's `asked` with the last train's `began`.** The train state is removed when a train ends, so only the train log would say a train began. Its docstring says it only measures and may lose a row, so a lost row would let an answer be used twice.
- **Read the mark against the train state and log, so a mark with no train reads as unused (strictly "neither" on a kill).** It closes the one window R5 leaves open, between the mark and the state's first write. But it makes the refusal depend on the log, which may lose a row, and the failure it buys back is one extra question. The chosen order errs toward asking.
- **A time limit on an unused answer.** The intent asks for one only if the spec finds a reason. One-use closes the failure the seed names, and an answer nobody used covers only the changes it asked about, so no limit is added.
- **Mark the answer at the first `land` of the train, not at the begin.** A begin that moved branches, or a train stopped before its first commit, would leave the answer usable for a second train, which is the failure this change fixes.
- **Carry `train --run`'s `notes` into `train_ran()`'s result (the seed's own fix).** It misses a change `landed_meanwhile()` places, which reads no train output. It also needs new state carried across `train_wait()`. The commit already holds the notes, as `commit_notes()` reads them.
- **Reuse 828's words at a first landing too.** This was the first draft's choice. Those words have the person copy the file out, remove it and have another patch round add it back. At a first landing, staging it keeps the round's edit where it is, and it never lands uncredited: the `unreviewed` signal names it, and the commit records `unreviewed=1`. The longer way also tells the person to remove the file, which the Outcome rules out. The person chose staging on 2027-01-02, after seeing it run in a scratch repo.
- **Let a put-back take a staged file too, so both landings share one way.** A put-back's amend commits whatever is staged, and 780 refuses a staged edit no round made, for that reason. Loosening that is a wider change than this one.
- **State in the README that the first landing's gap is deliberate.** This was the seed's other fix. It leaves a refusal whose usual cure, deleting the file, throws the round's reviewed edit away, against O2.

## Verification

- `./check.sh`. Healthy output: ruff and the format check clean, `pytest --static` and the full pytest run with no failures and none collected as zero, and `claude plugin validate --strict` passing for both plugins.
- The new tests alone: `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_land.py tests/test_land_base.py tests/test_land_question.py tests/test_land_direct_train.py tests/test_autopilot.py tests/test_modules.py`. All pass. Of the existing tests, only `test_a_file_there_before_a_round_opened_is_none_of_its` has its expected words changed in the diff, and only for its first-landing case where the round changed the file.
- The acceptance checks: `sdlc.py accept NNN` runs the three `checks.md` sections, each exiting 0.
- The person's, not a requirement's: the land skill's text changes, so if its skills' cases are in scope, `sdlc.py run-cases` is a paid run for the person to start. Optionally, a real `/sdlc-factory:land` on a scratch batch, followed by `factory.py train --begin <NNN> --by person` typed by hand, should show the used-answer refusal. A first landing of a change with a file that was untracked before a patch round, which the round then edited, should show R14's words on the board.

