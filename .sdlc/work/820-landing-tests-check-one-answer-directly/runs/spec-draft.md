---
id: 820
slug: landing-tests-check-one-answer-directly
kind: spec
created: 2027-01-01
updated: 2027-01-01
---

# 820 — Landing tests check one answer directly, not with a whole landing · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Tests are named by name, not by line: the survey's line numbers were read at 29c46cf3 and have
drifted by a line or so since. "Removed" means the test or case is deleted. What still covers each
one is in the Design's table *What goes, and what still covers it*.

**`tests/test_train_marshal.py`**

R1. A new test, `test_addition_refusal_answers_each_kind_of_addition`, calls
`train.addition_refusal()` directly on one train's state, with one input changed at a time. Each
row checks one answer:
- `("refused", NO_ADDITION_AUTOPILOT)` for a state `by: autopilot`;
- `("refused", NO_ADDITION_BEFORE)` for a state with no `ready_at_begin`;
- `("refused", "<name> depends on 004, which is neither in this train nor closed on main")`;
- `("refused", "past [land] batch = 2")`;
- `("next", "land.auto is off on the base branch")` with `[land] auto = false`;
- beside them, the accepted case: a ready change that depends on a live change of the train
  returns its entry and `None`.

It replaces `test_with_land_auto_off_nothing_joins`,
`test_an_addition_whose_dependency_is_still_open_is_refused`,
`test_an_addition_past_the_batch_limit_is_refused`, `test_autopilots_train_takes_no_addition` and
the second half (604 R7) of `test_a_train_from_before_the_marshal_lands_as_before`, all removed.
Check: the new test; R28's searches; the builder's M1–M5 (R27).

R2. `test_a_plan_past_the_batch_limit_is_refused` stays, and its train also carries an addition.
The train has a third change that became ready after `--begin`, and the plan's reply adds
`ADD: 003`. The one train then refuses both the `ORDER` (`fell back: ORDER holds 2 changes, past
[land] batch = 1`) and the addition (`refused: past [land] batch = 1`). So one test still takes a
committed `[land] batch` through a real train to both of the marshal's checks. Check: that test.

R3. `test_the_loop_runs_a_pairs_steps_in_one_group` becomes
`test_a_pairs_build_group_starts_both_builders_together`:
- It stays `real_processes`.
- It first drives the train in process, inside a `monkeypatch.context()` that calls
  `in_process.in_process()`, as far as the reading that names `patch-build` with the pair under
  `with`.
- Once that context has exited, it takes the single group `train._run_plan()` gives for the
  reading and makes one real `train._run_group()` call on it.
- It asserts that both builders' sessions met (`meet()`), each recorded for its own change.
- It lands nothing.

`REAL_PROCESS_TESTS` in `tests/in_process.py` names the new test in place of the old.
Check: the test; `tests/test_land.py::test_the_boundary_set_is_named`; R28's searches.

R4. The second half of `test_autopilots_train_meets_the_marshals_checks` (a kept line in
autopilot's train) is removed. Its two asserts move to the second half of
`tests/test_train_patch.py::test_autopilot_s_train_never_opens_a_round`: it now drives with
`marshal=_ruling()`, asserts that the marshal saw only `plan` (with the message `"no call on a kept
line"` kept as it is), and asserts that the ejections are `[(<change 2>, "review")]`. The `before`
side of `test_with_no_marshal_reply_the_train_lands_as_today` is removed, along with its
`landed["none"] == landed["before"]` comparison. The `none` side keeps its assert that all three
changes land. Check: those tests; R28's searches.

R5. A refused `FAULT`:
- `test_a_fault_quoting_a_line_not_in_the_red_still_bisects` stays driven, and also asserts that
  its call's checked record (`_checked()`) holds `OUTCOME: fell back: EVIDENCE 'FAIL tests/bb.txt'
  isn't a whole line of the red output`.
- `test_a_fault_naming_three_changes_falls_back` is removed, in favour of direct
  `train.marshal_check()` calls in a new `test_marshal_check_refuses_a_fault_past_the_pair`. A
  `FAULT` of three live changes gives `FAULT names 3 changes, past the 2 one ruling may lay a red
  on`, and one naming a change twice gives `FAULT names 001-aa twice`. Beside them, a `FAULT` of
  two distinct live changes reaches `_fault_proof()` (stood in) and returns `None`.
- The `shared` side of `test_a_fault_on_a_path_another_live_change_edits_still_bisects` is removed.
  It becomes a row of `test_fault_evidence_is_a_whole_line_of_its_length`: `_fault_refusal()`
  gives `... is in no red gate of 002-bb's own and names no path only 002-bb edits` when
  `_own_reds` holds nothing and `_own_paths` gives the quoted path to both changes. The `own` side
  stays driven, as the accepted case.

Check: those tests; R28's searches; M6–M8.

R6. `test_a_plan_that_breaks_a_dependency_is_refused` is removed. In its place,
`test_a_plan_that_adds_or_drops_a_change_is_refused` gains two `order_refusal()` calls on its
state, with change 2's entry given `depends_on: ["001"]`:
- `["2", "1", "3"]` gives `ORDER puts 002-bb before 001-aa, which it depends on`;
- `["1", "2", "3"]` gives `None`.

This is built after R5, whose checked-record assert now carries what the removed test proved about
a fell-back outcome reaching the checked record. Check: the test; R28's searches; M9.

R7. `test_a_repeated_patcher_and_broken_pair_calls_the_marshal` keeps its `loop` side driven. Its
`none` and `self` sides are removed. In their place are direct `train._loops()` calls on rows with
`after` set:
- a row with no earlier pair gives `False`;
- a row whose `after` is its `hit` gives `False`;
- beside them, the loop side's repeated pair gives `True`.

Check: the test; R28's searches; M10–M11.

**`tests/test_train_gate.py`**

R8. Of the cases built on `_kept_then_fixed()`, three stay driven:
`test_a_docs_only_fix_reuses_the_green_build`, the `build-when` case and the `moved-base` case of
`test_a_fix_the_green_build_cant_cover_runs_it_in_full`. These cases are removed: its `sensitive`
and `changed-batch` cases, both cases of `test_no_reuse_without_a_valid_build_when`, and all four of
`test_an_earlier_build_the_reuse_cant_take_runs_it_in_full`.

A new table, `test_reusable_build_answers_each_earlier_build`, calls `train._reusable_build()`
directly, one row for each case removed, each expecting `None`. Beside them, a docs-only row
expects `{round: 1, attempt: 1, ...}`. The `changed-batch` row calls it on a state whose tip was
really re-stacked with 001 under it, so the tip's own `_stack_matches()` passes and the earlier
build's `_stack_matches()` is the one that refuses. The table holds no `_kept_then_fixed()`
argument tuples. Check: the table; R28's searches; M12–M19.

R9. `test_bisect_check_is_read_from_the_base_branch_alone` and
`test_bisect_remote_is_read_from_the_base_branch_alone` are removed.
- `tests/test_factory_gate.py::test_land_remote_is_read_from_the_base_branch_alone` is
  parametrised over `land_remote` and `bisect_remote`. In the `bisect_remote` case, a landing gate
  at a bisected prefix (through `_in_a_train()`) runs the base branch's `bisect_check`. The
  `bisect_remote` set only in the change's own checkout never runs, and no attempt says `Remote:`.
- A new `test_bisect_for_reads_bisect_check_from_the_base_branch_alone` calls `train.bisect_for()`
  with the real `factory._base_command()`. A `bisect_check` only the change's own checkout names
  gives `None`; beside it, the base branch naming one gives that command.

Check: both tests; R28's searches; M20–M21.

R10. `test_a_check_on_merge_base_fails_as_stacked` is removed. The check in
`test_failing_acceptance_checks_as_stacked_eject_only_that_change` becomes
`git diff --quiet "$(git merge-base HEAD main)" HEAD -- aa.txt`, and the test's asserts stay: it
passes before the stack (`before == ["accept"]`) and ejects change 2 as stacked. The `leave it out`
case of `test_a_stacked_check_out_of_time_pauses_the_train` is removed, and `run it again` stays.
Check: those tests; R28's searches.

R11. `test_a_remote_round_pass_is_reusable` and
`test_a_remote_tip_gate_covers_the_train_and_lands_gate_full` are removed, and so is the
`other-digest` case of `test_a_round_scope_gate_runs_check_without_its_remainder`. That case is the
only test of the digest comparison in `train.land_rest_for()`, so a new
`test_land_rest_for_runs_only_on_the_rounds_own_digest` takes its place:
- on a round attempt whose `changed` is the landing's own digest, it returns `(land_rest, env)`;
- on one whose `changed` is another digest, it returns `None`.

Check: the new test; R28's searches; M22.

R12. Six cases of `test_reusable_gate_refuses` are removed: `build-due`, `unvouched`,
`newest-fails`, `other-command`, `pruned` and `no-worktree`. Each becomes a row in
`test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict`, evaluated on its state
before `runs/land-resolved` is written, with the test's own found case beside them. Each row
changes one record or one stand-in, expects `reusable_gate(state, name) is None`, and puts back
what it changed before the next row. `code-move` and `untracked` stay driven. Check: those tests;
R28's searches; M23–M28.

R13. `test_a_kept_landing_change_ejects_only_its_change` is removed. Its asserts move to
`test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh`'s first train:
- `kept 1 change` in the ejection's reason;
- the ejected change still on its old base (`HEAD^` is the base as `--begin` found it);
- one `Close` commit.

The docstrings of `test_failing_acceptance_checks_as_stacked_eject_only_that_change` and
`test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change` name
`tests/test_train_loop.py::test_train_run_stops_at_a_kept_change_and_resumes` in place of the
removed test. That test re-stacks a change past an ejected one and lands it. Check: those tests;
R28's searches, which find the old name nowhere in the file.

R14. `test_a_train_of_one_runs_the_build_before_it_lands` and both cases of
`test_no_build_runs_unless_a_change_calls_for_it` are removed, as is the `still` case of
`test_a_train_of_one_is_gated_at_its_tip`. A new `test_train_build_names_the_build_only_when_due`
calls `train._train_build()`:
- with a build and a change calling for it, it returns `{"next": "build", "change": <tip>}`;
- with no `[commands] build`, or no change calling for it, it returns `None`.

The `rebased` case of `test_a_train_of_one_is_gated_at_its_tip` stays, as the test's only case.
Check: the tests; R28's searches; M29–M30.

R15. `test_a_leak_under_the_tip_ejects_the_change_that_holds_it` runs under the `ejecting` fixture,
its asserts unchanged, so it runs no patch round nobody asked for. Check: that test.

**`tests/test_pull_request.py`**

R16. `test_a_fixup_under_the_work_folder_is_refused` keeps three of its twelve cases, written as
explicit `(path, reverted)` rows in place of its two crossed `parametrize` lists:
- `OURS`, not reverted;
- `.SDLC` (the symlink, with the ignored file), not reverted;
- the register, reverted.

A new `test_overlaps_holds_every_spelling_of_the_work_folder` calls `land_change._overlaps(path,
".sdlc/work")`:
- `True` for each of the six paths;
- `False` beside them for `.sdlc/workshop/x`, `.sdlc/reports/notes.md` and `fix.txt`.

Check: both tests; R28's searches; M31–M33.

R17. `test_a_changed_command_is_asked_again` keeps two of its four cases, written as explicit rows:
`deploy` not fetched, and `cleanup` fetched. Check: that test;
`test_a_run_that_waits_approves_nothing_new`; R28's searches.

R18. `test_a_path_can_t_hide_another_in_the_preview` becomes one case, with no `parametrize`: one
whole run whose two paths each hold `\n`, `\r` and `\u2028`, `\r` among them. Only the whole run
reads git's output as bytes, where a switch to text would turn up only as a `\r`. A new
`test_one_line_quotes_each_line_break` asserts that `land_change._one_line()` quotes a path holding
each separator alone (`json.dumps`), beside a printable path returned as it is. Check: both tests;
R28's searches; M34.

R19. `test_a_diverged_branch_is_refused` drops `amended` and keeps `rebased`, `reset` and `merged`.
Check: that test; R28's searches.

R20. `test_a_finish_stopped_at_any_step_runs_the_deploy_once` runs seven cases, written as explicit
`(stop, before)` rows in place of its crossed lists and its skip:
- `("_step_take_base", True)`;
- `("_step_take_base", False)`;
- `("_step_shape", False)`;
- `("_step_archive", False)`;
- `("_step_record_landing", False)`;
- `("_step_remove_worktree", True)`;
- `("_note_deploying", False)`.

A comment beside the rows names each case left out and the case it equals, because nothing is
written between the two:

| Left out | Equals |
|---|---|
| before `_step_shape` | after `_step_take_base` |
| before `_step_archive` | after `_step_shape` |
| before `_step_record_landing` | after `_step_archive` |
| before `_note_deploying` | before `_step_record_landing` |

`test_a_rerun_resumes_from_any_stop` and `test_a_fold_resumes_from_any_stop` are written the same
way. Each drops its `("_push_change", True)` row, with a comment that it equals "after `_save`".
Check: those tests; R28's searches.

R21. `test_pr_check_says_whether_github_requires_the_named_checks` keeps one whole `pr-check` run,
its `unmet` row naming `lint`, exit 1. `test_pr_check_says_what_auto_merge_would_wait_on` keeps
one too, its `unmet` row, exit 0. A new `test_merge_requirements_read_into_each_pr_check_line`
takes each of the other rows of both tables as follows:
- sets the fake's `land`;
- calls the GitHub tracker's `merge_requirements("main", ...)`;
- feeds the reading to `land_change._required_line()` and `land_change._waits_line()`;
- asserts each line's state and `do`;
- asserts that no call the fake recorded writes (`_writes()`).

Check: the three tests; M35–M36.

R22. Twin rows in the pull-request table tests:
- In `test_pr_check_names_each_prerequisite_unmet`, the `tracker` and `numbers` rows, which break
  the same config, become one `tracker` row that asserts both lines `unmet`, with `github` in each
  `do`.
- Its two `base branch` rows are removed.
- In `test_only_a_base_that_is_behind_is_marked_behind`, its `behind` and `ahead` cases now assert
  exit 1, `unmet`, and their `do`: `git pull --ff-only` for behind, `/sdlc:publish` for ahead.

So "a bad base branch exits 1" is still checked. Check: those tests; R28's searches.

R23. `test_allow_auto_merge_refuses_a_name_not_owner_slash_repo` builds one repo and loops over the
six malformed names, with no `parametrize`. Each must exit 1 with `changed` false and `owner/name`
in `why`, and none may make a call. Check: that test; R28's searches.

R24. `test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal`,
`test_a_change_s_paths_leave_out_the_base_it_landed_on` and
`test_the_retrospective_counts_the_review_wait` become one test over one `_landed_after_review()`,
named `test_a_change_landed_after_review_is_dated_measured_and_counted`. It holds their three
groups of asserts, with `cmd_retro` last. Check: that test; R28's searches.

R25. `test_prose_with_no_pair_is_sent_as_it_is` takes no parameter and runs one child process given
every text:
- each text comes back unchanged;
- a difference, or the timeout, fails the test naming the text;
- the child is still a `subprocess.run` with `encoding="utf-8"`;
- the test stays `portable`.

Check: that test, in CI's Windows job as today; R28's searches.

R26. In `test_close_check_reads_each_named_check_on_the_pushed_head`, with the pull request
unreadable, `close --check` is asserted to exit 1, with `couldn't read pull request` in its first
refusal and no `pr_gate` in its report. This replaces `out.get("pr_gate") in (None, "waiting")`.
Close refuses at `_read_proposal()`, before `_say_pr_gate()` runs (`scripts/land_change.py`, the
refusal ahead of the report). Check: that test; R28's searches; M37.

**Across the change**

R27. The builder proves each mutation M1–M37 in the Design's table, in its own worktree. For each
one, it:
- makes the one break the row names in the production file;
- runs the named test, and sees it fail on its assertion (an `AssertionError` or a `pytest.fail`
  naming the rule), never on an import, collection or set-up error;
- restores the file's exact bytes, and confirms it with `git diff --quiet -- <file>`;
- writes a line in its report under the mutation's number: the break, the test id, and the
  assertion that failed.

It never uses a stash, and never commits a break. Nothing reruns these at the landing. Check: the
builder's report, one line per M number. This is a record, not a run: the person chose it (see
the questions).

R28. The change's `checks.md` has a section, `## The cut tests are gone and their cover stays`:
one `sh` block of plain searches, each joined to the next by `&&`, every command passing the
factory's read-only list (`read_only_command()` in `plugins/factory/scripts/landing.py`):
- A removed test, or a removed case whose text only its own row holds, is searched for as a fixed
  string and must be absent: `grep -cF '<text>' <file> | grep -qx 0`.
- A test that covers one is searched for by its `def` and must be present:
  `grep -qF 'def <name>(' <file>`.

The texts searched for are those in the Design's *What R28 searches*. A removed case whose text
comes back in a new table is left to the gate, and the Design says which. Check: that section,
through `/sdlc:ship`'s `accept`, and the factory's `precheck` and landing `accept`.

R29. No production code changes: the diff touches `tests/` alone, and the change's own folder.
The change's `checks.md` has a section, `## Only tests changed`, running
`git diff --quiet "$SDLC_BASE" -- . ':(exclude)tests' ':(exclude).sdlc/work/<this change's folder>'`.
It compares the change's base with the working tree, so it reads the tree before the commit as
well as after. Every helper another test file imports from `tests/test_pull_request.py`,
`tests/train_helpers.py`, `tests/train_driver.py` or `tests/factory_helpers.py` keeps its name and
behaviour. Check: that section, and `./check.sh`, which runs every file importing them.

## Design

**What this change is.** Each slow case either becomes a direct call to the function that decides
its answer, or is dropped because another case already reaches the same state. Nothing underneath
changes. Every function named already exists and can already be called directly:
- in `plugins/factory/scripts/train.py`: `addition_refusal()`, `marshal_check()`,
  `_fault_refusal()`, `order_refusal()`, `_loops()`, `_reusable_build()`, `reusable_gate()`,
  `bisect_for()`, `land_rest_for()`, `_train_build()`, `_run_plan()` and `_run_group()`;
- in `plugins/factory/scripts/factory.py`: `_base_command()`;
- in `scripts/land_change.py`: `_overlaps()`, `_one_line()`, `_required_line()` and
  `_waits_line()`;
- in `scripts/trackers/github.py`: `merge_requirements()`.

No helper layer or fixture is added. A new test builds its state with the helpers each file
already has (`_three()`, `_of_two()`, `_gated()`, `_repo()`, `_proposed()`, `fake`).

**Rules each replacement follows.**
- Every direct call that expects "refused", `None` or `False` sits beside a case that is accepted,
  found or `True`. Otherwise it could pass on a wrong input.
- Any stand-in a test needs for part of its run is set inside `monkeypatch.context()`. It is never
  taken back with `monkeypatch.undo()`, which would also undo the autouse fixtures (`_in_process`,
  `_editor_fails`, `as_the_person`). This matters most in R3, whose first half runs in process and
  whose second half runs real processes.
- The pure tables (`_overlaps()`, `_one_line()`, `_loops()`, the `merge_requirements()` lines) run
  no shebang fake. They are marked `portable`, as their files' other pure tests are.
- A table this change cuts from a cross of two lists is written as explicit rows (R16, R17, R20),
  so a dropped combination has text of its own to search for, or none, as the next section says.
- The build order follows the notes: R6 after R5, whose new checked-record assert R6 leans on.
  R13 and R10 lean on `tests/test_train_loop.py::test_train_run_stops_at_a_kept_change_and_resumes`,
  and the R1 cover leans on `test_a_plan_past_the_batch_limit_is_refused`. This change keeps both.
- `test_a_green_train_of_three_gates_once` is untouched, because it holds the train's git-call
  bounds.

**What goes, and what still covers it.**

| Removed | Still covered by | Lost |
|---|---|---|
| `test_with_land_auto_off_nothing_joins` | R1's table; `test_an_addition_with_a_signal_is_proposed_for_the_next_landing` (a `next` outcome through the loop) | — |
| `test_an_addition_whose_dependency_is_still_open_is_refused` | R1's table (refused and joined rows); `test_the_marshal_adds_a_change_that_became_ready` | — |
| `test_an_addition_past_the_batch_limit_is_refused` | R1's table; `test_a_plan_past_the_batch_limit_is_refused` (R2) | — |
| `test_autopilots_train_takes_no_addition` | R1's table; `test_autopilots_train_meets_the_marshals_checks` (autopilot's train through the loop) | — |
| 2nd half of `test_a_train_from_before_the_marshal_lands_as_before` | R1's table | — |
| `test_the_loop_runs_a_pairs_steps_in_one_group` | renamed per R3; `test_independent_faults_are_patched_together_and_gated_once` lands a pair in process; `tests/test_train_loop.py::test_train_run_starts_a_rounds_reviewers_together` starts a group for real | the only real `train --run` that lands a pair |
| 2nd half of `test_autopilots_train_meets_the_marshals_checks` | `tests/test_train_patch.py::test_autopilot_s_train_never_opens_a_round` (R4) | — |
| `before` side of `test_with_no_marshal_reply_the_train_lands_as_today` | 1st half of `test_a_train_from_before_the_marshal_lands_as_before` | — |
| `test_a_fault_naming_three_changes_falls_back` | `test_marshal_check_refuses_a_fault_past_the_pair`; `test_a_fault_quoting_a_line_not_in_the_red_still_bisects` (a fell-back `FAULT` bisects) | — |
| `shared` side of `test_a_fault_on_a_path_another_live_change_edits_still_bisects` | its row in `test_fault_evidence_is_a_whole_line_of_its_length` | — |
| `test_a_plan_that_breaks_a_dependency_is_refused` | `test_a_plan_that_adds_or_drops_a_change_is_refused` (R6); the checked-record outcome by R5; the loop's `marshal` field by `test_with_no_marshal_reply_the_train_lands_as_today` | — |
| `none`, `self` sides of `test_a_repeated_patcher_and_broken_pair_calls_the_marshal` | its `_loops()` calls | that the reading after them names `patch` with no call |
| `sensitive`, `changed-batch` of `test_a_fix_the_green_build_cant_cover_runs_it_in_full`; `test_no_reuse_without_a_valid_build_when`; `test_an_earlier_build_the_reuse_cant_take_runs_it_in_full` | `test_reusable_build_answers_each_earlier_build`; `build-when` and `moved-base` stay driven | that the loop then names `build` for each (held by `build-when` and `moved-base`) |
| `test_bisect_check_is_read_from_the_base_branch_alone` | `test_bisect_for_reads_bisect_check_from_the_base_branch_alone` | — |
| `test_bisect_remote_is_read_from_the_base_branch_alone` | the `bisect_remote` case of `tests/test_factory_gate.py::test_land_remote_is_read_from_the_base_branch_alone` | — |
| `test_a_check_on_merge_base_fails_as_stacked` | `test_failing_acceptance_checks_as_stacked_eject_only_that_change` (R10) | a check on `test ! -f`, which R10's check replaces |
| `leave it out` of `test_a_stacked_check_out_of_time_pauses_the_train` | `tests/test_train_loop.py::test_train_run_stops_at_a_kept_change_and_resumes` (a person's `--eject` at a review stop keeps the cause and lands the rest) | that an out-of-time reason, in particular, reaches the ejection row word for word |
| `test_a_remote_round_pass_is_reusable` | `test_a_remote_round_gate_taken_before_the_report_runs_land_rest` | — |
| `test_a_remote_tip_gate_covers_the_train_and_lands_gate_full` | `test_a_red_remote_tip_is_bisected_remotely` (its new tip, `Remote: land_remote`, gates `train`/`full`) | — |
| `other-digest` of `test_a_round_scope_gate_runs_check_without_its_remainder` | `test_land_rest_for_runs_only_on_the_rounds_own_digest` | — |
| `build-due`, `unvouched`, `newest-fails`, `other-command`, `pruned`, `no-worktree` of `test_reusable_gate_refuses` | rows of `test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict` | that the loop names `gate` after each |
| `test_a_kept_landing_change_ejects_only_its_change` | `test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh` (R13); `tests/test_train_loop.py::test_train_run_stops_at_a_kept_change_and_resumes` | a train of three with the middle one ejected |
| `test_a_train_of_one_runs_the_build_before_it_lands`; `test_no_build_runs_unless_a_change_calls_for_it` | `test_train_build_names_the_build_only_when_due`; `test_a_red_build_stops_the_train` (the loop runs a build step); `test_gate_build_runs_the_bases_build_and_records_it` (its record) | a green build's record inside a landed commit |
| `still` of `test_a_train_of_one_is_gated_at_its_tip` | `test_a_green_train_of_one_records_its_tip_gate` | — |
| nine cases of `test_a_fixup_under_the_work_folder_is_refused` | its three kept rows; `test_overlaps_holds_every_spelling_of_the_work_folder` | — |
| `deploy` fetched, `cleanup` not fetched of `test_a_changed_command_is_asked_again` | its two kept rows, which compare both commands in one place; `test_a_run_that_waits_approves_nothing_new` (a deploy changed and fetched) | — |
| two of the three cases of `test_a_path_can_t_hide_another_in_the_preview` | its one run, holding all three; `test_one_line_quotes_each_line_break` | — |
| `amended` of `test_a_diverged_branch_is_refused` | `reset`; `test_a_commit_close_didn_t_push_is_never_overwritten` (amends a waiting branch) | — |
| four "before" cases of `test_a_finish_stopped_at_any_step_runs_the_deploy_once`; `("_push_change", True)` of `test_a_rerun_resumes_from_any_stop` and of `test_a_fold_resumes_from_any_stop` | their twins, named in R20 | a write added later between two twins has no case until someone adds one |
| six rows of each `pr-check` table | `test_merge_requirements_read_into_each_pr_check_line` | — |
| the `numbers` row and two `base branch` rows of `test_pr_check_names_each_prerequisite_unmet` | the merged `tracker` row; `test_only_a_base_that_is_behind_is_marked_behind` (R22) | — |
| `test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal`, `test_a_change_s_paths_leave_out_the_base_it_landed_on`, `test_the_retrospective_counts_the_review_wait` | `test_a_change_landed_after_review_is_dated_measured_and_counted` (R24) | — |

**What R28 searches.** Every search is fixed-string (`-F`), so a `(` or a `[` in the text is
literal, and every text is single-quoted, so no `$` or `\` is read by the shell. Before this change
each text below is found exactly once in its file, and nowhere else in `tests/`.

*Absent, each as `grep -cF '<text>' <file> | grep -qx 0`:*
- Each removed test in the table, by `def <name>(`, in its own file.
- `test_a_kept_landing_change_ejects_only_its_change` anywhere in `tests/test_train_gate.py`, the
  two docstrings included (R13).
- `test_the_loop_runs_a_pairs_steps_in_one_group` in `tests/test_train_marshal.py` and in
  `tests/in_process.py` (R3).
- `tests/test_train_marshal.py`:
  - `before-604` (R1's 2nd half of the pre-marshal test);
  - `("none", "before")` (R4);
  - `"no call on a kept line"` (R4; present in `tests/test_train_patch.py` instead);
  - `("shared", "own")` (R5);
  - `"self": ([` (R7).
- `tests/test_train_gate.py`:
  - `("docs/bb.md", ["docs/"], "same")` and `("docs/bb.md", None, "batch")` (R8);
  - `"leave it out"` (R10);
  - `"other-digest"` (R11);
  - `"code-move", "build-due", "unvouched"` (R12, the old list's opening);
  - `ids=["still", "rebased"]` (R14).
- `tests/test_pull_request.py`:
  - `@pytest.mark.parametrize("reverted", [False, True])` (R16);
  - `@pytest.mark.parametrize("fetched", [False, True])` (R17);
  - `@pytest.mark.parametrize("sep", [` (R18);
  - `["amended", "rebased", "reset", "merged"]` (R19);
  - `@pytest.mark.parametrize("before", [True, False])`, `("_step_shape", True)`,
    `("_step_archive", True)`, `("_step_record_landing", True)`, `("_note_deploying", True)` and
    `("_push_change", True)` (R20);
  - `("numbers", lambda r` and `("base branch", lambda` (R22);
  - `@pytest.mark.parametrize("repo", [` (R23);
  - `def test_prose_with_no_pair_is_sent_as_it_is(text)` (R25);
  - `in (None, "waiting")` (R26).

*Present, each as `grep -qF '<text>' <file>`:*
- `def <name>(` for every test the table's middle column names, and for every new test R1–R24
  names, each in its file.
- `test_a_pairs_build_group_starts_both_builders_together` in `tests/in_process.py`.
- `"no call on a kept line"` in `tests/test_train_patch.py`.
- `test_train_run_stops_at_a_kept_change_and_resumes` in `tests/test_train_gate.py`.

*Left to the gate, because the removed case's text returns elsewhere:*
- The nine fixup combinations (R16): their paths are rows of the `_overlaps()` table.
- The two changed-command combinations (R17): their commands recur in the rows kept.
- The six rows of each `pr-check` table (R21): their `land` values are the new table's rows.
- R2's `ADD: 003` and R15's fixture: they are additions, and their tests show them.

The shape of the section:

```sh
grep -cF 'def test_with_land_auto_off_nothing_joins(' tests/test_train_marshal.py | grep -qx 0 &&
grep -cF '("shared", "own")' tests/test_train_marshal.py | grep -qx 0 &&
grep -qF 'def test_addition_refusal_answers_each_kind_of_addition(' tests/test_train_marshal.py &&
grep -qF '"no call on a kept line"' tests/test_train_patch.py
```

**The mutations R27 proves.** Each row takes one rule out of the production code, and the named
test must then fail on its assertion. The builder makes each break in its worktree, against the
code as it stands there, and puts the file's exact bytes back before the next.

| M | Function | Rule taken out | Test that must fail |
|---|---|---|---|
| 1 | `_no_additions()` | the autopilot return | R1's |
| 2 | `_no_additions()` | the `ready_at_begin` return | R1's |
| 3 | `addition_refusal()` | the `depends_on` loop's refusal | R1's |
| 4 | `addition_refusal()` | `len(kept) >= limit` | R1's |
| 5 | `addition_refusal()` | the `excluded`/`signals` return | R1's |
| 6 | `marshal_check()` | `len(ruling["changes"]) > PAIRED_FAULTS` | R5's new test |
| 7 | `marshal_check()` | `found in named` | R5's new test |
| 8 | `_fault_refusal()` | the path-only-it-edits refusal | `test_fault_evidence_is_a_whole_line_of_its_length` |
| 9 | `order_refusal()` | the `depends_on` loop | `test_a_plan_that_adds_or_drops_a_change_is_refused` |
| 10 | `_loops()` | `row["after"] == row["hit"]` | `test_a_repeated_patcher_and_broken_pair_calls_the_marshal` |
| 11 | `_loops()` | the earlier-pair `any(...)` (always true) | the same |
| 12 | `_reusable_build()` | the `risk_paths()` test | R8's table |
| 13 | `_reusable_build()` | the second `_stack_matches()`, on the earlier build's commit | R8's table (`changed-batch`) and `moved-base` |
| 14 | `_reusable_build()` | `when` in the first guard | R8's table |
| 15 | `_reusable_build()` | the `re.error` return | R8's table |
| 16 | `_reusable_build()` | `vouched()` | R8's table |
| 17 | `_reusable_build()` | `verdict != "PASS"` | R8's table |
| 18 | `_reusable_build()` | `command != command` | R8's table |
| 19 | `_reusable_build()` | `i in reused` | R8's table |
| 20 | `bisect_for()` | `bisect_check` read from the change's checkout, not the base branch | R9's new test |
| 21 | the landing gate's `bisect_remote` read | from the change's checkout | R9's parametrised case |
| 22 | `land_rest_for()` | the digest comparison | R11's new test |
| 23–28 | `reusable_gate()` / `_matching_attempt()` | `build_due()`; `vouched()`; `verdict != "PASS"`; `command not in commands`; a tree git no longer holds; no `worktree` | R12's rows |
| 29 | `_train_build()` | the no-build return | R14's new test |
| 30 | `_train_build()` | the `build_due()` return | R14's new test |
| 31 | `_overlaps()` | `casefold()` | R16's new test |
| 32 | `_overlaps()` | `other.startswith(one)` | R16's new test (`.SDLC`) |
| 33 | `_overlaps()` | the trailing `/` | R16's new test (`.sdlc/workshop/x`) |
| 34 | `_one_line()` | `isprintable()` | R18's new test |
| 35 | `_required_line()` | `not read["whole"]` | R21's new test |
| 36 | `_waits_line()` | `read["reviews"] > 0` | R21's new test |
| 37 | `_read_proposal()` | its refusal when the pull request can't be read | `test_close_check_reads_each_named_check_on_the_pushed_head` |

**R29 and the read-only list.** `read_only_command()` refuses a `$` outside single quotes, so
`## Only tests changed` is off the list. REFERENCE.md keeps such a check the person's to run, never
sent back to the builder. So the precheck holds the whole of `checks.md`, R28's section included,
and records it held. Both sections then first run at the landing's `accept`, which the person's
yes covers, or at `/sdlc:ship` for a build by hand. `git diff "$SDLC_BASE"` reads tracked files
alone, so an untracked new file outside `tests/` is seen only once it is committed. This change
adds no file outside its folder.

**Change 814, built now.** Its spec moves `patch_round._unmade_named()` and a check in
`train._train_reading()` into a new `round_edits.py`, and keeps `train._round_diffs()` where it is.
None of the functions this change names moves. 814's tests edit `tests/test_train_patch.py`, which
R4 also edits, so a text conflict is possible there, but no semantic one. Whichever lands second
re-stacks onto the other.

**Boundaries.**
- *Always:*
  - every rule a removed test held stays held, by the test this spec names for it;
  - the builder shows each replacement failing without its rule, in its worktree, the file's bytes
    restored, and records it by its M number (R27).
- *Ask first:* about any cut not in the table above, and about any assert a replacement can't keep.
  The builder raises these as a question and never drops them quietly.
- *Never:*
  - no production code change;
  - no mutation committed, and no stash;
  - no new helper layer or fixture;
  - no copying of a ready-made repo between tests (2027-01-01-13);
  - no edit to `test_a_green_train_of_three_gates_once`;
  - no edit to a committed retrospective report, though `.sdlc/retros/2027-01-01.md` names the
    renamed test.

## Contracts touched

- **Tests load the scripts by path, and the in-process boundary set is named** (`AGENTS.md`,
  *Modules loaded by path*; `tests/in_process.py`). R3 keeps the one pair test in
  `REAL_PROCESS_TESTS` under its new name, and `test_the_boundary_set_is_named` holds the marker
  and the list to each other. Its in-process first half is turned on in a `monkeypatch.context()`
  and off before the real `_run_group()` call, so the part that proves the process boundary still
  runs real children.
- **The scripts run on Windows** (*Invariants the tests enforce*). R25's one child is still a
  `subprocess.run` naming `encoding="utf-8"`, never `shell=True`, and the test stays `portable`.
  The new pure tables are `portable`, so CI's Windows job runs more of this area than before, and
  none of them leans on a shebang fake.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). The new rows use the
  files' own neutral data (`001-aa`, `002-bb`, `.sdlc/workshop/x`). R15's leak test keeps its split
  `LEAK` line.
- ***Closing*, *Landing through a pull request*, *The factory*.** The removed tests hold these
  rules, and this is where a cut could lose one. The design stays inside them:
  - Every removal is named, with what covers it (the table, searched by R28).
  - Each direct call has its accepted case.
  - The builder shows each replacement failing without its rule (R27).
  - The cases left out of R20 are only those where nothing is written between two stops,
    confirmed against `closing._run_close_steps()`: issues are told and notes removed after
    `record landing`, so that pair stays.
  - R19 keeps `rebased`, the only rewritten branch on the path that force-pushes.
- **A factory build's acceptance checks and the read-only list** (REFERENCE.md, the acceptance
  checks; `plugins/factory/README.md`). R28's section is plain `grep` joined by `&&` and `|`, which
  the list passes. R29's section names `"$SDLC_BASE"`, which the list refuses. So the precheck
  holds both, and they run at the landing, as the Design says. No rule of the list changes.
- **`[review] sensitive`** is read from the base branch and names no test file, so this change's
  review depth comes from its diff under `tests/` alone. No invariant changes. None needs to.

## Alternatives rejected

- **Cut the driven tests and add nothing.** That saves the most, but loses the rules: the survey's
  second reader found at least the `other-digest` case and the re-stacked tip held nowhere else.
  Each cut here keeps its rule by a direct call, or names what covers it.
- **The subtraction: make a landing cheaper underneath.** The drive's cost is the git calls and
  steps a real landing needs, at 3.5 to 4 s a change. Cutting them is a production change to
  `train.py` and `landing.py`, both sensitive, for a test-time gain. The intent rules out
  production changes. Removing repeated drives costs nothing underneath.
- **A shared fixture or helper layer for direct calls.** The intent rules it out, and each file's
  helpers already build what a call needs. A new layer would be one more thing the dozen importers
  of `test_pull_request` could trip on.
- **A `checks.md` section that reruns the mutations.** This was the first draft's R27, and it
  would always fail:
  - A factory run commits nothing before its acceptance checks first run, so a copy taken with
    `git archive HEAD` lacks the new tests.
  - `uv`, `mktemp` and loops are off the read-only list, so the factory would hold it anyway.
  - A landing that reran 37 mutations would pay, at every move, for a claim only a deliberate
    revert can break.

  The builder proves each once, and its report records it.
- **A mutation tool (`mutmut` and the like).** It needs a new dev dependency, it runs over whole
  modules for far longer, and it names no rule. The 37 hand-picked mutations are each one rule a
  replacement claims.
- **`pytest --collect-only` for R28.** It needs `uv` and the dev environment, which the read-only
  list refuses. Fixed-string searches say the same for every removal with text of its own, and the
  gate covers the rest.
- **`git diff <base>...HEAD` for R29.** It is empty before the commit, so the precheck and the
  builder's own run would read nothing. `git diff "$SDLC_BASE"` also reads the working tree.
- **Leave the 53.8 s pair test as it is.** About 35 s rest on it. The in-process pair landing and
  the real loop's group start already cover what its landing adds. The person settled it: it stops
  once the two builders meet (R3).
- **Turn `moved-base` into a table row too.** That would save about 8 s, but leave the one
  end-to-end case of a tip put back, patched and re-stacked on a base that moved to a table alone.
  The person settled it: it stays driven (R8).
- **Drop the `rebased` case of `test_a_train_of_one_is_gated_at_its_tip` as well.** The notes fold
  the whole test into `test_a_green_train_of_one_records_its_tip_gate`. But that test checks
  neither a change brought onto a moved base nor `stacked == pre`, so `rebased` stays. It costs
  about 5 s.
- **Drop `rebased` from the diverged-branch table.** Never. It also moves the base, so it is the
  only rewritten branch tested on the path that force-pushes.
- **Copy a ready-made repo or proposed change between tests.** That is the file's largest saving,
  but it needs new machinery, and it is 2027-01-01-13, which waits on this.

## Verification

- `./check.sh` is green: ruff, the format check, pytest with every moved and new test, and both
  validates.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train_marshal.py
  tests/test_train_gate.py tests/test_pull_request.py tests/test_train_patch.py
  tests/test_factory_gate.py tests/test_train_loop.py
  tests/test_land.py::test_the_boundary_set_is_named` passes, with no skip left in
  `test_a_finish_stopped_at_any_step_runs_the_deploy_once` (R20 writes its rows explicitly).
- `uv run --group dev pytest -q -m portable tests/test_pull_request.py tests/test_train_marshal.py
  tests/test_train_gate.py` passes. CI's Windows job runs the same marks.
- `checks.md`'s two sections pass through `/sdlc:ship`'s `accept`, or the landing's. In healthy
  output, `## The cut tests are gone and their cover stays` exits 0 (every removed text absent,
  every cover present), and `## Only tests changed` exits 0 (no path outside `tests/` and the
  folder differs from `"$SDLC_BASE"`).
- The builder's report holds a line for each of M1–M37: the break, the test id, and the assertion
  it failed on. The review reads it, with `git diff "$SDLC_BASE" -- scripts plugins` empty.
- *The person's, not a requirement:* the saving. Test times vary with the machine's load, so the
  saving is read as worker seconds, never as the clock, and never asserted by a test. Rebuild the
  suite record on an otherwise idle machine (`uv run --group dev python tests/suite_tally.py
  build`), then read `uv run --quiet --script .sdlc/suite-cost.py times`. Against the run at
  ce538709 (759, 480 and 455 worker seconds), the three files should show about 433 fewer between
  them, less the roughly 13 s that `moved-base` and `rebased` keep driven. A second build read the
  same way shows how much is noise. On about 17 workers that is some 25 s of clock at best.

