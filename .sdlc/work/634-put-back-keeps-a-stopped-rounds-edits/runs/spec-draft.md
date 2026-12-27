---
id: 634
slug: put-back-keeps-a-stopped-rounds-edits
kind: spec
created: 2026-12-27
updated: 2026-12-27
---

# 634 — A train puts a change back even when its round left code edits · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

Terms used below. The **left edits** are the paths a put-back finds uncommitted outside the change's
folder, counted by the rule `_amend_record()` already uses to refuse them: tracked changes and
untracked paths, except an untracked path the base branch ignores. These are the edits of a train
round that is running or stopped, or anyone else's. The **stacked commit** is the change's HEAD as
the put-back begins. The **pre-train commit** is `_back_to(mine)`.

1. R1. A put-back reads every refusal `landing._amend_record()` gives. A refusal before the branch
   moves becomes the put-back's `why`, and nothing is reset. A refusal from the eject's or stop's
   own amend after the move (`_train_eject()`, `_train_stop()`) goes into that command's
   `problems`, never dropped. Test: `test_a_put_back_reads_the_record_s_refusal`, with
   `_amend_record` stubbed to refuse. `train --eject` exits 1 with that refusal's words and HEAD
   unchanged, and `train --stop` lists it as a problem. The test fails if either refusal is
   dropped.
2. R2. `train --stop` on a change whose train round is running, and whose builder edited the
   change's own file outside its folder, puts the change back. It exits 0 with no problem for
   that change. HEAD's parent is the pre-train commit's parent, and HEAD's copy of the file is the
   pre-train one. The worktree still holds the round's edit, uncommitted: it is the only path
   `git status --porcelain` lists. The round is recorded `stopped` with `PUT_BACK_WHY`. Test:
   581's running-round case in `test_a_put_back_keeps_the_train_s_patches`, extended to assert all
   of this. It fails on today's code, which reports "couldn't put … back".
3. R3. `train --eject` of a change whose train round stopped (or was running) with edits outside its
   folder puts the change back the same way and exits 0 with `state: ejected`. Its ejection
   records (`runs/ejections.jsonl`, the landing step, `runs/land-train.md`) are amended into HEAD,
   so the only dirty paths left are the carried ones and nothing inside the change's folder. Test:
   `test_an_eject_carries_a_stopped_round_s_edits`, which fails if a record is left uncommitted or
   the eject refuses.
4. R4. A left edit never goes into a commit. After R2's or R3's put-back, HEAD's tree at each
   carried path matches the pre-train commit (with any done rounds' carried code, R5), and HEAD's
   message has no `Patched (patch-<k>):` paragraph for the round that was running or stopped.
   Asserted in R2's, R3's and R5's tests.
5. R5. A change that has a train round done and amended in, plus a later round left running or
   stopped with edits to the same file, is put back like this: the done round's diff is carried and
   amended into the pre-train commit with its `Patched (patch-<k>):` paragraph, as today, and the
   later round's edits sit uncommitted on top of it. Test:
   `test_a_put_back_carries_done_and_left_rounds_together`, which fails if the left edits block
   the done round's `git apply --index`, or if either set of edits is lost or committed in the
   wrong place.
6. R6. When the left edits won't apply three-way to the pre-train commit (after any done rounds'
   diffs), nothing moves: no amend, no path restored, no reset. `train --eject` exits 1 with a
   refusal that names each left path and the way on: discard or change them in the named worktree,
   then run `train --eject <NNN>` again. `train --stop` reports the same as a problem for that
   change and goes on with the rest. Test: `test_left_edits_that_cannot_apply_refuse_naming_them`,
   using a round's uncommitted edit to `README.md` that clashes with the change below, as
   `_clashing` does. It asserts HEAD unchanged, the file's worktree content unchanged, and the path
   named in the refusal.
7. R7. Before any left path or the branch moves, the train state records the change's undo:
   `put_back_from`, holding the stacked commit, the tree `factory.worktree_tree()` wrote of the
   whole worktree, and the left paths. It is written through `write_train()`. If git refuses a
   step after the left paths were cleared (the reset, or applying the edits again), the put-back
   writes the left paths back from that tree, restores the index for those paths to what it was,
   and returns a `why` naming the tree and paths. Test: `test_a_refused_reset_gives_the_edits_back`,
   with the `reset --keep` stubbed to refuse. It asserts the state file held `put_back_from`
   before the stub ran, and that the worktree's left paths end byte-for-byte as they began.
8. R8. `train --eject`'s output, and each `put_back` entry of `train --stop`'s, says what happened to
   the left edits: `edits: {"tree": <tree>, "paths": [...]}` when they were carried, or `null` when
   there were none. Asserted in R2's and R3's tests.
9. R9. `landing._amend_record()` takes `leave`, a list of paths. A dirty path named there is neither
   refused nor staged, and alone it never makes an amend. Every other path outside the folder is
   refused as it is today. Test: `test_amend_record_leaves_what_it_is_told_to`, a unit test on a
   scratch landing commit. It fails if a `leave` path is committed, or an unnamed one stops being
   refused.
10. R10. The factory README's train paragraph (the put-back sentence under *The train patches in
    place*) says that a running or stopped round's edits come back uncommitted on the pre-train
    commit, or that the put-back refuses naming them. The 614 R11 test's docstring no longer says "a
    change whose round left edits is never put back". Check: the `checks.md` section *A put-back's
    account names a stopped round's edits*. It greps the README for that sentence and
    `tests/test_train.py` for the old phrase being gone, and fails if either is reverted.

## Design

**Where it lives.** It all happens in `train._put_back()`, the one put-back that `--eject` and
`--stop` call, and through them the marshal's `PUT BACK`, autopilot's ejections and every train.
Nothing reads `by`, so every train gets the same behaviour. The intent's constraint for autopilot
holds by construction. The new order of steps:

1. As today, it aborts any rebase, calls `stop_train_round()` (its refusal is still read), returns
   early when the branch never moved (`head == back`), reads `_round_diffs()` and refuses a done
   round that hasn't been amended in.
2. **Left edits.** It reads the left paths with the counting `_amend_record()` uses, moved out of
   that function into a helper of its own in `landing.py` (for example `_stray_paths(root, folder,
   also)`). It reads them from `_status_entries()` and `_base_ignored()`, so both readers count
   the same way. With none, the steps from 4 on run as today.
3. **Check before moving.** When there are left paths, `edits = factory.worktree_tree(tree)` (an
   unreferenced tree; it dirties nothing). The left diff is `git diff --binary <head> <edits> --
   <left paths>`, using literal pathspecs and written beside the round diffs in the same temporary
   directory. `_round_diffs()` gets the left diff as one more patch to check in its scratch index,
   after the done rounds' patches (`apply --cached --3way`). If it won't apply, the put-back
   returns R6's refusal, and nothing has been written but the stop record, as today. This answers
   the intent's second question in the code instead of assuming it: the diff's preimage is the
   stacked commit, which has the stack's rebase in it, and git's three-way apply decides whether it
   lands on the pre-train commit.
4. **Undo first.** It sets `mine["put_back_from"] = {"commit": head, "tree": edits, "paths": left}`
   and the caller's `save()` writes the train state (R7). `_put_back()` gains that callable. The
   callers pass `lambda: write_train(main, state)`.
5. **Records.** It calls `_amend_record(tree, folder, leave=left)` and reads the result. A refusal
   is returned with nothing moved (R1). `kept` is the HEAD that results.
6. **Clear.** Each left path goes back to `kept`'s content (`git checkout -q kept -- <paths>` for the
   ones `kept` has), and a path `kept` lacks is removed. With the left paths cleared, `reset --keep`
   finds no local change on a path that differs, and the done rounds' `apply --index` finds index
   and worktree in agreement.
7. **Move.** It runs `git reset -q --keep back`, the folder checkout from `kept`, and the
   `land-resolved` marker step, all as today. It runs `_carry_rounds()` for the done rounds, as
   today.
8. **Give the edits back.** `git apply --3way <left diff>`, then `git restore --staged -- <left
   paths>`, so the edits stay in the worktree only. A new file goes back to being untracked, and
   nothing the left edits touched stays staged. That matters because the caller's next
   `_amend_record()` commits whatever is staged.
9. **On a refusal after step 6,** the left paths are written back from `edits` (`git checkout -q
   <edits> -- <paths present there>`, then `restore --staged`). The put-back returns a `why` that
   names the tree and the paths, with the undo shaped as today.

`_put_back()` returns `(undo, why, edits)`, where `edits` is R8's dict or None. `_train_eject()` and
`_train_stop()` pass `leave=` the left paths to their own `_amend_record()`. They read its result
into `problems` (R1) and put `edits` in their output (R8).

**Edge cases.** A left edit that isn't a train round's (a person's edit made in the worktree
mid-train) is carried the same way: no edit is lost, and none is committed. With an untracked path
the base branch ignores, the put-back leaves it alone, as `_amend_record()` does. With `--stop` over
several changes, each change succeeds or fails on its own. A change refused under R6 stays on its
stacked commit with its edits, and the others still go back. A rerun after the person discards the
edits finds the round already stopped (`stop_train_round()` returns None) and puts the change back
as today.

**After a carry.** The change is at `stage: shipped` with a stopped round, which `start --for build`
already offers a next patch round on ("the round after one that stopped may find some already
built"). A later landing still refuses any left path that no done round or commit has taken in.
That is today's guard, and this change doesn't loosen it.

**Boundaries.** The change always reads the refusal, checks before it moves, and records the undo
first. It never stashes, runs `reset --hard`, merges, or commits a left edit. It never amends a
running or stopped round's edits as though they were a done round's. It adds no command, step or
question, and it makes no decision of the person's: where git can't keep the edits, the person
decides what happens to them.

## Contracts touched

- **Nothing a train does loses a change's work (O2).** Before anything moves, the left edits are
  written into a tree object, and the state names that tree (R7). Every failure after the clear
  restores them (R7), and the refusal path in R6 changes nothing. One limit: the tree is
  unreferenced, so `git gc` can prune it after its expiry (two weeks by default). It is needed only
  if a put-back dies between its clear and its re-apply, which the person sees at once.
- **A commit carries only what was approved** (AGENTS.md *Ship*, REVIEW.md *A commit that stages
  what the change didn't write*). Left edits are never staged by `_amend_record()` (R9) and are
  unstaged after their apply (step 8), so neither the put-back's amend nor the caller's takes them
  in (R4).
- **The undo is in the train state before a branch moves (422).** `put_back_from` is written before
  step 5. A `--stop` removes the state as it ends, as it does today, and its output carries each
  change's `undo` and `edits`.
- **Never a stash, a merge, or a forced reset** (AGENTS.md *Writes before a WAIT*, *Closing*).
  Clearing uses `checkout <commit> -- <paths>` and removing paths. The move is `reset --keep`, which
  git refuses when something would be lost. Unstaging is `restore --staged`, which touches only the
  index for the named paths.
- **No agent commits; `landing.py` is the one place the factory commits.** The commits are still
  `_amend_record()`'s and `_amend_message()`'s, both in `landing.py`.
- **Windows** (AGENTS.md, *The scripts run on Windows*). Paths are read from git's `-z` status and
  compared as git wrote them. The diff is written as bytes. Every git call goes through
  `_git_run()` or `_git()`, which set `encoding="utf-8"`.
- **Factory modules loaded by path.** `train.py` reaches `landing.py` through `factory.landing`, as
  it does today. No new import.

None of these needs to change.

## Alternatives rejected

- **Always refuse, naming the paths.** This is the intent's other option. It is simpler, and it
  leaves every half-made edit to the person. But it stops the train on every left edit, including
  the common case of a round's edit to the change's own file, which git applies cleanly. The person
  would then have to discard work or carry it by hand, which is exactly what the put-back already
  does for done rounds. The hybrid asks the person only when git can't keep the work, which is
  where the notes lean. The person makes the final call (see the questions).
- **Amend the left edits into the pre-train commit, as a done round's are.** The intent's
  constraints refuse this. A stopped round's edits were never gated or reviewed, and committing
  them would land them under a landing approval that never saw them.
- **`git stash` around the reset.** The stash stack is shared across worktrees (AGENTS.md), so one
  change's stash can be popped into another's.
- **Rely on `reset --keep` keeping the left edits.** It keeps only paths that are the same in both
  commits. A round's edit to a file a done round or the stack also changed makes it refuse, and
  `apply --index` then refuses on the dirty path.
- **Remove the ignored `_amend_record()` call** (the subtraction). The records would stay dirty and
  `reset --keep` would refuse for a different reason (intent, *Adds or removes*). The call is
  needed. Its refusal is what was wrong.
- **Restore left paths by checking out the `edits` tree onto the pre-train commit.** That brings in
  the stacked version of whole files, including other changes' lines from the stack. A three-way
  apply of the diff carries only the round's own lines.
- **A durable copy of the left diff in the change's folder.** It would be committed by the next
  records amend, as a record nobody reads. The tree object and the state entry cover the one
  window where it would matter.

## Verification

```bash
uv run --group dev pytest tests/test_train.py -q -k "put_back or left_edits or amend_record_leaves or refused_reset or pair_ends_on_every_way_out"
uv run --group dev pytest tests/test_land.py -q
./check.sh
```

Healthy: every selected test passes, including the extended 581 running-round case and all four
cases of `test_a_pair_ends_on_every_way_out`. `./check.sh` ends green, and its `checks.md` section
*A put-back's account names a stopped round's edits* exits 0 under `factory.py accept`.

For the person, optionally and not a requirement's check: in a scratch host with the factory, land
a train of two where the upper change's round stops on a red gate after editing its own file, run
`train --eject`, and confirm that `git status` in its worktree shows only that file and that `git log
-1` has no `Patched` paragraph for the round.

