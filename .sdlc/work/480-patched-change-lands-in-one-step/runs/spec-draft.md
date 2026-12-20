---
id: 480
slug: patched-change-lands-in-one-step
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 480 — A change with a done patch round lands in one commit step · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. When a change at `stage: test` has a done patch round `k` with no vouched `build/patch-<k>.amended` record, one `factory.landing.cmd_land(tree, NNN, "person")` call does three things. It exits 0 with `state: committed`. It makes exactly one new commit (`HEAD~1` is the head from before the call). It leaves the worktree clean (`git status --porcelain` is empty). That commit holds:
   - the round's edit;
   - `build/patch-<k>.amended`, vouched, naming the round's paths outside the change folders one per line, or `none`;
   - a message with exactly one `Patched (patch-<k>): …` paragraph, the paragraph just before the trailer paragraph, worded by `_patched_line()`.

   The check is a new test in `tests/test_land.py`, `test_a_patch_round_done_before_the_first_landing_goes_into_its_commit`. It fails on today's code because no `.amended` record and no paragraph are written.
2. R2. Run `land` a second time on that change with nothing changed. HEAD, the message (still one `Patched (patch-<k>)` paragraph) and the records ledger's lines for the change all stay as they were. The check is in the same test as R1, after its first call.
3. R3. After that landing, the train's next reading doesn't name `commit` for the change. It sets the change's `pre` to the landing commit, and names `stack` for it when the base has moved under it. `train --run` over the change ends `done` with the change landed and the round's edit on the base branch. No reading gives the reason `train named commit for … twice in a row with nothing changed`. The check is a new test in `tests/test_train.py`, `test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping`, and it fails on today's code.
4. R4. Take a landing of such a change whose commit git refuses once (a hook saying no, as `_hook()` sets up in `test_a_landing_whose_commit_failed_commits_on_rerun`). It refuses, and HEAD stays where it was. On the rerun with the refusal gone, it makes one commit. That commit's message has the `Patched (patch-<k>):` paragraph exactly once, and the `.amended` record has the same text and its one ledger line from the first run. The check is a new test in `tests/test_land.py`, `test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun`.
5. R5. A change a train put back keeps today's 456 R18 behaviour. A round built after its landing commit is amended into that commit once, at the train's next `commit`. The check is the existing `test_a_put_back_change_takes_its_patch_into_its_landing_commit` (`tests/test_train.py`), passing with no edit to its assertions.
6. R6. `plugins/factory/README.md` says that a patch round done before a change's first landing goes into that landing's own commit, with its `Patched (patch-<k>): …` paragraph. The check is the `checks.md` section *Factory README names the first-commit patch*: `grep -n "before its first landing" plugins/factory/README.md` prints one line that names `Patched (patch-<k>)`.

## Design

**What's taken as given, checked in the code.**
- `patch_unamended()` (`landing.py:2746`) lists `done_patches()` rounds with no vouched `.amended` record. It applies at any stage, not only after a put-back, whatever its docstring says.
- The train's step-1 reading (`landing.py:3727`) names `commit` while `pre is None and patch_unamended()`.
- `_land_step()`'s `stage: test` branch never looks at patch rounds. It commits through `_land_commit()` → `land_message()`, which has no `Patched` paragraph.
- `_amend_patch()` (`landing.py:2767`) is the only code that writes the record and the paragraph today, and it only amends a commit that already exists.
- A patch round can end `done` at `stage: test`: `patch_offer()` offers one there for a READY decision, and for an ESCALATE with answers the build doesn't follow.

**The one change: the first landing commit carries the record and the paragraph.** The 476 bug was a mismatch between two paths. The first commit took in the round's paths (ship stages the worktree) but not the round's record. So the fix writes the record before the commit is made, and has the message read the record.

1. **Split `_amend_patch()` into a reading half and a writing half.** A new helper, called something like `_patch_plan(root, folder)`, does the reading. For each round in `patch_unamended()` it gives the round's ask (`patch_asks()`), its paths (`factory._patch_diff()` against the ask's `BASE-TREE`, filtered to tracked or existing paths as now), its `_patched_line()` and the record's text (`"".join(f"{p}\n" for p in paths) or "none\n"`), or a reason it can't. `_amend_patch()` keeps its own steps and calls the helper for this part, so both paths take a round's paths and line from one place:
   - the check for untracked files that were already there before the round;
   - the check that HEAD is the landing commit;
   - inserting the paragraph into HEAD's message, vouching then writing the record, staging with `_stage()` and amending.
2. **`_land_step()`'s `stage: test` branch.**
   - Right after `_ship_args()`, and before `_set_impact()`, which is the branch's first write, it calls the helper. A round the helper can't read refuses there, so nothing has been written yet. That covers an ask record that won't read and a diff or status git can't give, each with the words `_amend_patch()` uses today.
   - After `_dispose()` and before `factory._record_land(root, folder, "ship")`, it writes each planned record in round order. Each record is vouched first (`factory._vouch()`), then written (`write_text(..., encoding="utf-8", newline="\n")`). Ship then stages the change's folder with the record in it. If the plan finds ship doesn't stage the folder whole, the record is staged with `_stage()` the way `entries.md` is.
   - The untracked check `_amend_patch()` runs is not run here. Before the first commit, `_ship_args()` already decides on untracked paths: it merges in the newest done patch round's snapshot through `patch_snapshot()`, and refuses a stray before ship. A path the build round wrote before the patch round opened is legitimate here, not a stray.
3. **`land_message()`.** It gets one paragraph per done patch round whose `.amended` record is vouched (`done_patches()` ∩ `vouched(patch_path(k, "amended"))`), oldest first. Each paragraph is `_patched_line(folder, k, asks[k])`, placed after `Changed since its last review:` / `No snapshot of its last review.` and before the trailer paragraph. That's where `_amend_patch()` inserts it (`parts.insert(len(parts) - 1, line)`), so the two paths produce the same message shape. The text comes from records alone, so a rerun after a refused commit (the `_commit_failed()` branch) writes the same message, as `land_message()`'s docstring already promises for its other paragraphs. R4 depends on this.
4. **The train.** No change to the reading. After the single `land`, the record is vouched, so `patch_unamended()` is empty. `_landing_commit()` gives the head, `pre` is set, and step 2 stacks the change.
5. **Docstrings.** `patch_unamended()`'s "of a change a train put back" becomes true of any change. `land_message()` names the `Patched` paragraph. `_amend_patch()` says it is the put-back's path and that the first commit takes the same records itself.

**Edge cases.**
- **Several done rounds before the first landing:** each gets its own record and paragraph, oldest first, in the one commit.
- **A round that ended `stop`, or one still `running`:** not in `done_patches()`, so no record and no paragraph. `unbuilt_signals()` (`landing.py:1317`) already puts a stopped round in front of the person as an `unbuilt` signal. It never makes the reading name `commit` twice, because `patch_unamended()` only counts done rounds.
- **A rerun after ship refused:** the records are already vouched, so `patch_unamended()` is empty, nothing is written again, and the message reads the records.
- **A put-back change whose round went into its first commit:** its record is vouched, so a later put-back finds nothing to amend, and its message keeps the paragraph.
- **`--by auto` and `--by autopilot`:** they take the same branch. Autopilot never opens a patch round (`NO_PATCH_AUTOPILOT`), but it may land a change that already has a done round. The record and paragraph don't depend on who approved.

**Boundaries.**
- *Always:* write records only in the change's folder, vouched before they're written; stage with literal pathspecs; make every refusal before the first write at `stage: test`.
- *Ask first:* any change to the train's reading or to `_run_loop()`'s repeated-step stop.
- *Never:* edit code at landing; amend a round twice; add a trailer, a command, a skill step or a config key.

## Contracts touched

- **The landing never edits code** (factory README; intent's Constraints). Only a record in the change's folder and the commit message change. The round's code paths are already in the worktree, and ship stages them today.
- **Records are vouched before they are written** (`vouched()`, `RECORDS_LEDGER`, AGENTS.md *The factory*). The `.amended` record is vouched by `factory._vouch()` before `write_text`, as `_amend_patch()` does. Because it's in the folder before the commit, `forged_records()` and `vouched()` read it the same way at either stage.
- **`factory.py` never imports `sdlc.py`; core reads factory records through `factory_records.py` copies, pinned** (`tests/test_modules.py`). `PATCH_RECORDS` and the `.amended` name don't change, so no copy moves. Nothing in `scripts/` parses the `Patched` paragraph (a grep finds it only in `landing.py`, the factory README and tests).
- **Every path the landing stages is a literal pathspec** (`_stage()`, 456). Any staging this adds goes through `_stage()`, and R1's test may reuse the spy from the 456 R18 test.
- **A commit that stages what the change didn't write** (`.sdlc/REVIEW.md`). Nothing new is staged outside the change's folder. Untracked paths are still `_ship_args()`'s decision, unchanged.
- **Git state read after the step that changed it** (`.sdlc/REVIEW.md`). The plan is read before ship stages anything. The round's paths come from the worktree's tree (`worktree_tree()`, which ignores the index), so ship's staging can't change them, and nothing reads them after the commit.
- **The landing commit's message shape.** The paragraph already exists (456 R18), and `Sdlc-Landed:` stays on the last line. The existing tests that assert `message.splitlines()[-1] == "Sdlc-Landed: by=person"` still hold.
- **The scripts run on Windows.** `write_text` passes `newline="\n"`, and paths in the record are git's POSIX output.
- **`[review] sensitive`.** `plugins/factory/scripts/landing.py` is on the list, so this change gets the deep review. No invariant has to change.

## Alternatives rejected

- **`patch_unamended()` skips rounds that the landing commit already holds** (the intent's second option). The commit would then never carry the `Patched (patch-<k>):` paragraph, which is the only place history says what a round patched. Deciding "already holds" would also take a tree comparison per round in the train's reading, which runs on every step.
- **Removing the `pre is None and patch_unamended()` check from the train's reading** (the subtraction). It's what amends a put-back change's later round into its kept commit. Without it, 456 R18 breaks: a second put-back would drop the round's paths.
- **Committing first, then calling `_amend_patch()` in the same `land` call.** One call would still finish the step. But it makes two git writes where one is enough. And `_amend_patch()`'s check for untracked files from before the round would then run after the commit exists. A file the build round wrote, which `_ship_args()` correctly staged, could then refuse *after* the commit. That leaves a committed change with no record, which is the same loop as the bug.
- **Letting `_run_loop()` allow one repeated `commit`.** That only hides the mismatch, and it weakens the stop that catches a step that really didn't take.
- **Writing the record after ship and staging it alone.** That also works, but writing it before `_record_land("ship")` follows the same pattern as the `ship` step record, and lets ship's staging carry it. If ship turns out not to stage the folder whole, staging it alone is the fallback named in Design.

## Verification

Run unattended (the factory's gate):

- `uv run --group dev pytest tests/test_land.py -k "patch" -q`: R1, R2 and R4's tests pass, with no failures.
- `uv run --group dev pytest tests/test_train.py -k "patch or put_back" -q`: R3's new test and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` (R5) pass. On today's code, R3's test fails with the reason `train named commit for 002-bb twice in a row with nothing changed` or a second `commit` reading.
- `grep -n "before its first landing" plugins/factory/README.md`: prints one line (R6, the `checks.md` section).
- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all pass.

The person's, after it lands:

- The next real train that holds a change whose patch round ended `done` at `stage: test` reaches `stack` for it in one `land` call, without the "twice in a row" stop. Its landed commit has the `Patched (patch-<k>):` paragraph and `build/patch-<k>.amended`.

