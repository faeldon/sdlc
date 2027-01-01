---
id: 814
slug: one-reading-of-who-made-each-edit
kind: spec
created: 2027-01-01
updated: 2027-01-01
---

# 814 — One module says which patch round made each edit · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every check below runs unattended: a suite test, or a section of the change's `checks.md` run through `factory.py accept`. Tests named "new" are this change's; the plan gives them their final names.

R1. The reading lives in a new module, `plugins/factory/scripts/round_edits.py`. `factory.py` loads it by path and binds it to a live view of its own names, as it does `patch_round.py`; code reaches it as `factory.round_edits.<name>`. It holds:
- moved from `landing.py`, and no longer defined there: `round_owners()`, `put_back_owners()`, `unmade_edits()`, `_landed_put_back()`, `_tree_paths()` and `_gone_unmade()`;
- the end-tree reader that replaces `_stop_tree()` (R5);
- `round_paths()` (R11).

The module defines no constant. Checks, all in `tests/test_modules.py`:
- The module joins `FACTORY_BOUND` and its names join `FACTORY_NAMES`. That way `test_the_named_code_lives_in_its_module`, `test_the_modules_are_loaded_by_path`, `test_the_modules_are_bound_live` and `test_the_modules_read_nothing_while_loading` fail if a name lives elsewhere, the module is imported, or it reads `factory` while loading.
- A new test modelled on `test_patch_round_defines_no_constant` fails on any top-level assignment but the binding.
- A new `test_the_round_edits_docstring_holds_the_rules` fails unless the docstring states the module's rules: the three answers, the running round's exception, that an unread reading is never clean, and that it only reads.

R2. The module only reads. It stages, commits and amends nothing, asks `sdlc.py` to `ship` or `close` nothing, and writes no file. Check: `test_the_train_and_the_patch_round_commit_nothing` is parametrized over `round_edits.py` too, and fails on any of those calls in it.

R3. `round_owners(root, folder)` gives one answer for every path outside the change folders, for the done rounds not yet in the landing commit (`patch_unamended()`):
- `owned`: each round and the paths it made. A path two rounds made belongs to the later one.
- `after`: each path a round made that changed after that round ended, with that round and its end tree.
- Any other uncommitted path: made by none of the rounds.
- `None` when git, or a round's vouched record, can't be read.

Check: the existing 780 and 789 tests in `tests/test_land_base.py` and the 733 and 752 tests in `tests/test_land.py` pass. The only edits to them are calls to `factory.round_edits.<name>` where they called `factory.landing.<name>`, and the cases R5, R9 and R10 list.

R4. A path is answered the same way at a change's first landing commit (`stage: test`) as on a change a train put back. This holds for every kind of round that can leave it: a person's or a train's; done with a `DONE-TREE:` or without; stopped with a `STOP-TREE:` or without; set aside with an `ASIDE-TREE:`. The landing then takes the path in or refuses it, on both paths. Check: a new test, parametrized over those kinds and the two landings. It fails if `round_owners()` answers differently for the path on the two, or if `land` takes in on one landing a path it refuses on the other.

R5. A round that ended unfinished hands its edits to the next done round. An unfinished round is one stopped with a vouched `STOP-TREE:`, or set aside with a vouched `ASIDE-TREE:`. A done round `k` opened after it owns the paths it changed from its `BASE-TREE:` to that end tree, where they are still uncommitted and `k`'s `BASE-TREE:` holds them as the end tree does. A stopped round with no `STOP-TREE:` hands over nothing, whatever its snapshot names. Checks:
- `test_a_file_an_earlier_patch_round_wrote_lands` passes for all four `first` values, and `test_a_stopped_rounds_edit_not_taken_in_is_refused` passes for all three cases.
- New: a file a set-aside round wrote, put back by hand with different content before the next round opened, is refused by name on both landings.
- New: at `stage: test`, a stopped round recorded with a snapshot and no `STOP-TREE:` (as versions 752 to 788 wrote it) has its file refused as "untracked outside the change's folder, not in the build's snapshot: <path>".

R6. A file there before a round opened is none of that round's. Round `k` doesn't own a path its ask lists as `UNTRACKED:` when both hold:
- no earlier round made it (by R5, or by a done round's own diff);
- while the landing commit isn't made, the newest build round's snapshot doesn't name it.

This holds even when `k` changed the file. Check: a new test, parametrized over "untouched by the round" and "changed by the round", on both landings. It fails unless `land` refuses the path by name and stages nothing:
- at `stage: test`, in 733's words;
- on a put-back, in `UNMADE_SAID`'s words.

R7. A done round recorded before 789, with no `DONE-TREE:`, keeps 780's reading: its diff from its opening tree to the worktree now, less a later deletion (`_gone_unmade()`). One addition: a path in that diff that is untracked now, and that the round's vouched snapshot doesn't name, is none of its. Where such a path exists and the snapshot won't read, the reading is unread (`None`). Checks:
- `test_a_round_recorded_before_its_tree_reads_as_before` passes unchanged.
- New: an untracked file added after such a round ended is refused by name on both landings.

R8. A change's first landing commit reads the rounds once.
- At `stage: test`, `_land_step()` calls `round_owners()` once, before `_ship_args()`, and hands that reading to both `_ship_args()` and `_patch_plan()`. The rerun after a refused commit hands it to `_ship_args()`.
- `_ship_args()` adds an untracked path the newest build round's snapshot names, or one the reading puts in `owned` or `after`. Any other is a stray, refused in today's words. With the reading unread, no patch round's path counts as made.

Checks:
- New: counting `factory.round_edits.round_owners` calls during `land` at `stage: test` with two done rounds gives exactly 1.
- `test_a_stray_there_as_a_patch_round_opened_is_refused` and `test_a_file_added_after_a_round_ended_unfinished_is_refused` pass unchanged.

R9. A stopped round recorded with a `STOP-TREE:` and no snapshot hands its file to the next done round, by R5. That file lands with the round, and before the yes it is named "changed since its last review", so the batch isn't clear and `--by auto` refuses. Checks:
- `test_a_stopped_round_with_no_snapshot_wrote_nothing` also strips the stop record's `STOP-TREE:`, as a round stopped before 752 left it, and still sees the file refused.
- New: with the `STOP-TREE:` kept, the file lands with round 2. `land-check` names it in the `unreviewed` signal and the batch is not clear.

R10. On a put-back, `_amend_patch()` no longer reads an ask's `UNTRACKED:` list. Every path its "there before patch round {k} opened" check refused is refused first by `unmade_refusal()`, from the one reading taken before anything is staged. `PATCH_STRAYS`, and the two `plain = PATCH_STRAYS if why.startswith("untracked")` lines in `cmd_land_patched()` and `_land_step()`, go too. Checks: the put-back cases of R6's test, the existing 780 and 789 put-back tests, and `checks.md`'s *Retired readers* (R14). `PATCH_LANDING_STAYS` in `tests/test_modules.py` drops `PATCH_STRAYS`.

R11. A train compares two paired rounds by what each made. `train._shared_paths()` gets each paired round's paths from `round_edits.round_paths(root, folder, k)`:
- for a round recorded done with a `DONE-TREE:`: the paths from its `BASE-TREE:` to its `DONE-TREE:`, and those it took in by R5;
- for a round with no end record yet (its verdicts say `done` but nothing is recorded): the worktree as it stands (`patch_round._patch_diff()`);
- for a done round with no `DONE-TREE:`: R7's reading.

Check: a new test in `tests/test_train_patch.py`. The lower round is recorded done, and then a path it changed is put back by hand in its worktree. The upper round changed the same path. The test fails unless the train's reading names `patch-aside` with that path in `shared`. The existing pair tests pass.

R12. The patch round and the train ask the module. `patch_round._unmade_named()` and the check in `train._train_reading()` on a put-back change (`unmade_edits(...) != []`) call `factory.round_edits.<name>`. `train._round_diffs()` stays in `train.py`. Check: R13's test. Also `test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree`, which runs `cmd_patch` on a put-back, fails if `_unmade_named()` still reaches a name `landing.py` no longer has.

R13. A test fails if another module starts working out a round's edits for itself. The new `tests/test_modules.py::test_one_module_says_which_round_made_each_edit` walks every script in `plugins/factory/scripts/` except `round_edits.py`. It finds each function that does any of these:
- reads a patch round's end tree: a `done_record()` result's `"tree"`, `PATCH_STOP_TREE_RE` or `PATCH_ASIDE_TREE_RE`;
- reads a patch round's snapshot: `patch_path(..., "snapshot")` read;
- lists the paths between two trees: `diff-tree` with `--name-only`.

Each function it finds must be in the test's list, with why its question is another. The list is compared both ways. It holds at least these:
- the writers `_record_patch_end()` and `train._set_aside()`;
- the parser `done_record()`;
- `_patch_diff()`, a running round's build;
- `landing._review_reach()`, what a review read (761);
- `train._round_diffs()`, which carries a round's content onto the pre-train commit and names no owner;
- `patch_round.loop_stop()`, the lines a round undid (581 R12 (c)).

A second new test writes a scratch module holding an unlisted function of that kind, and fails unless the scan finds it.

R14. Sections of the change's `checks.md`, each one `sh` block that exits 0 while its outcome holds:
- `## The module is reviewed in depth and named`: `.sdlc/config.toml`'s `[review] sensitive` lists `plugins/factory/scripts/round_edits.py`, and `docs/CONTRIBUTING.md`'s *Layout* has a row naming it. The factory README's *Mechanism* naming it is already failed by `test_the_docs_name_every_factory_module`.
- `## Retired readers`: `_patch_strays`, `_patch_wrote`, `patch_snapshot` and `PATCH_STRAYS` are defined nowhere in `plugins/factory/scripts/`, and `round_owners`, `unmade_edits` and `put_back_owners` are not defined in `landing.py`. `test_a_stopped_rounds_snapshot_makes_it_no_done_round` drops its `patch_snapshot()` assertion and keeps its `done_patches()` one.

## Design

**What this rests on, checked in the code.**
- `worktree_tree()` writes the worktree as git would commit it, untracked files included. So every round tree (`BASE-TREE:`, `DONE-TREE:`, `STOP-TREE:`, `ASIDE-TREE:`) holds the untracked files as they stood. Two trees can show that a round made a file; a snapshot can't.
- A round's snapshot (`_landing_hashes()`) hashes every path the change touches against the base. It shows that a file existed when the round ended, never that the round made it. That is why 733 needed the ask's `UNTRACKED:` list beside it, and why the module keeps that list (R6).
- At `stage: test` the landing commit isn't made. `HEAD` holds no build or round edit, so `round_owners()`'s "uncommitted" covers all of them. `_patch_plan()` already reads it that way today.
- `_pair_step()` reaches `_shared_paths()` only when both rounds' steps are `patch-end` ending done. That means either a round whose verdicts say done but whose end isn't recorded (still running, no `DONE-TREE:`), or one recorded done and not yet amended in (`_round_step()`, `_ends()`).
- `_amend_patch()`'s "there before" check can't be reached past `unmade_refusal()`. Every path it names is untracked, uncommitted and owned by no round, so `unmade_edits()` names it first. The one way past, a `HEAD` that isn't the landing's commit, is refused a few lines later by the `LANDED` check.
- No record line is added or changed. The module reads the records rounds write today (ask, done, stop, aside, snapshot), each only while `vouched()`.

**The module.** `round_edits.py` answers one question: which done patch round, not yet in the landing commit, made each path outside the change folders. It gives three answers, or says it can't read:
- `round_owners()` builds the answer from each round's own records, oldest first.
- `_made(k)` is what one round made:
  - its own diff (`BASE-TREE:` to `DONE-TREE:`, or 780's reading with R7's check when it has no end tree);
  - plus what it takes in from an unfinished round before it (R5);
  - less what was there before it opened (R6).
- The newest round that made a path owns it (789 R5). A path a round made that differs between its end tree and the worktree now goes to `after` (789 R4), unless another round owns it.
- `round_paths(k)` returns one round's `_made(k)` before those two splits: what the train's pair compares. A round with no end record is its live diff.
- `put_back_owners()`, `unmade_edits()` and `_landed_put_back()` move unchanged. The end-tree reader takes `STOP-TREE:` or `ASIDE-TREE:`.
- It calls `factory.landing._status_entries()`, `_counted_dirty()`, `_base_ignored()`, `_hashes_at()` and `_review_fork()` where it reads git status or a file's content. Those stay the landing's, as other callers use them.

**Who asks it.**
- `landing.py`:
  - `_ship_args()` adds what the build's snapshot or the reading names.
  - `_patch_plan()`, `_patch_item()`, `_amend_patch()`, `unmade_refusal()`, `unmade_said()` and `patch_unreviewed()` take the reading they are handed.
  - `land_signals()`, `_land_readiness()` and `change_entry()` read it once through `put_back_owners()`, as today.
- `patch_round._unmade_named()` and `train._train_reading()` call it for a put-back.
- `train._shared_paths()` calls `round_paths()`.

The landing's words stay the landing's: `UNMADE_SAID`, `AFTER_SAID`, `unmade_said()`, `unmade_refusal()`, and the stray words in `_ship_args()`. The module answers, and the landing words the answer.

**Where the two rules disagree today, and which answer wins.** In no case below does an edit land unnamed; each that lands is named before the yes.
- **A.** A set-aside round's file, put back by hand as it was and untouched by the next round. Today it lands at a first landing (the aside tree holds it) and is refused on a put-back (nothing reads aside rounds there). After: it lands with the next done round (R5), as 752's test pins. Put back with different content, it is refused on both.
- **B.** A stopped round with a snapshot and no `STOP-TREE:`. Today it lands at a first landing and is refused on a put-back (789 R7). After: refused on both (R5). The snapshot can't say what the round changed from its opening.
- **C.** A file untracked as round `k` opened, made by no earlier round and not the build's, that `k` then changed. Today it is refused at a first landing (733) and lands with `k` on a put-back, named unreviewed. After: refused on both (R6). Its content before `k` is no round's.
- **D.** An untracked file added after a round with no end tree ended. Today it is refused at a first landing (the round's snapshot lacks it) and lands on a put-back (780's reading). After: refused on both (R7). This is the one piece of the snapshot rule that survives, inside the module, and only for these older records.
- **E.** A stopped round's file that changed between its stop and the next round's opening. Today it lands at a first landing, named unreviewed, and is refused on a put-back (789 R7). After: refused on both (R5).
- **F.** A stopped round with a `STOP-TREE:` and no snapshot. Today it is refused at a first landing (752) and lands on a put-back. After: it lands with the next done round, named unreviewed, on both (R9). 752 refused it because nothing proved what the round wrote, and the stop tree is that proof.
- **G.** A paired lower round, recorded done, whose path was put back by hand afterwards. Today it isn't counted as shared (the live diff misses it). After: it is shared, and the upper round is set aside (R11).

**Edge cases the requirements name.**
- A round tree or snapshot git can't read leaves the whole reading `None`. Every caller treats that as unread, as 789 R8 does, never as clean.
- While a rebase is stopped, the change's commit is `REBASE_HEAD`, as `round_owners()` reads it today.
- An untracked path the base ignores is neither counted nor staged (`_counted_dirty()`, `_patch_item()`), as today.
- Every reading is taken before the first write: a first landing's before `_write_amended()` and `ship`, a put-back's before the first stage. A read never follows the step that moved what it reads.

**Boundaries.**
- Always: one reading per landing step, handed to each reader; an unread reading refuses.
- Asks first: nothing new. The landing's question and its signals are unchanged but for the cases above.
- Never:
  - a record written or changed;
  - whether a review read an edit (`_review_reach()` stays in the landing);
  - a running round's live diff taken from its callers (`_patch_diff()` stays in `patch_round.py`);
  - a commit or stage outside `landing.py`.

## Contracts touched

- **`landing.py` is the one place the factory commits.** The module only reads (R2). Every stage, amend and record write stays in `landing.py`: `_amend_patch()`, `_write_amended()`, `_land_commit()` and `_amend_record()`.
- **A record counts only while the records ledger vouches for it.** Every record the module reads is read through `vouched()`, or a reader that checks it (`patch_asks()`, `done_record()`, `done_patches()`), as today.
- **Modules are loaded by path, never imported, and bound to `factory.py`'s names.** The module follows `patch_round.py`'s pattern: `factory = None` until bound, nothing read at load, every shared name as `factory.<name>`. R1's tests hold this.
- **No batch approves itself over an edit no review read.** Every path that lands with a round no review read is still named in the `unreviewed` signal (`patch_unreviewed()`, `land_unreviewed()`), which keeps the batch from being clear. Case F is held by R9's test.
- **`[review] sensitive` is read from the base branch.** Adding the module there deepens review of later changes to it. This change is reviewed in depth anyway, since it touches `landing.py` and `train.py`.
- **The scripts run on Windows.** The module starts no subprocess of its own and gets git through `factory._git_z()` and its siblings. Paths compared with git's output stay POSIX.
- **`AGENTS.md`'s map.** Unchanged: since 695 it points to the factory README's *Mechanism* for the list of modules, so only the README and `CONTRIBUTING.md`'s *Layout* name the new one.
- **No policy invariant needs to change.**

## Alternatives rejected

- **Fix the next wrong reader where it stands.** That has been done five times (733, 752, 761, 780, 789). Each fix left the other readers as they were, and the next bug came from where they disagreed.
- **Move both rules into the module side by side**, the snapshot rule for a first landing and the tree rule for a put-back. The disagreements above would still be there, just in one file. One rule answers both.
- **Keep the snapshot rule and retire the tree rule.** A snapshot hashes files against the base. It can't say what a round changed from its opening, or that a path changed after the round ended (789 R4), and it reads a line-ending conversion as an edit (789 R10).
- **Derive "there before" from the trees instead of the ask's `UNTRACKED:` list.** A path in the opening tree but not in the commit would do on a put-back. At a first landing the build's own new files match too, so it needs the build's snapshot anyway. The list is the record made at the moment that matters, and the module reads it in one place.
- **Record what each round owns as it ends.** That would add a record line, and records from earlier versions lack it, so the reading from trees would have to stay alongside.
- **Move `_patch_item()` into the module**, as the seed proposed. It builds the commit's `.amended` record and `Patched (patch-<k>)` paragraph. Its filter of paths is what git can stage, not who made them. 500 R5 keeps it beside the commit (`PATCH_LANDING_STAYS`).
- **Move `_patch_diff()`.** Its callers all read a round still running, whose build is the worktree. That is the intent's one exception, and the guard's list names it.
- **Move `_round_diffs()`.** It carries a round's content onto the pre-train commit and decides no owner. Moving it would put a write-side helper into a module that only reads.
- **Move `_asks_read()`.** It decides how `land_signals()` words an unread reading, which is the landing's choice of words. It stays beside the words.
- **The subtraction.** The change removes `_patch_strays()`, `_patch_wrote()`, `patch_snapshot()`, `_amend_patch()`'s untracked check and `PATCH_STRAYS`, and the first landing's second reading of the same files. It adds back only the one check R7 keeps for records from before 789.

## Verification

- `./check.sh` exits 0. It runs ruff, the format check, `pytest --static`, the suite, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py tests/test_land_base.py tests/test_train_patch.py tests/test_patch_round.py tests/test_train_loop.py tests/test_modules.py` passes, the new tests of R4 to R13 among them.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN`, or the landing's own run of it, shows both `checks.md` sections of R14 passing.
- `git diff --stat` against the base should show fewer lines in `landing.py`, `train.py` and `round_edits.py` together than `landing.py` and `train.py` held before. That is the intent's "less code", read by the person; no check enforces it.
- None of the *Checks only a person runs* is due. No skill changes, so the skills' cases aren't in scope, and a remote gate run is the person's to make or skip.

