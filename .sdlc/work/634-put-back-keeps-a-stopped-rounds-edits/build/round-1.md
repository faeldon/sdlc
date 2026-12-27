The put-back now keeps a stopped or running round's edits, and every requirement R1–R10 has a test or check that passes. Nothing is committed: the change is in the worktree for the landing.

## What changed

**`landing.py`**
- `_amend_record()` takes a new `leave=` list of paths (R9). A dirty path in that list is neither refused nor committed, and on its own it never causes an amend.
- If a `leave` path is already staged when an amend happens, it is unstaged first. Otherwise the amend would commit it, which R4 forbids. This is my default, raised below.
- The rule for which dirty paths count moved into a small shared helper, `_counted_dirty()`, so the put-back counts exactly as the amend does.

**`train.py`**
- `_put_back()` now returns `(undo, why, edits)`.
- It reads the edits left uncommitted outside the change's folder and records them as a tree. Before anything moves, it checks that they apply three-way to the pre-train commit, after any done rounds' diffs. If they don't, nothing moves and the refusal names each path and the way on (R6).
- It writes `put_back_from` into the train state before the branch moves (R7), then amends the records and reads any refusal (R1).
- It sets the left paths back to the stacked commit's content, runs `reset --keep`, carries the done rounds, and then puts the left edits back unstaged (R2, R3, R5).
- If git refuses a step after the paths were cleared, the edits and the index at those paths are written back as they were. The message names the tree and the paths (R7).
- `--eject` and `--stop` now report their own amend refusals as `problems` (R1), and both outputs include `edits` (R8).

**Two departures from the spec's wording:**
- Step 8 unstages with `git reset -q -- <paths>`, not `restore --staged`. This git's `restore` has no `--ignore-unmatch`, and the path form of `reset` only touches the index at those paths.
- `_stray_paths()` lives in `train.py`, because `test_modules` requires a function only `train.py` calls to live there. To keep the git-process count down, the callers pass the paths the put-back carried rather than reading `git status` again.

**Docs:** the factory README's put-back sentence, the land skill's `resume.md` eject step, the docstrings in `train.py` and `patch_round.py`, and the 614 R11 test's docstring (R10). `checks.md` holds the R10 check.

**Git-process bound:** `TRAIN_GIT_BOUND` goes from 546 to 547. The extra process is the put-back's one `git status` for the left paths, and the comment above the constant says so.

## Tests added
- R2, R4, R8: the 581 running-round case in `test_a_put_back_keeps_the_train_s_patches`, extended. It fails on the old code because the records were left dirty.
- R1: `test_a_put_back_reads_the_record_s_refusal`
- R3, R4, R8: `test_an_eject_carries_a_stopped_round_s_edits`. Here the round stopped on its third red gate, one of the intent's own examples.
- R5, R4: `test_a_put_back_carries_done_and_left_rounds_together` (round 1 done and amended in, round 2 running)
- R6: `test_left_edits_that_cannot_apply_refuse_naming_them`
- R7: `test_a_refused_reset_gives_the_edits_back`, with a modified file and a new untracked one
- R9: `test_amend_record_leaves_what_it_is_told_to`

## Breaking the code to show each test can fail
Each break was made with Edit, its test went red on an assertion, and the code was put back with Edit and the test run green again.
- **R1:** I made the put-back ignore its amend's refusal, and the eject exited 0 instead of 1. I also dropped `_amend_left()`'s result, and no refusal showed up in `problems`.
- **R2:** I skipped re-applying the left edits. The test's "kept" assertion failed: `bb.txt` was back to `'bb\n'`.
- **R3:** I removed the eject's own amend, and the status check showed the ejection records left uncommitted.
- **R4:** I staged the `leave` paths into the amend. `HEAD:bb.txt` then held the round's edit (`'bb\nmid-round'`).
- **R5:** I skipped clearing the paths. The stop reported "couldn't put 002-bb back: git reset --keep … refused".
- **R6:** I skipped the check before moving. The refusal lacked the path and the way on, and the branch moved.
- **R7:** I never saved the undo, and `put_back_from` was `None` when the reset ran. Separately, I stopped writing the edits back, and the byte-for-byte assertion failed with `new.txt` missing. I first had to fix the test, which had failed on a `FileNotFoundError` rather than its assertion.
- **R8:** I emptied the reported paths, and the test's `[] == ['bb.txt']` assertion failed.
- **R9:** I ignored `leave`, and the amend refused `lone.txt`.
- **R10:** proved by the `checks.md` check "A put-back's account names a stopped round's edits", which `sdlc.py accept 634` passes.

## Runs
- The put-back tests plus `test_the_step_memos_change_no_step` and the four 614 R11 cases: 15 passed.
- `tests/test_land.py`, `tests/test_modules.py` and `tests/test_skills.py` together: 1266 passed, 1 failed (the module-boundary rule, since fixed). `tests/test_modules.py` then passed on its own: 210.
- The full `factory.py check 634`: the first run was red only on the git-process bound (548). After the fix above, the last run ended with "✔ Validation passed", and nothing was edited after it.
- The remote gate mirror warns that its Actions budget runs out today, before the month resets.
- `plan.md` is the unfilled scaffold `new` left; I didn't use a plan.

`notes.md` holds two items:
- R6's refusal says "run `train --eject <NNN>` again", and `--stop` repeats those words as the spec asks, but a stopped train has nothing left to eject. The existing 581 "won't apply" refusal has the same gap.
- If a left path has staged content that differs from its worktree content, the carry keeps the worktree version. The staged version survives only as an unreferenced blob.

- DECISION: [default: spec] Should `_amend_record(leave=…)` unstage a `leave` path that is already staged before it amends? Going ahead with unstaging unless told otherwise.
  - OPTION: unstage it first: no edit left outside the folder is ever committed (R4) and its content stays in the worktree; any staging done by hand is lost
  - OPTION: leave the index alone: the amend would commit a staged left edit, against R4
  - OPTION: refuse when a `leave` path is staged: nothing changes, but the put-back gets stuck halfway again in that case
  - WHY: R9 says a `leave` path is "neither refused nor staged", and R4 forbids committing a left edit. Unstaging is the only option that holds both.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_train.py -k "step_memos_change_no_step or put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry or pair_ends_on_every_way_out"
$ uv run --quiet --script scripts/sdlc.py accept 634
$ git grep -n -e "put_back_from" -e "came back uncommitted" -e "come back uncommitted" -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/scripts/train.py
$ ! git grep -n "a change whose round left edits is never put back" -- tests docs plugins README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 634
```
