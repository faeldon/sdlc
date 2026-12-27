---
id: 614
slug: train-patches-faults-together
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 614 — A train patches independent faults together, mends an unreadable arbiter reply, and a handback says when to land · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Throughout, a *pair* is two live changes of one train: the *lower* one (earlier in the train's order) and the *upper* one. A test is new unless it says *extended*. Test files are abbreviated: *train* is `tests/test_train.py`, *patch* is `tests/test_patch_round.py`, *lifecycle* is `tests/test_patch_lifecycle.py`.

**One marshal ruling proves two faults**

R1. A marshal `FAULT` may name one change or two.
- `run_records.read_ruling()` reads `RULING: FAULT <a>, <b>`, with the changes split by commas or spaces and written in backticks or bold, the shapes it already reads for `ORDER`.
- `marshal_check()` refuses a `FAULT` that names more than `PAIRED_FAULTS` (2) changes, or names one change twice, and says why in the checked record.
- A one-change `FAULT` is checked and acted on exactly as 596 R24 does today.

Tests: `test_a_fault_names_one_or_two_changes` (run_records), and train's `test_a_fault_naming_three_changes_falls_back`, which fails if a third name is read or acted on.

R2. Each change a two-change `FAULT` names is proven on its own.
- Every `EVIDENCE:` line passes 596's checks: it is a whole line of the red output and no shorter than `EVIDENCE_MIN`. One that fails refuses the whole ruling, as today.
- The script gives each line to the one named change it proves. A line proves a change when it is a whole line of that change's own vouched red gates, or names a path only that change edits (`_own_reds()`, `_names_path()`).
- A line that proves both changes proves neither. A line that proves neither refuses the ruling, as today.
- With both changes proven, the ruling is acted on as a pair. With one proven, it is acted on as a one-change `FAULT` on that change, and the checked record names the other `unproven`.

Test: train's `test_a_two_change_fault_proves_each_change_alone` covers both proven, one proven, and a shared line that proves neither. It fails if one change's evidence is counted for the other.

R3. A pair opens only when all of these hold:
- the train patches (`TRAIN_PATCHERS`, so never autopilot's train);
- neither change's `_patch_halt()` halts;
- no marshal `round` or `loop` call (596 R8) is due for either change.

Otherwise the train takes today's serial path: the lower change's round alone, through `patching()`.

When a pair opens, the reading names `patch` on the lower change, with `with: <upper>`. `train --patch <lower>` checks that both rounds can open before it writes either ask record, and opens neither if either is refused. The ask records hold `PAIRED-ABOVE: <upper>` and `PAIRED-BELOW: <lower>`, vouched before they are written.

Tests: train's `test_a_proven_pair_opens_both_rounds_at_once`, and `test_a_pair_that_would_halt_takes_the_serial_path`, which fails if a pair opens past a cap, a loop or a marshal call that is due.

R4. Each round of a pair builds on its own stacked tree, never on a change above it. The lower round's `BASE-TREE` holds nothing of the upper change. The upper round's `BASE-TREE` holds the lower change as it was before its patch.

Test: train's `test_a_pair_builds_each_round_on_its_own_stack` checks each round's `BASE-TREE` against its change's stacked commit.

R5. A pair's two rounds run at the same time.
- While both rounds have a running step (build, check, fix, arbitrate or mend), the reading names the lower round's step as `next`/`change`. It names the upper round's step under `with`, with its `change`, `worktree`, `next`, `round`, `roles` and `gate`.
- `train --run` starts both changes' commands in one group (`_run_plan()`, `_run_group()`), each in its own worktree.
- A refusal from either change stops the loop, as one change's refusal does today.

Test: train's `test_the_loop_runs_a_pairs_steps_in_one_group`, which fails if the two builders' sessions run one after the other.

R6. While it is paired, the upper round is gated at the tip, not by a round gate of its own.
- For a round whose ask says `PAIRED-BELOW`, `patch_round._train_verdicts()` never names a gate step or a fix step.
- Its builder's prompt says that the lower change's fault is being patched beside it, and that those failing lines are to be left alone.
- Its reviewers run as today, `test` included for a red.
- It reaches `done` without a round-gate PASS, and its done record says `GATE: tip`.
- The lower round is gated as today.

Test: patch's `test_a_round_paired_below_is_gated_at_the_tip`, which fails if a round gate runs for the upper round, or is required of it.

R7. Neither round is amended into its change until both have ended.
- A paired round whose verdicts say `done` waits while the other round still runs.
- Once both read `done`, the script compares the paths each round changed: its diff from its `BASE-TREE` to its worktree's tree, outside the change folders (`_patch_diff()`).
- If no path is shared, `patch-end` runs on the lower round, then on the upper. The changes above them restack, and the tip is gated once.

Test: train's `test_independent_faults_are_patched_together_and_gated_once`, which fails if a tip gate runs between the two amends, or if the train doesn't land both changes.

R8. When the two rounds share a path, the upper round is set aside and run again on the new stack.
- The reading names `patch-aside` on the upper change, which runs `train --aside <NNN>`. The command is refused unless the last reading named it, and always under autopilot.
- `train --aside` writes the vouched record `build/patch-<k>.aside.md`, which names the shared paths and the worktree's tree as it was set aside (`ASIDE-TREE:`). It then puts the worktree back, outside the change folder, as the round's `BASE-TREE`, and prints the undo: `git checkout <ASIDE-TREE> -- <paths>`.
- The lower round is amended, the upper change restacks, and a new round opens on it for the same red. That round runs its own gate. No marshal call is made and nothing is bisected.
- A set-aside round counts towards `TRAIN_PATCHES`. It is never amended (`patch_unamended()`), never carried when a change is put back (`_round_diffs()`), and never read as a stop.
- `PATCH_LIFECYCLE` gains the state `aside`: entered from `running` by `train --aside`, left to `running` by `train --patch` or `patch`. `patch_state()` and `run_records.patch_reading()` both read it.

Tests: train's `test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again` and a row for `aside` in lifecycle's table. They fail if the set-aside round's code is amended, or still in the worktree while the new round builds.

R9. A red tip after a pair runs the upper round again.
- This happens when both hold: the tip's red output contains any `EVIDENCE:` line of the `FAULT` that opened the pair, as a whole line no shorter than `EVIDENCE_MIN`; and the upper change's newest train round is the paired one, already amended.
- The reading then opens a new round on the upper change for that red, with no marshal call and no bisect.
- `_patch_halt()` still applies. A paired round's `- FIXED:` lines were never gated, though, so they don't make this one rerun a loop.
- A red holding none of those lines takes today's path.
- The rerun happens once: it is a plain round, and the rules for any round apply to it.

Test: train's `test_a_red_tip_after_a_pair_runs_the_upper_round_again`, which fails on a bisect, a marshal call or a loop halt at that point, or on a second rerun.

R10. After a pair, a conflict at the upper change's restack goes to `resolve`, as today. The two rounds share no path, so the conflict can only be between the lower round's code and the upper change's own code, a conflict the serial path meets too.

Test: train's `test_a_restack_conflict_after_a_pair_resolves_as_serial`.

R11. A pair ends on every way out:
- **Either round stops.** Each round is then read alone. The stopped one halts the train, as 581 R13 does. The done one is amended first, by its `patch-end`.
- **Either change is ejected or put back, or the train is stopped.** The other round is read alone, and its gate stays at the tip. `train --stop` records a running round as stopped, as 581 R15 does.

After any of these, no reading names a `with` step or holds back a `patch-end`.

Test: train's `test_a_pair_ends_on_every_way_out`, parametrized over a stop, an ejection, the marshal putting a change back, and `--stop`.

**A train round mends an unreadable arbiter reply**

R12. When a train round's `verified.md` won't read (`read_verified()` gives problems), `_train_verdicts()` names `mend` with `mend: ["arbiter"]`, once a round.
- `agent --task patch-mend --role arbiter` resumes the arbiter's session and tells it the problems, with the `mend`/`arbitrate` prompt part.
- The arbiter writes `reviews/patch-<k>/verified.md`, which is recorded for the build as it stands (`record_review_build()`).
- If the reply still won't read after its mend, the round stops, as it does today.

Test: patch's `test_a_train_rounds_unreadable_arbiter_reply_is_mended_once`. A reply that reads after its mend leaves the round done; one unreadable twice stops it, naming the file. The test fails if the first unreadable reply stops the round.

**A handback prints the facts for landing now or waiting**

R13. `stage <NNN> test` prints `landing` beside `cost`, with three parts:
- **`others`:** each other change in an open worktree that is either ready (`parking.ready()`, its step `ready`) or nearly ready (at `stage: build`, its `runs/step.md` meeting `nearly_ready()`). Each comes with its step, round and limit, and the paths it shares with this change.
- **`gate_seconds`:** the measured landing-gate time, `measured_seconds(rows, *REMOTE_LOCAL["land"])`, or null with fewer than `HISTORY_MIN` rows.
- **`machine`:** `cpu_reading()`'s `load` and `stalled`, each null where the machine gives no reading, and the length of the gate queue (`gate_queue_at()`).

It decides nothing and words no advice.

Test: `test_handback_prints_what_landing_now_weighs` (`tests/test_factory_loop.py`), which fails if a ready or nearly ready change, or a shared path, is missing.

R14. `patch-verdicts <NNN> --record` prints the same `landing` when it records `done` on a round no train opened. A train round's record prints none.

Test: patch's `test_a_patch_rounds_done_prints_what_landing_now_weighs`.

R15. Gathering these facts runs no process but `git`, writes nothing beyond what `stage` and `patch-verdicts --record` already write, and reaches no network.

Test: `test_the_handback_facts_run_nothing_but_git`, which stands in for `subprocess.run` and `subprocess.Popen` and fails on any other program.

R16. Autopilot's `near()` moves to `factory.py` as `nearly_ready()`, the one rule for both callers. `autopilot.landing_due()` calls it, with no change in what it decides.

Tests: `tests/test_modules.py` (extended, for where the function lives) and the existing `landing_due` tests in `tests/test_autopilot.py`.

R17. The build skill reports these facts at its two handbacks: Step 4 of `SKILL.md`, and the report in `patch-round.md`. It reports them as facts and leaves the call to the person.

Check: the `checks.md` section *The build skill reports the landing facts*.

**Docs and the evidence rule**

R18. These docs describe the pair, its fallbacks and the two-change `FAULT`:
- the factory README's *The train patches in place* paragraph and its *Mechanism*;
- the land skill's `patch` step;
- `AGENTS.md`'s line on a train patching in place;
- the marshal's agent file and its prompt.

Check: the `checks.md` section *The docs name the paired rounds*.

R19. Every new reader of `EVIDENCE:` lines matches whole lines only, with 596's rule (`_whole_lines()`, `EVIDENCE_MIN`), never a substring test. That covers R2's proof of each change and R9's reader of the red tip.

Test: `test_fault_evidence_is_a_whole_line_of_its_length` (extended to a two-change `FAULT` and to R9's reader), which fails if a short line, or part of a longer one, proves a change or opens a rerun.

R20. `./check.sh` passes.

## Design

**Where the pair comes from.** 596 R24 already lets the marshal lay a red tip on one change, on quoted evidence, before any bisect: `_named_gate()` asks a `fault` call, `_settle_call()` checks the reply (`marshal_check()`, `_fault_refusal()`), and a settled `FAULT` hands that change to `patching()`. This change widens that one ruling rather than adding a second call:
- A `FAULT` may name two changes (R1).
- `_fault_refusal()` gains a proof per change, reusing `_own_reds()`, `_own_paths()` and `_names_path()`, and only the whole-line test (R2, R19).
- `_act()` keeps `call["faults"]`, in the train's order, beside today's `call["fault"]`.
- `_named_gate()`'s branch for a settled `FAULT` hands `patching()` the lower change, and the upper one as `with` when a pair may open (R3).

Today's serial path is that same branch with no `with`.

**Opening.** `patching()` runs `_patch_halt()` and the marshal-due checks on both changes, and drops the `with` if either fails (R3). Otherwise it sets `patching` on both changes, and the reading names `patch` on the lower one with `with`.
- `_train_patch()` first runs `open_train_round()` for both changes as a check only, through a new `check_only` path that reads its refusals before any write. Only when neither is refused does it write both asks, each with its `PAIRED-*` line.
- `factory.patch_asks()` reads those lines as `paired_above` and `paired_below`.
- The pair lives only in the ask records, never in the train's state, so every reading works it out from the records, as 581 R14 asks. No state is left to clear on any way out (R11).

**Running.** Step 0b of `_train_reading()` walks the live changes in order, and today returns the first change whose round owes a step. For a pair, it gathers both rounds' `_round_step()`:
- While both have a running step, the lower round's step is named, with the upper round's under `with` (R5).
- A paired round at `done` whose partner still runs yields nothing, so the partner's step is named alone.
- Once both are `done`, the reading compares their paths (R7). With no shared path, the lower round's `patch-end` comes first and the upper round's after, never together. With a shared path, it names `patch-aside` on the upper change (R8).

`_run_plan()` builds each change's command groups from `RUN_STEPS`, each with its own fill and worktree, then joins the two changes' groups pairwise, in order. `patch-check`'s merge of the gate and the reviewers happens per change, before the join.

**The upper round's gate (R6).** The upper round's tree holds the lower change's bug, so the base branch's round check would stay red there until the lower round is amended. The builder could never pass that gate, and the round would halt the train. Deferring the gate to the tip is safe: nothing lands without the landing gate at the tip.
- `_train_verdicts()` reads `paired_below` and never makes the round's gate due.
- The builder's prompt gains a `patch`/`paired` part naming the lower change and its `EVIDENCE:` lines.
- The done record says `GATE: tip`, which R9's exemption from the loop rule reads.

**After the amends.** Step 2 restacks the upper change and everything between the two, as it does for any amend. A restack conflict goes to `resolve` (R10). Step 3 then gates the tip once:
- **Green:** both faults are fixed, with one tip gate and one serial wait saved.
- **Red:** before 596's block that asks the marshal and bisects, `_named_gate()` checks R9's condition. It reads the paired `FAULT`'s evidence from the settled call and the red output with `_red_tail()`, and matches them with `_whole_lines()` and `EVIDENCE_MIN`. When the condition holds, it returns `patch` on the upper change, with the new red as its gate.

`_patch_halt()` skips any round whose done record says `GATE: tip` when it looks for an earlier round's `- FIXED:` lines in a new red.

Why the red reruns the upper round: the lower round passed its own round gate on its own prefix. A red at the tip that still holds either fault's evidence must come from the upper side, either its own code or its round's code, now sitting on the patched lower change.

**Setting a round aside (R8).** `train --aside` lives in `train.py` beside `--patch`. It is a flag of `train`, not a new command. It refuses unless the last reading named it (`mine["aside"]`), and always under autopilot. Then, in order:
1. It takes the worktree's tree outside the change folder (`worktree_tree()`) and vouches for the aside record.
2. It checks out each tracked path of the round's diff from `BASE-TREE`, and removes each path the round added.
3. It prints the undo. The tree object stays where `worktree_tree()` left it, an object nothing references.

The new state is declared in `PATCH_LIFECYCLE` in `run_records.py`, and each reader takes its guard from there. `patch_state()` and `patch_reading()` gain the `aside` record, and `open_train_round()` reads `aside` as a round that has ended.

**The arbiter's mend (R12).** In `_train_verdicts()`, the branch for a `verified.md` that won't read names `mend` while `"arbiter"` isn't yet in `patch_mended()`, and stops as today once it is. `_patch_task()`'s `patch-mend` branch gains an arbiter case, shaped like `land-mend`'s: the `mend`/`arbitrate` prompt part, with `VERIFIED` as its target in place of `<role>.md`. `cmd_agent` already resumes the session for `patch-mend`, and already records the build a reply was written for, for every role but the builder. So `_reply_current()` counts the mended reply for the build as it stands.

**The handback (R13–R17).** `landing_facts(root, folder)` lives in `factory.py`, since both `cmd_stage()` and `patch_round.cmd_patch_verdicts()` call it. It is built from readers that already exist:
- `parking.ready()` gives the ready changes, with their paths.
- Each open worktree's `runs/step.md`, read with `run_records.read_step()` and judged by `nearly_ready()`, gives the changes nearly ready, with their paths from `_changed_paths()`.
- `measured_seconds()` over `machine_pool._history_rows()` gives the landing gate's time.
- `machine_pool.cpu_reading()` and `gate_queue_at()` give the machine's load and the gate queue.

Reading `runs/step.md`, rather than running `loop_state()` for every worktree, keeps the cost to file reads and one `git diff` per other change. The build skill's two reports list the facts. *Landing now, or waiting* in `skills/status/factory.md` stays as it is: its facts come from `status`, which this change doesn't touch.

**Boundaries.**
- **Always:** a pair only on a proof per change, a comparison of the two rounds' paths before any amend, the amends in order, and the tip gated before anything lands.
- **Asks first:** nothing new. The landing's yes already covers the train's patch rounds (581). This change runs two of them at once under the same yes, `train --aside` included.
- **Never:** more than two rounds at once; a pair under autopilot; a pair past a cap, a loop or a marshal call that is due; an agent editing anything but its own round; the handback deciding, or wording a recommendation.

## Contracts touched

- **The lifecycle tables** (`TRAIN_LIFECYCLE`, `MEMBER_LIFECYCLE`, `PATCH_LIFECYCLE`; states, moves and guards declared there, never inline). `PATCH_LIFECYCLE` gains `aside` and its two moves, declared in the table, and both readers answer for it in `tests/test_patch_lifecycle.py`'s table (R8). The train's states and a member's are unchanged: a pair is a fact of two rounds, not a state of the train.
- **A train patches in place (581), halting on a fourth round, a loop or new terms.** The cap is still `TRAIN_PATCHES` a change, and a set-aside round counts towards it. The terms are unchanged. **The loop rule narrows in one place, said here loudly:** a paired upper round's `- FIXED:` lines, which no gate checked, don't make its one rerun a loop (R9). Every gated round, the rerun included, is still checked for a loop.
- **Each commit stands alone on the base branch as the train closes in order, and a patch builder builds on the base plus the changes below it, never above** (the intent's constraint). R4 pins it. The upper round's fix is gated at the tip, on top of the lower change's fix, before either lands.
- **A train round's gate and its reviewers run together (581 R6).** This **changes for the upper round of a pair alone**: it is gated at the tip (R6), for the reason in Design. Nothing lands ungated.
- **The marshal only rules; the script checks and acts (596).** The script checks a two-change `FAULT` line by line (R2). The script, never the agent, decides the pair, the set-aside and the rerun.
- **One marshal call a failure (596 R8).** Kept: a pair comes from one `fault` call, and neither the rerun nor the set-aside makes another.
- **Autopilot never opens or steps a patch round** (`NO_PATCH_AUTOPILOT`). Only a `TRAIN_PATCHERS` train opens a pair, and `train --aside` refuses under autopilot. Moving `near()` touches `autopilot.py`, which is a sensitive path and autopilot's own code: `code_changed()` ends a run when its code changes under it. The move changes nothing it does.
- **Modules loaded by path, each function in one home** (`tests/test_modules.py`). Two modules call `nearly_ready()` and `landing_facts()`, so both live in `factory.py`. Only the train calls `--aside`, so it lives in `train.py`.
- **Only `landing.py` commits.** `train --aside` commits nothing. It rewrites the worktree's files behind the landing's yes and prints the undo, as `--eject` prints its own.
- **`train.py` and `landing.py` are sensitive paths**, so this change gets the deep review.
- **A reader of what an agent writes, built for one shape** (REVIEW.md). R1's test reads the two-change ruling in the shapes `read_ruling()` already takes, and each refusal says what to fix.
- **A state an off-path end leaves that no step clears** (REVIEW.md). The pair is worked out from the records, and R11 takes each way out.
- **The scripts run on Windows.** The new writes pass `newline="\n"`, the new git calls go through `_git_call()`, and nothing new is imported at the top of a module.

## Alternatives rejected

- **A second `fault` call on the same red, for the second fault.** 596 gives a failure one call at most. A second call would loosen that, and would pay for a second marshal session to prove what one ruling can.
- **Gating the upper round on its own tree.** That tree holds the lower change's bug. The gate would stay red, the builder would chase a failure that isn't its own, and the round would halt the train at its fix limit. Gating it at the tip costs nothing in safety.
- **Building the upper round without the lower change under it.** That breaks the rule that a builder builds on the base plus the changes below it, and the fix would be gated on a tree that never lands.
- **Carrying the upper round as its own diff (`_round_diffs()`) onto the upper change after it restacks,** which is how the notes describe it. Amending the upper round in and letting the rebase carry it reuses `patch-end` and `resolve` unchanged. When the rounds share no path the result is the same, and in the usual case nothing has to clean a worktree. Only the set-aside removes code, and it prints the undo.
- **Amending both rounds anyway when they share a path,** and leaving the result to the resolver and the gate. Two fixes built blind to each other would be merged by an agent and judged only at the tip. The notes make "no common path" a condition for going parallel at all.
- **Checking "no common path" on the files the evidence names, before the rounds open** (the intent's first open question). An evidence line names a failing test, not what the fix will touch, so the check would refuse pairs that could run and allow pairs that collide. The notes put the check at the rounds' end, on their diffs.
- **Three or more rounds at once.** Capped at two (`PAIRED_FAULTS`), which keeps the intent's worst case true (today's cost plus one round) and matches its Outcome, which speaks of two. Left for the person, below.
- **Removing the serial path (the subtraction).** It is the fallback for every doubt, so nothing underneath can go.
- **For the arbiter, asking afresh (`reask`) instead of a mend.** A train round has no reask, and the intent asks for a landing round's one mend, then a stop.
- **Printing the handback's facts in `status`, or on the board.** `status` is `sdlc`'s and never loads the factory's scripts. The board is left for the person, below.
- **A second copy of `near()` in `factory.py`.** Two copies of one rule drift apart, and the move is a few lines.
- **Running `loop_state()` in every worktree to find the changes nearly ready.** That is far more git work than `stage` does today, against the intent's constraint. `runs/step.md` holds what `near()` reads.

## Verification

- `./check.sh` passes: ruff, the format check, the whole of pytest (including `tests/test_train.py`'s trains in scratch repos), and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_train.py -k "pair or fault or aside" -n auto --dist worksteal`: every test R1–R11 and R19 name passes, and none is skipped.
- `uv run --group dev pytest -q tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_run_records.py tests/test_modules.py tests/test_autopilot.py tests/test_factory_loop.py`: the tests for R6, R8's table row and R12–R16 pass.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept 614` runs `checks.md`'s two sections (R17, R18), and both exit 0.
- **The person's:** a real landing, under a person's yes, of two ready changes that each have a known failure on paths the other doesn't touch, through `/sdlc-factory:land`. Healthy output shows:
  - one marshal `fault` call naming both changes;
  - two patch rounds whose sessions overlap in time;
  - one tip gate after both `Patched (patch-<k>)` amends;
  - both changes closed in order.

  It spends model sessions, and on this repo the remote landing gate's runner minutes, so it is never a requirement's check.

