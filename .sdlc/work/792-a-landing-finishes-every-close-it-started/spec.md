---
id: 792
slug: a-landing-finishes-every-close-it-started
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 792 — A landing finishes every close it started, and the issue says the change landed · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

**A train finishes the closes it started (bug 2026-12-31-53)**

1. **R1.** Take a train reading where a member is at `landed` (`run_records.member_state()`) and its worktree still stands (`_change_checkouts()` names it). Where the base branch's first-parent line still holds that member's `Close <branch>` commit, as `status` reads it (`close_on_trunk()`), the reading names the step `finish` for that member before any other step: before step 0's `wait` on a proposed change, and before `done`; with two such members, it names the first in the train's order. Where the base branch no longer holds it, the reading (`_unfinished()`) and `land <NNN> --close` (`_finish_landed()`) both refuse, naming the change and that the base branch no longer holds its `Close` commit, and nothing is merged or closed again. Tests in `tests/test_train.py` fail if the reading names `done`, `wait`, `close` or any step on another change first, and, on a base branch moved back by hand past the `Close`, if either one runs `sdlc.py close` (changed by D2)
2. **R2.** The `finish` step is `land <NNN> --close`, run from the main checkout (`RUN_STEPS`). For a member at `landed`, it reads `sdlc.py close <NNN> --check`, then runs `sdlc.py close <NNN>`. It passes `--approved` only as `_approved()` allows, and never `--way direct`. On a direct or pull-request landing the finish pushes nothing. On a local landing it pushes the base branch only through close's own `push` step, which the stopped run never reached. Three tests cover it, one per way of landing. Each makes one step after the push fail once (`gh issue create`, the register step and the worktree's removal), runs the landing again and checks:
   - the change's held entries are filed;
   - its issue is archived;
   - its worktree and branch are gone;
   - its `PROPOSALS` entry is gone;
   - the next change then closes;
   - the remote's base branch got exactly one push of the change's `Close`.

   The tests: `tests/test_land_direct_train.py` (direct), `tests/test_land_pr.py` (through a pull request) and `tests/test_train_loop.py` (local).
3. **R3.** The finish runs on the landing's yes and asks for nothing more. If its `--check` names another deploy or cleanup than the train's `close_plans`, it stops and names both, with close not run. A test fails if close runs.
4. **R4.** A finish that fails stops the loop: its `--check` won't read or refuses, or close exits non-zero. The stop's `reason` says four things:
   - which change;
   - that it has landed on the base branch;
   - what is left: close's `skipped` steps;
   - close's own refusal.

   Its `way_on` says that rerunning `/sdlc-factory:land` finishes it, or `/sdlc:close <NNN>` does. The finish writes nothing in the change's worktree (close refuses a worktree that isn't clean), and puts back or ejects nothing. A test fails on any of these.
5. **R5.** Run the landing that stopped, then a finish that fails again, then one that succeeds. Across the three runs, each register entry is created once, each issue comment is posted once, and the change's issue is closed at most once. A test reads the fake `gh`'s calls (`tests/test_land_direct_train.py`) and fails on any second one.
6. **R6.** `train --stop` leaves a member at `landed` whose worktree stands just as it is. It is never put back, and is named in the output's `left_unfinished` with `/sdlc:close <NNN>`. A test in `tests/test_train.py` fails if `--stop` touches its branch or leaves it unnamed.
7. **R7.** The train's state gains no key. A state written before this change (a member at `landed` with 780's `fixes_unknown`, a `direct` mark, a `proposed` record) reads and resumes as before. The existing tests in `tests/test_land_pr.py` and `tests/test_land_direct_train.py` stay green, and a test of an old state with a landed, unfinished member fails if it isn't finished.

**`status` names the unfinished close**

8. **R8.** `sdlc.py status` reads one fact: whether the base branch's first-parent line holds `Close <branch>` (`put_back()`'s reading, made one shared helper).
   - **Landing section.** A shipped change with its worktree still standing and its `Close <branch>` on that line is listed with `landed on <base>, its close unfinished: /sdlc:close <NNN> finishes it`. That wording replaces `proposal_said()`'s words or the plain `/sdlc:close <NNN>`, with no train under way or with one. Its `ready` record in `--json` carries `unfinished: true`.
   - **Train section.** Such a member's line says `landed, its close unfinished`.

   A test in `tests/test_status.py` covers each way of landing, with and without a train's state, and fails on either line.

**The issue says the change landed (bug 2026-12-31-54)**

9. **R9.** A shipped change's `archive()` takes a closed (or `landed`) issue as archived by an earlier run only when all of these hold:
   - `_holds()` holds;
   - the issue's text, above any part someone filed (`_kept()`), matches the rendered body (`told`'s comparison, now made for every reason);
   - the labels it manages (`_managed()`) are exactly `_wanted(change)`.

   Otherwise it writes the body, reconciles the labels and links (`_reconcile()`), posts only the overflow comments it lacks, closes nothing already closed, and reads the issue back. In `tests/test_archive.py`, a closed issue still holding its opening text and `stage: plan` ends with the landed body and with `stage: shipped`, `tier:` and `impact:` labels. No `issue close` or `issue comment` call may be made. The test fails otherwise. A second test in `tests/test_direct_landing.py` does the same on a direct landing, whose push the fake `gh` reads as closing the issue.
10. **R10.** A closed issue that already holds the landed text and labels gets no `issue edit`, `issue close` or `issue comment`. `test_an_issue_already_closed_reads_as_archived` stays green unchanged.
11. **R11.** A dropped change's issue and an issue someone filed keep their rules:
    - **Dropped change:** the label comparison never applies, and its calls are those of today's tests (`test_a_dropped_change_*`, the seed's give-back).
    - **Issue someone filed:** only the text above their part is compared, and their part and title are never rewritten.

    A test with a closed issue someone filed fails if their part changes.
12. **R12.** The tracker's interface is unchanged: `archive(change)` takes the same dict and returns `(url, why)`. `tests/test_archive.py`'s `command` tracker cases stay green.

**The unread bug's note is kept by close (2026-12-31-50)**

13. **R13.** The `_save()` that records a change's `Close` keeps close's `fixes_unknown` (`{ids, why}`) in the change's `PROPOSALS` entry, on both the proposal (`close`) and a direct landing (`direct`). It stays until `_forget_proposal()`. Every later close report on that change carries it, `--check`'s included, unless that run worked it out itself:
    - the wait;
    - the refresh;
    - the finish;
    - a refusal.

    Tests in `tests/test_land_pr.py`:
    - one that proposes, then deletes the train's state before the next step (a killed run);
    - one where close proposes and exits non-zero.

    In each, the finishing run's JSON must name the bug's `ids` and `why`; the test fails otherwise.
14. **R14.** A close run on a change whose `Close` is already made names that commit's unknown bugs. The `Close` is found in one of three places:
    - the entry's `direct` or `close`;
    - for a local landing, the base branch's `Close <branch>`.

    Each bug whose `Sdlc-Fixes:` line there says `reported=unknown` goes in `fixes_unknown`, but only while the register is on GitHub issues, as today. Its `why` is the entry's kept one where there is one, else a fixed sentence saying the `Close` commit records it as unknown. A test of a local landing, rerun after a stop past its `Close` commit, fails if `fixes_unknown` is missing. So does a test of an entry written before this change, with no `fixes_unknown` key.

**Docs**

15. **R15.** `checks.md`, section `## The docs say a landing finishes its closes`: an `sh` block that exits 0 only under three conditions.
    - `plugins/factory/README.md` names the `finish` step, and no longer says the note is "kept in the train's state from the proposal".
    - `plugins/factory/skills/land/resume.md` names `finish` under *Where the loop stops*.
    - `docs/REFERENCE.md`'s *Trackers* says archive writes the landed text and labels to an issue GitHub already closed.

## Design

**Close's own record says what is unfinished.** A close that stops after its `Close` reached the base branch leaves two things behind. One is its worktree, which `ready_to_close()` already treats as the signal ("the worktree is the signal"). The other, on a direct or pull-request landing, is its `PROPOSALS` entry, which only `_step_delete_branch()` forgets. Rerunning `sdlc.py close <NNN>` already resumes from either:
- `_resume_direct()` → `_finish_direct()` for a `direct` entry;
- `_finish()` for a `merged` one;
- `_close_here()` for a local landing, whose merge is a no-op once merged.

None of these pushes again: `_finish_direct()` and `_finish()` set `c.plan` off, and a local close's `push` step comes after `delete branch`. So the fix is for the train to call close again, not to copy close's steps.

**Where the train goes wrong today.** `_direct_closed()`, `_pr_waiting()` and `_close_here()` in `landing.py` all record a member `landed` (`finished()`, or `mine["landed"] = tip`) once `closed_on_base()` finds its `Close` on the local base branch, whatever close's exit was. That part stays: the next change's rebase and `expected` tip depend on it. Then `_train_reading()` computes `live` without landed members, so it never looks back.

**The reading (`train.py`).** At the very start of `_train_reading()`, before step 0, a new step looks at each member in order whose `member_state()` is `landed` and whose name `_change_checkouts()` (the `trees` the reading already holds) lists. For the first one it returns `done("finish", name)`. `RUN_STEPS["finish"]` is `("land", "{change}", "--close")`, so the loop runs it from the main checkout and its existing collectors apply, all keyed on `--close`:
- `released`;
- `fixes_unknown`;
- `deploys`;
- `_deploy_stop()`.

A failure goes down the loop's existing refusal path (`out["refusals"]`, `out["way_on"]`), so the loop stops. `_train_stop()` adds the same members to `left_unfinished`, as it already lists `left_direct`.

**The step (`landing.py`).** `_land_close_step()` checks first for a member at `landed` with its worktree standing, before `_pr_first()` and `_close_guards()`, neither of which a landed change may pass. Such a member goes to a new `_finish_landed(root, main, folder, state)`:
1. `_close_check()`. If it won't read or it refuses, stop.
2. `_approved(state, name, shown)`. If it gives a reason why not, stop.
3. `factory._sdlc(["close", num, *flags], main)`.
4. Emit close's JSON with `change`, and close's exit code. If close failed, the refusal is reworded as R4 says, with `skipped` as what is left.

It writes nothing in the worktree: no `_record_land()` and no `_amend_record()`, which `_close_here()` would do on a failure that hadn't landed. It doesn't run `finished()` again and doesn't report `released`, both of which the run that landed the change already did. A finish whose close moves the local base (`_step_take_direct()` or `_step_take_base()` fast-forwarding to a remote that moved since) leaves `expected` behind. The next change's `_close_guards()` then reads that as a move, as it would any other.

**Status (`sdlc.py`).** `put_back()`'s first git read becomes a helper, `close_on_trunk(home, branch, trunk)`, which both `put_back()` and `status`'s loop over `a["ready"]` call. A shipped record whose `Close` is on the line gets `unfinished: true`, and `_close_line()` puts R8's words first, before `proposal_said()`'s. `train_of()` passes the same fact to each member it lists with a standing worktree, and `_train_lines()` words it. That costs one `git log --grep` per shipped change with a standing worktree, which `put_back()` already pays.

**The archive (`trackers/github.py`).** In `archive()`, `told` compares the text above `_kept()` with the rendered body for every reason, not only `not planned`. A new `_labels_held(issue, change)` is true when `(have & _managed(change)) == _wanted(change)` and is only consulted for a shipped change. The shortcut becomes `_holds(...) and (shut or land) and told and (dropped or labels held)`. Everything past it is the existing path:
- the body edit;
- `_reconcile()`, whose label refusal never stops an archive;
- `_fill_and_close()`, which skips posted comments by header and closes nothing when `shut`;
- the read-back.

A label GitHub won't set makes each rerun take the edit path again. That is the same text and labels sent again, and no comment is posted twice.

**The note (`closing.py`, `land_change.py`).** `_land_direct()` saves `fixes_unknown` with the `Close` it records, and so does the proposal's `_save()` in `_make_proposal()`: the value `fix_trailers()` put in `c.report` while `_pr_commit()` built the commit. A new `closing.unknown_fixes(c, close_sha)` reads the commit's `Sdlc-Fixes:` lines with `metrics.parse_trailers()` and keeps the ids that say `reported=unknown`. `fix_fields()` writes `unknown` there only for an entry it never found. The reader runs only where `register_of()` is `register_github`, and takes its `why` from `c.entry`. It is called in three places:
- `_close_pr()`, once `_read_proposal()` has set `c.entry`;
- for a reuse of an earlier commit, once `_pr_commit()` returns early;
- `_close_here()`, once `_close_refusals()` has found `c.landed`, with the `Close` sha found as `close_on_trunk()` finds it.

It only fills `report["fixes_unknown"]` when that key is empty. 780's train-side copy in `_pr_propose()` and `_pr_waiting()` is still read, for states written before this change.

**Edge cases.**
- A delete-branch failure leaves a branch and no worktree. Close can't resume that today (`_close_target()` needs a worktree), so the train doesn't try either: see the questions.
- A finish on a change autopilot's train landed works the same way. Autopilot never lands directly, so its members carry no `direct` record.

## Contracts touched

- **A change's folder: how it is archived and removed** (`.sdlc/SDLC.md`, *Always Tier 2*). This is why the change is Tier 2. The design changes when a closed issue counts as archived. It doesn't change when a folder or worktree is removed: close still removes nothing before the archive reads back.
- **Every git step refuses rather than forces, and a rerun resumes** (`cmd_close()`). The finish *is* a rerun of close. It adds no git step, and passes no flag but `--approved`.
- **Confirm before writing; the WAIT's yes** (AGENTS.md, skills). The landing's one yes covered closing each change with the deploy and cleanup it named (`close_plans`). The finish goes through `_approved()`, which refuses another deploy or cleanup. Close's own `_finish_direct()` and `_finish()` check the same against the entry's `approved`. No WAIT is added, moved or reworded.
- **Only the named steps push** (`test_only_the_named_steps_push`). The factory pushes nothing. The finish's pushes are close's own, unforced. A direct or pull-request finish pushes nothing (R2).
- **The tracker never reads `.sdlc/`; core renders the issue.** `archive()` compares what `_change_issue()` already fetched (body, labels) with the `change` dict core handed it. Its interface is unchanged (R12).
- **`factory.py` never imports `sdlc.py`.** The finish reads close only through `factory._sdlc()` JSON, as `_pr_waiting()` does.
- **The lifecycle tables** (`run_records.py`). No state or transition is added. A member stays `landed`. `unfinished` is a reading of close's record and not a member state, so `MEMBER_LIFECYCLE` and `PROPOSAL_LIFECYCLE` stand.
- **Writes before a WAIT / writes with no WAIT** (`tests/test_modules.py`'s lists). The `PROPOSALS` key is written inside an existing `_save()`, in a close that runs after its yes. Nothing joins either list.
- **`[review] sensitive`.** `scripts/closing.py`, `scripts/land_change.py`, `scripts/trackers/`, `plugins/factory/scripts/landing.py` and `train.py` are all on the list, so ship gives this change the deep review.
- **REVIEW.md's *Closing that can lose a change*.**
  - "A rerun that posts a comment twice": R5 and R10 pin it.
  - "An issue touched without matching number, label and marker": the archive still finds the issue only through `_change_issue()`.
- **REVIEW.md's *A state an off-path end leaves that no step clears*.** This is that failure class: the new reading is the step that clears it, on all three ways (R2).
- **`tests/test_modules.py`'s placements.** `close_on_trunk()` (sdlc.py), `unknown_fixes()` (closing.py), `_finish_landed()` (landing.py) and `_labels_held()` (the tracker) get rows where that test says each function lives.

No invariant has to change.

## Alternatives rejected

- **Record `landed` only once close exits 0.** This is the subtraction: take away the shortcut that marks `landed` from the base alone. It would leave the half-closed change `live`. The next reading would hand it to `_direct_close()` or `_pr_propose()` as if it hadn't landed, which `--way direct` refuses or a second proposal confuses. The next change's rebase also needs `expected` moved onto the `Close` that is already on the base. And states written before this change would still hold the old `landed` marks, so nothing would read them.
- **An `unfinished` list in the train's state.** The intent rules it out: a second record that can disagree with close's own. The worktree and the `PROPOSALS` entry are what close itself resumes from.
- **Land the rest, and name the unfinished one at the end.** The Outcome says the train finishes it *before* taking the next change. The failure that stopped it (GitHub refusing a call) most likely refuses the next change's register step too. The two changes' entries and issues would then be half-written together.
- **A new `land --finish` command.** The loop's collectors (`released`, `fixes_unknown`, `deploy`, `_deploy_stop()`) and the main-checkout cwd are all keyed on `--close`, and a landed member can't pass `--close`'s guards. A branch inside `--close` is smaller.
- **Archive: compare labels alone, or text alone.** Labels alone can't tell whether the artifacts are in the text. Text alone misses an issue whose body a sync already wrote while its `stage:` label lagged. Both are what close writes, and both come in the view it already fetched.
- **Archive: drop the shortcut and always rewrite** (the subtraction). That's simpler, but every rerun would then edit the issue, and GitHub shows each edit in the issue's history. `test_an_issue_already_closed_reads_as_archived` pins that a rerun touches nothing.
- **The note: the train's state alone (780 as it is).** It loses the note in the window between close's proposal and the train's write, and on a proposal that exits non-zero.
- **The note: work it out again at the finish.** By then the register may have moved, or retired the entry. The answer could then differ from the `Sdlc-Fixes:` line already committed, which is what the person needs told.
- **The note: the `Close` commit's trailers alone.** They say which bugs, but not why: GitHub unread versus holding no entry. The entry keeps the why. The trailers cover a local landing and an entry from another machine (`cmd_checkout()`).
- **Repair the issues already closed with the old text.** Left to the person (see the questions). This change only fixes future closes.

## Verification

Unattended, the gate and the targeted tests:

    ./check.sh
    uv run --group dev pytest -q tests/test_archive.py tests/test_direct_landing.py tests/test_land_pr.py tests/test_land_direct_train.py tests/test_train.py tests/test_train_loop.py tests/test_status.py tests/test_register_github.py tests/test_modules.py
    uv run --script scripts/sdlc.py vet --strict

Healthy: `check.sh` ends green with no test collected as zero. The targeted run passes, with R1–R14's new tests among those collected. `vet --strict` reports nothing. The change's `checks.md` section (R15) runs through `factory.py accept` and exits 0.

The person's, outside the requirements:
- **The landing gate.** `./check.sh --remote` (this repo's `land_remote`) or a pull request's `linux` and `windows` checks spend runner minutes (*Checks only a person runs*).
- **The skills' cases** (`sdlc.py run-cases`). A paid run, and only if the person wants it: R15's doc sentences alone don't call for it.
- **The bugs' "How to see it", on GitHub.**
  - Bug 54: land a real change directly, then read its issue's labels and the first table in its text. They should say `stage: shipped` and carry its impact and spec.
  - Bug 53: in a direct train of two, `gh` refusing once can't be reproduced unattended against real GitHub. The fake `gh` tests stand in for it. A person who meets it should see `/sdlc-factory:land` finish the first change before it takes the second.

## Boundaries

- **Always:** finish a landed change's close before the train takes another step. Do it on the landing's yes, through close's own rerun, with `--approved` only as `_approved()` allows. Stop with the change named, what is left, and that a rerun finishes it.
- **Ask first:** a deploy or cleanup other than the ones the yes named stops for `/sdlc:close <NNN>`, which asks. Repairing issues already closed with the old text is the person's call.
- **Never:**
  - push, force or rebase in the finish;
  - write in a landed change's worktree;
  - put back or eject a landed change;
  - add a member state or a train-state key;
  - change the tracker interface, a dropped change's issue rules, or an issue someone filed (beyond today's rules);
  - make a closed issue's archive post a comment it already holds.

