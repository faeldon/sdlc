---
id: 789
slug: a-patch-round-owns-only-its-own-edits
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 789 — A patch round owns the edits it made, no more and no fewer · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Terms used below. A round's **opening tree** is its ask record's `BASE-TREE:`. Its **end tree** is the `DONE-TREE:` on its done record, or the `STOP-TREE:` on its stop record. **Now** means `worktree_tree()` of the change's worktree when the landing reads it. A round **changed** a path when `git diff-tree` between its opening tree and its end tree names that path, outside the change folders. A path **changed after** a round when the round's end tree and now differ at it. Each test below is in `tests/test_land_base.py` unless another file is named.

R1. Every done patch round's done record holds `DONE-TREE: <tree>`. Today only a train's rounds do; with this change a person's round does too. If git can't write the tree, `patch-verdicts --record` refuses the `done` and writes nothing, as it does with no base branch. It never writes an unreadable `DONE-TREE:` line. `tests/test_patch_round.py::test_every_done_patch_round_records_its_tree` fails if a person's round lacks the line, or if a failed tree read still records the round done.

R2. A stopped round's stop record holds `STOP-TREE: <tree>` when git can write the worktree's tree. When git can't, the stop is still recorded, without the line. Both records are vouched before they are written, as now. `tests/test_patch_round.py::test_a_stopped_round_records_its_tree_when_git_can_write_it` fails if either case writes otherwise.

R3. Fixes 2026-12-31-49. On a change a train put back, a done round with an end tree owns only paths it changed and that haven't changed after it (see R6 for paths it takes in). The readers are `_patch_item()`, so the amend and `.amended` too, and also `patch_unreviewed()` and `unmade_edits()`. A path that differs between the opening tree and now only because it was edited after the round ended is not the round's. That covers a tracked edit (staged or not), a new untracked file, and a move's new path. Such a path is named by `land-check` and its question as `uncommitted outside its folder, made by none of its patch rounds`. `land`, the train's first step for the change and `land --patched` all refuse it by name, with HEAD, the index and the worktree left as they were.
`test_an_edit_after_a_round_to_a_file_it_never_changed_is_none_of_its` covers staged, unstaged and untracked edits, and fails if any of them is staged, committed or named as `changed since its last review`. `test_a_deletion_after_a_reviewed_round_is_named_and_refused` changes on purpose: its moved-to path `moved.txt` is now named as made by none of the rounds.

R4. A path a done round changed, and that changed again after the round ended, is named before the yes and refused. This covers a content edit (staged or not), a deletion and a move's old path, and applies only when no later done round owns the path (R5). The landing never advises removing it, which would also throw away the round's own edit. It names the path, the round's number and its end tree, and tells the person to put the path back as that round left it. `land-check`, the opening of a patch round (`patch`'s and `open_train_round()`'s `unmade`) and every refusal in R3 name it. `test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree` covers an edit, a staged edit, a deletion and a move. It fails if the path is staged, committed, named without its round and tree, or told to be removed.

R5. When two done rounds not yet amended in both change a path, the path lands with the later one. It is no after-round edit of the earlier one, and only the later round's `.amended` record names it. `test_a_path_a_later_round_changed_lands_with_that_round` fails if the earlier round's reading refuses or names the path.

R6. Fixes 2026-12-31-48. A stopped round's edit can be taken in by a later done round. The path must be one the stopped round changed (opening tree to `STOP-TREE:`), and the later round must have opened on it unchanged (the stopped round's end tree and the later round's opening tree agree at it). The later round takes the path in whether or not it changed the path itself. The path then lands with that round: tracked edits, deletions and untracked files alike. `_amend_patch()` doesn't refuse an untracked file taken in this way as `there before patch round <k> opened`.
Until a review has read a taken-in path, it is named `changed since its last review`, through `patch_unreviewed()` under 761's rule. Today's patch-round reviews never read it, so a taken-in edit lands only on a yes that names it. `test_a_later_round_takes_in_a_stopped_rounds_edits` covers a tracked edit, a deletion and an untracked file, each with the later round changing the file or not. It fails if any of them is refused, left out of the amend, or not named as unreviewed.

R7. A stopped round's edit is not taken in, and is named and refused as 780 has it, in each of these cases:
- the edit changed between the stop and the later round's opening;
- no later round has ended `done`;
- the stop record has no `STOP-TREE:`.

`test_a_stopped_rounds_edit_not_taken_in_is_refused` covers the three cases. It fails if any of them lands, or if HEAD, the index or the worktree moves.

R8. A done round recorded before this change, with no `DONE-TREE:` line, is read as today: its diff from its opening tree to now, less a later deletion (`_gone_unmade()`). If git can't read a round's opening or end tree (for example, `git gc` pruned it), the reading is unread. `land-check` then names `unread`, `land` refuses, and the batch is never clear. `test_a_round_recorded_before_its_tree_reads_as_before` fails if a tree-less round's after-round edit reads any other way. `test_a_round_tree_git_cant_read_is_never_clean` fails if an unknown tree id lets the batch read clear or `land` take the change.

R9. Every signal R3, R4 and R6 add has the kind `unreviewed`. So `land-check`'s batch is never clear over one, `land … auto` refuses, and autopilot holds. `test_no_batch_clears_itself_over_an_edit_its_rounds_dont_own` runs once for each of the three, and fails if `clear` is true or an `auto` landing commits.

R10. Converting line endings never makes a path read as changed after a round. Both trees are written the same way (`git add -A` into a temporary index), so a file nobody touched reads the same at the round's end and now. `test_a_converted_line_ending_is_no_edit_after_a_round` adds a `.gitattributes` with `eol=crlf`, has a round change another file, and fails if the untouched file is named.

R11. A train round that stopped as its change was put back (634) can have its edits taken in by the person's next round, under R6. The edits carried onto the pre-train commit are taken in where the stack below didn't change the file. Where it did, the edit is refused as today. `tests/test_train_patch.py::test_a_round_after_a_put_back_takes_in_the_stopped_train_rounds_edits` fails on either side.

R12. The factory README says where a round's ownership comes from. Three places change: the patch-round paragraph (round trees, edits after a round, taking in), the `done` and `stop` rows of the patch-steps table (`DONE-TREE:` for every done round, `STOP-TREE:`), and the records list's `build/patch-<k>.done.md` entry. A new `checks.md` section, *A round's ownership in the README*, checks it.

## Design

**One reader of what a round left.** A new function in `landing.py` reads, for one landing, which round owns each path. Its inputs:
- `now`, computed once: `factory.worktree_tree(root)`;
- each done round not yet amended in (`patch_unamended()`), with its ask record (`patch_asks()`) and its end tree (`patch_round.done_record()`, which already parses `DONE-TREE:`);
- each stopped round, with its vouched ask and stop records and a new `STOP-TREE:` line (`PATCH_STOP_TREE_RE`, kept beside `PATCH_DONE_TREE_RE` in `factory.py`).

The diffs use the same calls as `train._round_diffs()` and `_patch_diff()`: `git diff-tree -r --name-only -z --no-renames`, outside `work_rel()`, through `factory._git_z`. For a round `k` with an end tree, it computes:

- `changed_k`: the diff from the opening tree to the end tree;
- `taken_k`: for each stopped round `j < k`, the paths `j` changed, less those the diff from `STOP-TREE_j` to `BASE-TREE_k` names;
- `after_k`: the diff from the end tree to `now`;
- `owned_k = (changed_k ∪ taken_k) − after_k`.

A round with no end tree line keeps today's reading (R8). If any tree won't read, the whole reading is `None`, as `unmade_edits()` already returns `None`.

**Where it is read.**
- `_patch_item()` takes `owned_k` as the round's paths, then applies today's filter (tracked or present, never an untracked file the base ignores). So the amend, the `.amended` text and `patch_unreviewed()` all read the same list. "Its paths are the very list the amend stages" stays true.
- `unmade_edits()` keeps its signature and its callers: `land_signals()`, `unmade_refusal()`, `cmd_patch()`, `open_train_round()`, and the train's `!= []` check. It returns every counted-dirty path (`_counted_dirty()`, olds included) that no round owns.
- `unmade_refusal()` and `land_signals()` split that list in two:
  - paths in some round's `changed ∪ taken` that changed after it, worded with the newest such round and its end tree (R4);
  - the rest, worded as 780 words them (R3, R7).
- `_amend_patch()`'s check for untracked files skips a path the round takes in (R6).
- `_patch_diff()` and the running round's readers (the gate's paths, `patch_build_id()`, the review's diff) are unchanged: while a round runs, the worktree as it stands is its build.

**Writes.** `_record_patch_end()` puts the `DONE-TREE:` line outside the `if out.get("train")` block. On a failed tree it returns why and writes nothing, where today it writes `DONE-TREE: None`. A stop adds `STOP-TREE:` when `worktree_tree()` reads, and is written without it otherwise. These are lines in records the step already writes, vouched in the same `_vouch()` call. No new record file and no new write.

**Every kind of round the reader meets** (REVIEW.md, *A new rule blind to a kind already there*):
- a person's done round and a train's done round: the same rule;
- a done round recorded before this change: today's rule;
- a round at `stage: test`: `_patch_plan()` reads `owned_k` for the `.amended` text, but ship's commit and `land_unreviewed()` are unchanged;
- a stopped person's round, and a stopped train round carried by a put-back: R6 and R11;
- a stopped round with no snapshot or tree: takes nothing in;
- a paired upper round set aside (`ASIDE-TREE:`): neither done nor stopped, so it owns nothing. The train already puts its paths back;
- rounds k1 < k2 both not yet amended in: k2's change shows in k1's `after`, so k2 owns the path (R5).

**Edge cases.**
- An edit made before a round opened, that the round then changed further, stays the round's. Its builder and gate ran on it. It is named unreviewed under 761, as today.
- A host check that rewrites a tracked file after a round, on a put-back change, used to be counted as the round's. It is now refused, which is the edit R3 exists to catch.
- `_amend_patch()` stages one round before it reads the next. The reading compares content through a temporary copy of the index, so staging doesn't move it (REVIEW.md, *Git state read after the step that changed it*).
- A tree pruned by `git gc` makes the reading unread (R8), the same risk `BASE-TREE:` already carries.

### Boundaries

- **Always:** reads ownership from vouched records; names every path it won't take, with its round where there is one; leaves HEAD, the index and the worktree as they were on any refusal.
- **Asks first:** nothing new. Every new signal is `unreviewed` and goes to the person's yes.
- **Never:** restores, stashes, resets or removes a file. Never changes what a running round's gate or review reads. Never changes how `_review_reach()` (761) clears a path.

## Contracts touched

- **A record is a verdict only while the ledger vouches for it** (`vouched()`). The end trees are read only from vouched done and stop records, and the opening tree only from a vouched ask record. An unvouched record contributes nothing, so its edits are refused.
- **No batch approves itself over an unreviewed edit** (`Sdlc-Landed: by=auto` only without a risk signal). Every new signal is of kind `unreviewed` (R9). The take-in never clears review: it decides who owns a path, and `patch_unreviewed()` still decides whether a review read it.
- **`landing.py` is the one place the factory commits.** No new commit. The amend stages a list that is the same as today's or smaller, plus the taken-in paths, which today's reading refuses.
- **Writes before a WAIT / with no WAIT.** No new one. `patch-verdicts --record` already writes these records, and the new lines are inside them.
- **Modules loaded by path.** The reader lives in `landing.py`, called as `factory.landing.<name>` from `patch_round.py`, as `unmade_edits()` is today. `tests/test_modules.py`'s placement rule holds, since `landing.py` code calls it.
- **The scripts run on Windows.** Git calls only through `factory._git_z` with `-z`. Paths are compared as git prints them, so no `Path` text is compared with git's output.
- **Autopilot never opens or steps a patch round.** This change adds no step. The new readings hold a batch and never release one.

Nothing in `AGENTS.md` needs to change.

## Alternatives rejected

- **The round's snapshot hashes instead of a tree.** This adds no line, and intent question 3 asks for that. A person's round could use them: they are already vouched and taken at its end. Three things count against them:
  - They see content only, so a round that only changes a file's mode would read as changing nothing, and its edit would be refused.
  - They compare a hash of the file on disk with a filtered blob, one `cat-file` per path per tree (780's care in `_hashes_at()`).
  - They can't name what to put a path back to (R4).

  A train's rounds already diff opening tree to `DONE-TREE:` (`train._round_diffs()`), so writing the line for every round gives one rule.
- **The stopped round's snapshot instead of `STOP-TREE:`.** It is relative to the fork as the round stopped. Across a put-back the fork moves, and the hashes would then compare two different bases.
- **Subtraction: drop 780's refusal and name every after-round edit as unreviewed.** That would stop misattribution with less code, but an edit no factory step ran on would land inside a round's amend on a single yes. That undoes 780's decision (intent Outcome 4).
- **Subtraction: have a put-back drop a stopped round's edits** instead of carrying them for a later round to take in. That loses work, and the intent forbids removing anything from the worktree.
- **Take in only a stopped round's paths the later round changed** (intent question 2, the stricter option). This buys no review: the later round's reviewers read only its own diff from its opening tree, and `_review_reach()` clears only content it opened on that a review had read. It would only refuse more.
- **Have the later round's review and `round_check` read from the stopped round's opening tree,** so a review does read the taken-in edit. That changes the round's gate, review line count and prompts. It is a change of its own (see the questions).
- **Put an after-round edit back automatically from the end tree.** That removes the person's edit, which the plugin never does. The refusal names the tree; the person decides.

## Verification

- `./check.sh` is green: ruff, format, `pytest --static`, the full suite and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_land_base.py tests/test_patch_round.py tests/test_train_patch.py -n auto --dist worksteal` passes, with the new tests listed under R1–R11 among those run.
- `uv run --group dev pytest -q tests/test_modules.py tests/test_feature_map.py` passes: the new reader's placement and the README map.
- `accept` runs the `checks.md` section *A round's ownership in the README* (R12) and finds each of the three README places naming round trees, edits after a round and taking in.
- No skill changes, so the skills' cases are not owed. Optionally, the person can make a by-hand pass on a host with a put-back change: edit a file a done round didn't touch, run `/sdlc-factory:land`, and see `land-check` name it as made by none of its rounds rather than `changed since its last review`. This pass is the person's, not a requirement's check.

