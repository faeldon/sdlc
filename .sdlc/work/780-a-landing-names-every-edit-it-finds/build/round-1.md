I've built all five parts at Tier 1, uncommitted. The last full gate (`factory.py check 780`) ran green.

## What changed

**1. Edits no patch round made (bugs 2026-12-31-37 and -31).**
- `landing.unmade_edits()` lists the edits on a put-back change that its done patch rounds didn't make: staged or not, outside the change's folder, counted the way `_counted_dirty()` counts.
- `land-check` and the landing question name each one: `uncommitted outside its folder, made by none of its patch rounds: <paths>: remove each before the yes`. A batch holding one is never clear. The signal uses the existing `unreviewed` kind.
- `land` refuses such an edit before it writes anything, and so does the train's first step for the change. The reading now names `commit` for a put-back change with such an edit even when no round is waiting to be amended.
- `land --patched` refuses one too, but only when it has a round to amend. A round that ended `stop` amends nothing, and its edits stay in the worktree as before.
- Opening a patch round prints the edits under `unmade` and refuses nothing.
- Removing the edit lets the same yes land the change.
- The old advice to "stage it with `git add`" was exactly how bug 37 got an edit in, so that line now says to remove the file; a file meant to land goes in through a patch round.

**2. The bug note (`fixes_unknown`, bug -38).** `land --close` keeps close's note when it proposes a change, and the train's state holds it until the run that finishes the change prints it again. The loop's final JSON has a `fixes_unknown` list (change, `ids`, `why`), with one entry per change. The land skill's Step 4 and `pr.md` now say to report it.

**3. The `resolve` task.** It is gone from every task table, `_land_task()`, `prompts/resolve.md`, its two saved prompt fixtures and its tests. `agent --task resolve` is now rejected as an invalid choice. The `resolve` command and `train-resolve` are unchanged. With the task gone, `frontmatter_ids` had only one caller left, so it moved into `train.py`.

**4. Line endings (nit -32).** `_hashes_at()` now reads files with `git cat-file --filters`, the form a checkout writes, so both sides of the comparison hash the same bytes. What a snapshot holds is unchanged.

## Tests
New tests:
- **Signal and refusal:** `test_a_put_back_change_names_an_edit_no_patch_round_made` (staged and unstaged).
- **Train's first step:** `test_a_train_s_first_step_refuses_an_edit_no_round_made`.
- **`land --patched`:** `test_a_train_s_amend_refuses_an_edit_no_round_made`.
- **Opening a round:** `test_a_patch_round_opening_names_an_edit_no_round_made`.
- **Line endings:** `test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings`.
- **Bug note:** `test_a_bug_close_couldn_t_read_is_named_proposed_and_finished`, `test_the_loop_names_each_bug_its_closes_couldn_t_read`, `test_the_land_skill_reports_each_bug_close_couldn_t_read`.
- **`resolve` task:** `test_the_builder_s_resolve_task_is_gone`.

Tests I changed:
- `test_a_landings_record_never_takes_in_a_path_outside_its_folder` used to expect the train to reach `stack` with a stray file. The commit step now stops it first, which is what the Outcome asks for.
- The old builder-resolve test is deleted. Its point (the step is recorded mid-rebase and goes into the rebased commit) is now asserted in the `train-resolve` test.
- `unmade_edits` is listed in the stage-lifecycle test's `shipped` group.

## Each requirement's broken run
- **Signal:** with the signal line disabled, the put-back test failed on `signal in entry["signals"]`, for both staged and unstaged.
- **`land` refusal:** with `_land_readiness()`'s check disabled, the put-back test failed on its status assertion (the landing wrote its records before the amend refused), and the train-step test failed on `(0, []) == (1, [...])`.
- **`land --patched`:** with its check disabled, the amend test failed on `None == 'uncommitted outside …'`.
- **Train step:** with the reading's check disabled, the train-step test failed on `('close', …) == ('commit', …)`.
- **Opening a round:** with the `unmade` output disabled, the test failed on `None == ['README.md']`. I switched it to `.get()` first so it fails on an assertion rather than a `KeyError`.
- **Bug note:**
  - Dropping it at the finish failed `test_land_pr.py:715`.
  - Dropping it at the proposal failed line 708.
  - Dropping it from the loop failed on `[] == [...]`.
- **Line endings:** reverting to `cat-file blob` failed `one form on both sides`. With the asserts swapped for one run, `the reviewed round's own` failed with `['README.md'] == []`.
- **Skill text and `resolve` task:** both went red on their assertions before I wrote the code (`'`fixes_unknown`' in …` failed; the agent got past argparse).

Every break was put back with Edit and its tests ran green. A grep of the diff finds no `False and` left.

- DECISION: [default] Name the unmade edit under the existing `unreviewed` signal kind rather than adding a new kind? Going ahead with `unreviewed` unless told otherwise.
  - OPTION: `unreviewed` — no review read it, so autopilot weighs it the same; no new kind for `SIGNAL_KINDS`, its test or the risk weights
  - OPTION: a new `unmade` kind — autopilot could weigh it apart; needs a weight, the every-kind fixture and docs
  - WHY: no review has read the edit, and it never lands unless it is removed, so it needs no weight of its own
- DECISION: [default] When a patch round's records won't read, say the unmade-edit "unread" line only if `no snapshot of its last review` isn't already shown? Going ahead with that unless told otherwise.
  - OPTION: only when not already shown — one signal for one cause
  - OPTION: always — two lines for the same unreadable round
  - WHY: the batch already isn't clear for that round, and `land` still refuses
- FINDING: A train round's own tracked edits, left uncommitted by a put-back (634), sit in the next round's opening tree, so no later round counts them as its own. The landing now names them before the yes, where before they were refused after it. Either way the person has to remove them, or carry them in a round that changes those files. Whether a later round should take them in is its own change; it's in `notes.md`.
- FINDING: An edit made after a patch round opened still counts as that round's, because `_patch_item()` diffs against the worktree as it stands now. It is named as `changed since its last review` and lands on a yes that saw it. This change doesn't affect that; it's also in `notes.md`.
- BUILT: none (no answers in the ledger).

Left in `notes.md`: the two follow-ups above, unticked.

## Evidence
- **New and changed tests:** `uv run --group dev pytest -q tests/test_land_base.py -k "…"` plus the PR, loop and agent tests: 14 passed. `tests/test_land_base.py::test_a_landings_record_never_takes_in_a_path_outside_its_folder` and `::test_a_put_back_changes_unreviewed_patch_is_a_signal`: 2 passed.
- **Stage-lifecycle and train-patch tests:** `env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_stage_lifecycle.py` with the four `test_train_patch.py` tests and the amend test: 57 passed.
- **Touched files:** a run over the touched test files gave 983 passed and 3 failed. I fixed two of those failures.
- **Agent-session failure:** the third was `test_a_put_back_change_takes_its_patch_into_its_landing_commit`. Its `monkeypatch.undo()` puts back this session's `SDLC_FACTORY_AGENT_SESSION`, which `train --begin` then refuses. It passes with the marker unset, so it fails in any builder session, whether or not this change is in.
- **First full gate:** `factory.py check 780` was red on 5 tests: 4 in `test_train_patch.py`, from the refusal after a stopped round, and 1 in `test_stage_lifecycle.py`. I fixed both causes.
- **Second full gate:** it ran to the end with no failures and `✔ Validation passed`. It warned that the gate mirror's Actions budget runs out around 2026-12-31.
- **Lint:** `uv run --group dev ruff check .` passes, and `ruff format --check .` finds every file already formatted.
- **Docs:** `git grep` for the task lists, `frontmatter_ids`, the old `git add` advice, the `resolve.md` prompt and the signal wording found nothing left to update. I added the rule to the factory README, `patch-round.md`, the land skill's Step 4 and `pr.md`.
- **Slow run:** an early run of the landing and train test files on one core (`SDLC_CPUS=1`) hit its time limit and was stopped. The later full gates covered those files.
