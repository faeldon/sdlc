---
id: 243
slug: stage-only-own-edits
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 243 — Ship and close stage only what their own step changed · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code:

- A stop in `cmd_resolve()` (`scripts/sdlc.py:5107`) happens after `start` has committed all uncommitted work as the aside commit (`ASIDE_MESSAGE`, lines 5244–5250). So any tracked file that differs from the index at a stop is an edit made during that stop, which means the resolver made it.
- At a stop, the index already holds the files git merged cleanly for the commit being replayed. "Staged against `HEAD`" therefore can't tell the resolver's edits apart from that commit's own changes. Only "worktree against index" can.
- Close already refuses a main checkout with uncommitted tracked changes, before it starts (`_close_refusals()`, `scripts/closing.py:961`). The race in 2026-12-04-11 lands in the gap between that check and `_close_commit()`. The merge, `verify`, `measure` and `archive` steps run in that gap, `archive` calls the tracker, and the gap is all under `_main_lock()`.
- Another session's `/sdlc:idea` or `/sdlc:bug` edits the main checkout's register *without* the lock. Only its `inbox-commit` takes the lock (`cmd_inbox_commit()`, `sdlc.py:7790`). So that edit can be on disk while close holds the lock.
- The factory never runs `sdlc.py resolve --continue`. `fresh` runs only `resolve` and `resolve --abort` (`factory.py:6426`, `6440`). The train's `resolve --continue` is `landing.py`'s own `cmd_resolve()` (`landing.py:2983`), which already refuses edits outside the conflicted files by name (`_stray()`).

1. **R1.** At a stop, `sdlc.py resolve <NNN> --continue` stages every tracked file the worktree changed against the index outside the unmerged set (modified or deleted), together with the conflicted files, and the rebase goes on. `test_resolve_continue_stages_edits_outside_the_conflicted_files` (`tests/test_sdlc.py`) fails without this. It sets up a conflict in one file, resolves it, edits a second tracked file that didn't conflict, and runs `--continue`. Today that is refused. After the fix the state is `clean` and the second file's edit is in the resolved work.
2. **R2.** Those files are named:
   - in the `--continue` report's new `outside` list;
   - in `resolved` once the rebase is done;
   - in the change's `conflicts.md` section, so ship's Step 3 reads them against both sides.

   The same test asserts all three. `.sdlc/last-id` stays left out, as `finish()` already does.
3. **R3.** `outside` is read once, before any `git add` in that `--continue`, as worktree against index (`git diff --name-only -z`), minus the unmerged files. A file the replayed commit changed and git merged cleanly is never in it. `test_resolve_outside_never_names_a_cleanly_merged_file` (`tests/test_sdlc.py`) fails if it is. The test uses a replayed commit that touches one conflicting file and one that merges cleanly.
4. **R4.** When the rebase still won't go on with nothing unmerged, the refusal names every path `git status --porcelain` shows in the worktree (as in `_unmerged()`, by `-z`), beside git's message. It never passes git's message on alone. `test_resolve_refusal_names_what_blocks_the_rebase` (`tests/test_sdlc.py`) fails if a path isn't in `reason`. The test patches `_go_on` to fail and leaves an untracked file in the worktree.
5. **R5.** `skills/ship/conflict.md` says three things:
   - an edit outside the conflicted files is staged as part of the resolution and named in `outside` and `conflicts.md`;
   - Step 3 reads those files like the conflicted ones;
   - the abort rule stays: a `--continue` refused twice on the same files means abort.

   `test_ship_conflict_says_edits_outside_the_list_are_named` (`tests/test_skills.py`) fails if `conflict.md` doesn't name `outside`.
6. **R6.** Close's `Close` commit takes the register from `HEAD`'s committed copy, never the working tree's. The text committed is `register_plan()` run on `git show HEAD:<reg>`. It is staged as a blob (`git hash-object -w --stdin --path <reg>`, then `git update-index --cacheinfo`), never by `git add` of the file. `test_close_commits_only_its_own_register_edits` (`tests/test_register_lands.py`) fails without this. In the test, a stand-in for a step between the merge and `remove folder` appends an entry to the main checkout's register. After close, `HEAD`'s register doesn't hold that entry and equals the plan on the pre-close text. Marked `portable`, so the blob's bytes (UTF-8, `\n`) are checked on Windows too.
7. **R7.** After that close, the main checkout's register holds the other session's entry *and* close's edits. So `git diff HEAD -- <reg>` shows only the other entry, and a following `inbox-commit` commits `File <id>` for that entry alone. The same test asserts both.
8. **R8.** In two cases close leaves the working copy byte for byte as it was, still makes the `Close` commit, and says why in its report's new `register_left`:
   - the plan run on the working copy has refusals (a held id that the uncommitted copy holds with other text);
   - the working copy changed between close's read and its write.

   `test_close_leaves_a_register_it_cannot_merge_into_and_says_why` (`tests/test_register_lands.py`) fails if the working copy changes or `register_left` is empty.
9. **R9.** When the `Close` commit fails, the main checkout is as close found it: the folder is restored, the index is reset, and the working register is byte for byte what it was, the other session's entry included. `test_a_failed_close_commit_keeps_another_sessions_register_edit` (`tests/test_register_lands.py`) fails otherwise. It patches `git commit` to fail.
10. **R10.** A close with a clean register behaves as today: `Close` commit content, a clean main checkout after, and a rerun that files nothing twice. `test_close_files_and_retires_in_the_close_commit` and `test_a_rerun_never_calls_a_written_close_commit_new` (`tests/test_push.py`) pass unchanged.

## Design

**`resolve --continue` (`cmd_resolve()`, `mode == "continue"`).** After the marker check and before any `git add`:

1. Read `outside` = `git diff --name-only -z` (worktree against index), minus `_unmerged(tree)`, minus `.sdlc/last-id`. This goes in a small helper `_unstaged(tree)`, next to `_unmerged()` and with the same `-z` and no strip.
2. Stage the conflicted files, as today, then each `outside` path with `git add -A -- <path>`, so a deletion is staged too.
3. Add `outside` to the pending blob (`_set_pending()`). `finish()` already lists everything pending in `resolved` and in `conflicts.md`, so R2 needs no second record.
4. Set `report["outside"]`, a new key next to `conflicted` and `resolved`, defaulting to `[]`.

Not done for `outside` files:

- **The marker check.** It stays on conflicted files only. A file outside the conflict can legitimately hold a marker-shaped line, as test data.
- **Untracked files.** Git doesn't refuse to go on over them. They stay in the worktree and end up in the uncommitted work after `finish()`'s mixed reset, which ship commits.

The `the rebase won't go on` refusal and the one in `step()` (`the rebase stopped`) both get a `blocking` list from `git status --porcelain -z`, named in `reason` ahead of git's last 300 characters (R4).

`skills/ship/conflict.md`, Step 0: one paragraph after the `--continue` block saying what `outside` is. Step 3: "each file `conflicts.md` lists" already covers the new files. No new command, so no `allowed-tools` change.

**Close (`_close_commit()`).** Under the lock it already holds:

- `head` = `git show HEAD:<reg>` (empty when untracked).
- `work` = the file's text, or None when it is missing.
- `plan = _branch_register_plan(main, branch, head)`. Refusals refuse as today. This is the same plan `_close_refusals()` checked against the base branch's tip.
- If `work == head`: write `plan["text"]` to the working copy, as now.
- Else: `wplan = _branch_register_plan(main, branch, work)`. If `wplan` has no refusals and a re-read of the file still equals `work`, write `wplan["text"]`. Otherwise leave the file and set `register_left`.
- Stage `plan["text"]` as a blob. The input is `bytes` (`text.encode("utf-8")`) to a non-text-mode `subprocess.run`, so no newline translation happens on Windows. `--path` applies the same filters `git add` would. Then `git update-index --add --cacheinfo 100644,<blob>,<reg>`, then `git rm -r -q <folder>`, then `commit` as today.
- On failure: `git reset -q HEAD -- <folder> <reg>` and check out the folder, as today. Then put the working register back to `work` (unlink it when it was None) only if close wrote it. The other session's text is never replaced by `head`.

The order stays: write the working copy, then commit. A crash between the two leaves what today's code leaves, a working copy carrying close's edits, so the rerun that finds the folder gone is done and leaves no reversed diff behind.

`register_left` goes onto close's report next to `register`. The close skill shows the report as it does now; no skill change.

**Docs.** Three updates:

- `_close_commit()`'s docstring. "an entry filed meanwhile is kept" becomes: committed from `HEAD`'s copy, and an uncommitted edit is left uncommitted.
- `docs/REFERENCE.md` line 532. Close's register edits are made to the base branch's committed register, and an edit another session hasn't committed yet stays uncommitted in the main checkout for its `inbox-commit`.
- `cmd_resolve()`'s docstring. `continue` also stages the resolver's edits outside the conflicted files, and names them.

## Contracts touched

- **Every git step close takes is one git refuses when something would be lost, and a rerun resumes.** `update-index --cacheinfo` and `hash-object` overwrite nothing in the worktree. The failure path now restores *more* than before (R9). The rerun path (folder no longer tracked → done) doesn't change.
- **Close holds `_main_lock()` from its merge to the `Close` commit, whose first parent is the change's commit.** Kept, and this is the reason close doesn't refuse here: a refusal at `remove folder` would release the lock after the merge, and the waiting `inbox-commit` would put a `File` commit between the change and its `Close`, which `closed_changes()` would misread.
- **`inbox-commit` is the only code that commits the register on its own.** Unchanged. Close still commits it only inside the `Close` commit, and now commits only its own edits.
- **Closing is a sensitive path (`[review] sensitive`, `closing.py`).** All of close's change is in `_close_commit()`, plus one new report key.
- **No stash, no merge of the base into a branch, no `--force`/`--hard`.** Nothing new of either kind. `resolve` only stages more.
- **Windows (`tests/test_windows.py`).** The one new `subprocess.run` with input passes bytes, so it isn't text mode. Every text-mode call names `encoding="utf-8"`. Every `write_text` passes `newline="\n"`. Paths come from git as `-z` POSIX.
- **REVIEW.md, "Git state read after the step that changed it".** `outside` and `blocking` are read before the `git add` that would change them (R3). `head` is read from `HEAD` before the folder's `git rm`.
- **The factory.** Untouched. `landing.py`'s `resolve --continue` keeps refusing strays (its 198 R1–R4), and `fresh` never continues.

No invariant needs to change.

## Alternatives rejected

- **Close refuses when the register is dirty at the commit.** It would refuse after the merge and release the lock, which lets the other session's `File` commit land between the change's commit and its `Close` (see Contracts). Refusing before the merge doesn't close the gap either: `measure` and `archive` run after it.
- **Close waits, holding the lock, for the register to come clean.** The other session's `inbox-commit` needs that same lock, so the wait could only end by timing out.
- **`resolve --continue` refuses, naming the extra edits.** This is the factory's rule, where nobody is watching and the resolver is held to its files. In ship, an edit outside the list is sometimes what the resolution needs (the version renumber in 2026-12-04-9). A refusal would leave only an abort, and the review would never see the edit. Staging it and naming it in `conflicts.md` keeps it visible to Step 3.
- **Staging untracked files too, or checking markers in `outside` files.** Git doesn't block on the first. The second would refuse legitimate test data.
- **Rewriting the working register from `HEAD` after the commit.** That would delete the other session's edit, the loss this change exists to stop.

## Verification

- `./check.sh` passes: ruff check, ruff format --check, pytest across cores, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_sdlc.py -k resolve tests/test_register_lands.py tests/test_push.py tests/test_resolve.py` passes, including the new tests named in R1–R9.
- `uv run --group dev pytest -q -m portable` passes, including R6's test.
- For the person: on the next ship that resolves a conflict for real, read the `conflicts.md` section and check that every file the resolution touched is listed.

