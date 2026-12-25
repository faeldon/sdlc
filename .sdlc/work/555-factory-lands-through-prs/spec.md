---
id: 555
slug: factory-lands-through-prs
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 555 — The factory lands through pull requests · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

What this design takes as given, each checked in the code:

- Close already does the whole pull-request round in `scripts/closing.py`. `_close_pr()` proposes, waits and finishes. It refuses what it can't do (`_tracker_refusals()`, `_proposal_refusals()`). Its `--check` reads everything and writes nothing (`_check_pr()`), and reports `state`, `asks`, `question`, `approves` and the deploy and cleanup plans it would run. Its record (`PROPOSALS`) makes every rerun safe.
- `sdlc.py pr-check` (`cmd_pr_check()`) already lists what a repo needs to land this way, and reads the remote and GitHub without changing either. That includes whether the local base branch is where the remote's is (`_base_line()`).
- Close proposes into the base branch on the remote's tip (`_rebased()` onto `c.tip`), never onto another pull request's branch.
- Close fast-forwards the local base branch to the remote's only in `_propose()` and `_finish()`.
- `sdlc.py`'s `_train_lines()` maps every member state but `live` through a dict of two keys, `landed` and `ejected`.

The tests below that name `tests/test_land_pr.py` are a new file. It drives a bare remote and the fake `gh` that `tests/test_pull_request.py` already builds (`fake`, `_merge()`), so it stays offline.

R1. `pr_mode_refusal()` and `PR_MODE` are gone from `plugins/factory/scripts/`, and so are their six calls: `land-check`, `land`, `land --close`, `train --begin`, and autopilot's `preview()` and `begin_refusals()`. `tests/test_land.py`'s assertion on `pr_mode_refusal()` goes with them. Check: `checks.md`, *The pull-request refusal is retired*. It greps for both names in `plugins/factory/` and finds none.

R2. Where the base branch's committed config says `[git] land = "pr"`, `land-check` and `train --begin` run `sdlc.py pr-check` before anything else and refuse while any prerequisite is `unmet` or `unknown`. Each refusal names the prerequisite and pr-check's way on. `land-check` writes nothing still, and asks no question. Autopilot's `--preview` and `--begin` refuse the same way. Check: `tests/test_land_pr.py::test_an_unmet_prerequisite_refuses_before_the_question`. With rebase merging off in the fake, and then with the local base behind the remote's, `land-check` and `train --begin` each refuse naming it. With every prerequisite met, `land-check` gives a batch and a question.

R3. In that mode, `land_question()` and `land_short()` say the batch is proposed, not landed. Each change is committed, stacked, gated once at the tip as today, and then proposed one at a time, in order, through its own pull request into the base branch, which GitHub merges by rebase once its rules pass. Each one after the first is proposed only once the one before has merged and been finished. Each is finished as it merges: the base branch fast-forwarded to the remote's, archived, its worktree and branch removed, and its deploy and cleanup run where set. The plugin never merges a pull request, and the base branch is never pushed. Neither text says `pushed as git.push says`. Check: `tests/test_land_pr.py::test_the_question_says_each_change_is_proposed`.

R4. With `land = "local"`, nothing changes:
- the question and its short form are byte for byte today's;
- `land --close` runs `sdlc.py close <NNN>` alone, with no `--check` and no `pr-check`;
- every test in `tests/test_land.py`, `tests/test_train.py` and `tests/test_autopilot.py` passes unchanged, but for R1's removed assertion.

Check: those suites, and `tests/test_land_pr.py::test_a_local_train_runs_close_alone`. It spies on `factory._sdlc` through a local train of two and finds only `["close", <NNN>]` calls.

R5. No change is proposed before the train's reading has passed it: the tip's gate (or a reuse `reusable_gate()` allows), the tip's build when due, its acceptance checks as stacked, and its landing round. A change landed `by=auto` or `by=autopilot` whose conflict was resolved while landing is still stopped before its proposal (`LANDING_RESOLVED`), as it is before a local close today. A gate's red tip is bisected and the change at fault ejected, all before any proposal. Check: `tests/test_land_pr.py::test_nothing_is_proposed_before_the_gate`. With a red tip, the fake records no pull request until the tip is green, and none ever for the ejected change.

R6. `land --close` proposes and finishes the change through `sdlc.py close <NNN>`, of the factory's own version (`sdlc_path()`), never a copy of close's code. It reads `close <NNN> --check` first. When that says `asks`, it passes `--approved <approves>` only under three conditions: the step is a proposal or a finish, no fold is named, and the deploy and cleanup it names are those `train --begin` recorded for that change, as `base_deploy()` and `base_cleanup()` gave them for the question. Check: `tests/test_land_pr.py::test_a_train_proposes_one_change_at_a_time`. In a train of two, the fake holds one pull request after the first `land --close`. The second is opened only after the first has merged and been finished.

R7. When `close --check` names another deploy or cleanup than the yes recorded, asks for a fold, or refuses, `land --close` proposes and finishes nothing for that change. The train stops with close's own words, and `/sdlc:close <NNN>` is the way on. Check: `tests/test_land_pr.py::test_another_deploy_than_the_yes_stops_before_the_proposal`. It changes `land_deploy` on the base between `train --begin` and the close. No pull request is opened, and the stop names both commands.

R8. Before each proposal, `land --close` runs `sdlc.py pr-check` again. While a prerequisite is unmet, such as the remote's base branch having moved since the train was gated, it proposes nothing. The train stops with pr-check's way on (for a moved base, `git pull --ff-only` on it, then `/sdlc-factory:land` again). After that pull, the next reading treats the new tip as a move: every live change is restacked, gated again and counted against `[land] moves`, as `_train_moved()` does today. Check: `tests/test_land_pr.py::test_a_remote_base_that_moved_stops_the_proposal`. It pushes a teammate's commit to the remote's base after the gate. No pull request is opened. After the pull, a second gate record is written before the pull request is.

R9. Once a change is proposed, no factory step writes in its worktree or moves its branch until close has finished it: no `_record_land()`, no `_amend_record()`, no rebase, reset or commit. Its waiting is recorded only in the train's state, in the git common dir. Otherwise close's later run would read the change as shipped again (`stale`), or `reset --keep` would refuse its finish. Check: `tests/test_land_pr.py::test_a_proposed_change_is_never_written_to`. `git status --porcelain` is empty and `HEAD` is unchanged in its worktree across three reruns while it waits, and its finish succeeds.

R10. A proposed live change makes the train's reading name a new step, `wait`, with the pull request's `number` and `url`. `RUN_STEPS["wait"]` runs `land <NNN> --close`, which reads GitHub once, through close's `--check`.
- The loop runs it again every `MERGE_EVERY` seconds (60) until the pull request is merged or closed, or `MERGE_WAIT` seconds (3600) have passed since that loop began waiting. Then it ends with `stopped.next == "wait"`, naming the pull request, with exit 0.
- `--cancel` is read between reads.
- In a train begun `--by autopilot`, the loop ends after one read.

Check: `tests/test_land_pr.py::test_the_loop_waits_then_stops_at_wait`. It stands in for the clock and the sleep, and checks the number of reads, the stop and a cancel mid-wait.

R11. The factory never refreshes a proposal close calls `stale` (the base moved, or a teammate pushed to its branch). It keeps waiting, since GitHub's rebase merge may still take it. The `wait` stop says that `/sdlc:close <NNN>` brings it up to date behind its own question. Check: `tests/test_land_pr.py::test_a_stale_proposal_is_never_pushed_again`. After a teammate's merge to the remote's base, the change's branch on the remote holds the same commit across reruns.

R12. Once GitHub has merged it, `land --close` runs `sdlc.py close <NNN>`, which finishes it. The train then records the change `landed` (the merged `Close` commit). The base branch's line holds the change's commits with the same `Sdlc-Landed: by=` value its landing wrote (`person`, `auto` or `autopilot`). The base's tree holds no `.sdlc/work/<NNN-slug>/`. Check: `tests/test_land_pr.py::test_a_merged_change_is_finished_with_its_own_landed_line`, once for each of the three values.

R13. After a finish, the train expects the merged `Close` commit as the base's tip only when the change's merged commits sit right on the tip it expected before. If GitHub merged it onto a base that had moved, or the fast-forward brought later commits, the next change is restacked and gated again before its proposal, and the move is counted against `[land] moves`. Check: `tests/test_land_pr.py::test_a_merge_onto_a_moved_base_gates_the_next_again`. A teammate's merge lands before the first change merges, and the second change's pull request is opened only after a new gate record.

R14. A pull request closed without merging stops the train with close's two ways on (`/sdlc:drop <NNN>`, or reopen it and run `/sdlc-factory:land` again). Nothing is put back. Check: `tests/test_land_pr.py::test_a_closed_pull_request_stops_the_train`.

R15. `train --eject <NNN>` refuses a proposed change. `train --stop` leaves a proposed change as it is and takes it out of the train, puts every other change not landed back as today, and names `/sdlc:close <NNN>` as the way to finish the one left proposed. Check: `tests/test_land_pr.py::test_stop_leaves_a_proposed_change_proposed`. The remote branch, close's record and the worktree are untouched, and the others are at their pre-train commits.

R16. A train killed at any step while it proposes, waits or finishes resumes from its records. It never proposes or finishes anything twice. Check: `tests/test_land_pr.py::test_a_killed_train_proposes_once`. It raises after close's push and before the train's state is written, then after the pull request opens and before close records it, then inside the finish. Each rerun ends with one pull request created in the fake and one `Close` on the base.

R17. Each change closes the way close decides, by `_through_pr()`'s rule: the base branch's config as it was before that change, or a proposal already recorded. `land --close` follows close's report (`land: "pr"`) and never assumes the way.

This covers a repo that starts solo and turns on pull requests later. A change that sets `land = "pr"` lands locally, the next one in the same train is proposed, and a later train in that repo is proposed throughout. The existing `commands` signal still names that key at the landing.

Check: `tests/test_land_pr.py::test_a_repo_that_switches_to_pull_requests_mid_train`.

R18. `MEMBER_LIFECYCLE` in `scripts/run_records.py` gains the state `proposed`, with these moves:
- live to proposed, by `land --close`;
- proposed to landed, by `land --close`;
- proposed to none, by `train --stop`.

`member_state()` gives `proposed` for an entry with a `proposed` record and no `landed`. `builds` doesn't hold it. `TRAIN_LIFECYCLE`'s states are unchanged: a train waiting is `under way`. Check: `tests/test_train_lifecycle.py`'s table answers for `proposed` in every function that reads the state.

R19. `status`'s Train section (`_train_lines()`) and the board's train card show a proposed member as `waiting on #<number>`, never a `KeyError`. They read no GitHub beyond what they read today. Check: `tests/test_land_pr.py::test_status_and_the_board_show_a_change_waiting_on_its_pull_request`.

R20. Under autopilot, in this mode:
- `preview_question()` says it proposes the rest in batches as pull requests, `by=autopilot`, which GitHub merges, finishing each once merged.
- `land_batch()` treats a `wait` stop as no stop. It never runs `train --stop` on it, and marks each proposed change with a new place, `proposed`.
- The loop goes on building. It reruns `train --run` for the waiting train at most once in `MERGE_EVERY`, and begins no other train while it waits.
- At the run's end it leaves the train under way. Its summary names each proposed change with its pull request, and `/sdlc-factory:land` as the way on.

Holds, guards, budgets and `land.auto` are unchanged. Check: `tests/test_land_pr.py::test_autopilot_builds_on_while_a_proposal_waits`.

R21. The holds a landing releases are reported only by the run that finishes a change, never by the one that proposes it. A dependency proposed but not merged still waits. Check: `tests/test_land_pr.py::test_a_proposal_releases_no_hold`.

R22. The docs say what the factory now does:
- `docs/REFERENCE.md`'s *Its limits* no longer says the factory doesn't land this way, and *Landing through a pull request* says how a train proposes, waits and finishes.
- `plugins/factory/README.md`'s `/sdlc-factory:land` entry and *Autopilot* say the same.
- In `AGENTS.md`, *Landing through a pull request*'s last sentence and *The factory* say it too, with *Architecture* still within its cap.
- `plugins/factory/skills/land/SKILL.md` and `resume.md` report a `wait` stop and resume it.
- The autopilot skill says what its question now names.

Check: `checks.md`, *The docs say the factory proposes through pull requests*, which greps for the retired sentence and the new step. Also `tests/test_skills.py` and `test_agents_md_architecture_stays_a_map`.

## Design

**One pull request per change, one at a time.** The train keeps every rule it has today up to the close: commit, stack, the tip's gate, bisection, the resolver, acceptance as stacked, and the landing round. Only step 5 of `_train_reading()` changes, and only where close goes through a pull request. Close proposes onto the remote's tip, so the train turns to its first live change and runs `land --close`. In this mode that calls close, which pushes the change's own branch with its `Close` commit and opens the pull request. The train records the change `proposed`, with the number and the url from close's report. The next reading names `wait` for it. When GitHub has merged it, the same `land --close` runs close again, which finishes it. The train records it `landed`, and the next live change goes through `land --close`'s existing rebase, `--onto <base> <on>`, past the merged commits. Since close's `_merged_shape()` has checked that each merged commit's files are those proposed, replayed onto what they merged on, the next change sits on exactly the tree the tip's gate covered, as it does after a local close.

**`land --close`, in this mode.** `land --close` reads the way the way close does: the base branch's committed `[git] land`, as the retired refusal read it, or the train's own `proposed` record. Then:

1. With nothing proposed, it runs `pr-check`; any prerequisite unmet stops the train (R8). It then runs today's guards in today's order (`_relanded_by_person()`, the `LANDING_RESOLVED` rule, `_landed_gate()`, the rebase past the changes before it), records `close` and amends as today, so the folder close commits holds the step.
2. It runs `close <NNN> --check` and reads `state`, `asks`, `approves` and the plans. It runs `close <NNN>`, with `--approved` only as R6 allows, when the state is none (a proposal) or `merged` (a finish). For `proposed` or `stale` it runs nothing, and reports `waiting`. For `closed` it stops (R14).
3. After a proposal it records `proposed` in the train state alone (R9). After a finish it records `landed` and sets the tip it expects by R13's rule. It reports the released holds only on a finish (R21).

The mode is read for each change, so a train whose change flips `land` follows close's choice (R17).

**Waiting.** `TRAIN_STEPS` gains `wait`, and `RUN_STEPS["wait"]` is `land <NNN> --close`. The loop (`_run_steps()`) waits on it as R10 says, with the two constants in `train.py`. It holds only `TRAIN_RUN_LOCK`, never a machine slot. A killed loop leaves the records as they were, and close's record makes the next read safe (R16). The land skill runs the loop in the background, as it does today, so a solo repo with auto-merge on lands a batch behind its one yes. A pull request waiting on a teammate's review stops at `wait` within the hour, and the person's next `/sdlc-factory:land` resumes it with one read.

**Stop and eject.** `_train_stop()` skips a `proposed` member: no `_put_back()`, no record, no amend. It drops the member from the state with the train and lists it under `left_proposed` with `/sdlc:close <NNN>`. `_train_eject()` refuses it. `_train_moved()` never unstacks a proposed member. While one waits the local base branch doesn't move, since only close's `_propose()` and `_finish()` move it.

**Autopilot.** `land_batch()` reads `stopped.next == "wait"` as proposed, not stopped. The run's state gives each proposed change `place: proposed`. The main loop's pass checks a train under way whose loop isn't running, and runs `TRAIN_COMMANDS["run"]` again at most once in `MERGE_EVERY`. A finish moves the change to `landed`. Because `TRAIN_LIFECYCLE["begins"]` is `(None,)`, no new batch begins while one waits, and builds go on in parallel as they do today. The summary and `--summary` list proposed changes apart from landed ones.

**Status and the board.** `train_of()` passes the `proposed` record's number. `_train_lines()` and the board's card map `proposed` to `waiting on #<n>`, so no key is missing (R19).

**Edge cases.**
- A teammate pushes to the change's branch: close's `--check` asks for a fold, and the train stops (R7).
- GitHub merges by squash: close's finish refuses the shape, and its `--unrecorded` way on passes through as the stop.
- A deploy stops at a finish: today's `_deploy_stop()` stops the train after that change, as for a local close.
- `_local_ahead()` commits on the base, such as a register entry filed on the local base: close's refusal passes through as a stop. That is already among close's own limits.

## Contracts touched

- **The factory commits only through `sdlc`'s own `ship` and `close`; `landing.py` is the one place.** It still is. A proposed change is never amended, and nothing new commits (R9).
- **Only the named steps push; `_push_change()` is the one forced push, for a change's own branch.** The factory pushes nothing. Close's `_propose()` is the only push, as today. The base branch is never pushed, since close's finish has `push.on` false, and the question says so (R3).
- **The plugin never merges, approves or reviews a pull request.** Nothing here calls the tracker but close and pr-check, both `sdlc.py`'s own. GitHub's checks and reviews are never read as the gate (R5).
- **`Sdlc-Landed:` has three values, never folded.** The landing commit is written by `land` as today, and close's rebase and GitHub's rebase merge keep its message (R12).
- **The landing's WAIT approves itself only with no risk signal.** That's unchanged. Its yes now covers proposing, waiting and finishing, and R3's wording says so. A later run asks nothing unless close's `--check` names something the yes didn't (R7).
- **Autopilot's bounds, holds and guards; `--by autopilot` only in its children.** All unchanged. Its question names the pull requests (R20), and the run's single yes covers only what it shows.
- **The lifecycle tables declare every state and guard.** `MEMBER_LIFECYCLE` gains `proposed` (R18). `TRAIN_STEPS` and `RUN_STEPS` gain `wait`.
- **`factory.py` never imports `sdlc.py`; a run's records are parsed in `run_records.py` alone.** The factory reads close's and pr-check's JSON output and never close's record. `member_state()` stays in `run_records.py`.
- **Read-only readings run no host command but the named ones.** `land-check` now runs `sdlc.py pr-check`, which is `sdlc`'s own command, not a host's, and writes nothing.
- **AGENTS.md says "The factory lands nothing this way (`pr_mode_refusal()`)".** That sentence of the map stops being true, and is replaced within the section's cap (R22). This is the change the intent asks for, not a side effect.

## Alternatives rejected

- **Every change proposed at once, each on the base.** One review round for the batch, but GitHub merges in whatever order its rules pass. A later change can land without the one before it, on a tree no gate ran, with a `depends_on:` broken. Each merge also leaves the others stale, and refreshing them would mean a proposal nobody gated.
- **Stacked pull requests, each based on the one before.** Close proposes only into the base, and `_merged_shape()` reads only the base's line. Supporting a stack means a new path in close, which the intent rules out.
- **A copy of close's proposal path in the factory.** Ruled out by the intent. It would also split the record that keeps reruns safe.
- **The factory refreshing a stale proposal itself, or fetching and fast-forwarding the base.** Moving the base, and what its fast-forward deletes from the main checkout, is close's alone, behind its own question. A refresh the factory made would propose an ungated tree.
- **A loop that waits with no bound, or never waits.** With no bound, a session holds the run lock for days. Never waiting costs a solo repo one rerun per change for a merge GitHub makes alone, which falls short of the intent's O3.
- **`status` finishing a waiting train.** `status` is read-only (`READ_ONLY`), and a finish runs a deploy.
- **Removing the refusal alone (the subtraction).** The train closes by fast-forwarding the local base, which a repo landing through pull requests never moves by hand.
- **No train in this mode, each change proposed by its own `/sdlc:close`.** That drops the tip's gate, bisection and the resolver: the stops the intent wants gone.
- **New config keys for the wait.** Two constants, named in the README, are enough until a host asks.
- **A `waiting` train state.** It is read from the members, so the train table stays as it is.

## Verification

- `./check.sh`, green: ruff, the format check, pytest with the new `tests/test_land_pr.py`, and `claude plugin validate --strict`.
- `uv run --group dev pytest tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_pull_request.py -q -n auto --dist worksteal` passes.
- The `checks.md` sections *The pull-request refusal is retired* and *The docs say the factory proposes through pull requests* pass under `factory.py accept`.
- **The person's, in a scratch GitHub repo of their own** (it reaches GitHub, so it never runs unattended):
  1. Set `land = "pr"`, `sdlc.py pr-check` all `met` and auto-merge allowed.
  2. Build two small changes with the factory and run `/sdlc-factory:land`. Healthy: one question that says the changes are proposed, then the first pull request opens alone.
  3. Wait for GitHub to merge it. Healthy: the loop finishes it, then opens the second.
  4. After both merge, `git log --first-parent` on the base shows each change's commits and its `Close`, and `/sdlc:status` shows no train.
  5. Repeat once with auto-merge off. Healthy: the loop stops at `wait`, naming the pull request, and a second `/sdlc-factory:land` after a merge by hand finishes it.

