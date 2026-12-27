---
id: 635
slug: autopilot-checks-after-begin
kind: spec
created: 2026-12-27
updated: 2026-12-27
---

# 635 — Autopilot runs a change's acceptance checks once, after the train begins · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-27-24

R1. `land_batch()` in `plugins/factory/scripts/autopilot.py` runs no acceptance check before `train --begin`. After `--begin` it runs `factory.py accept <NNN>` once for each change in `--begin`'s `accept` list, in that order, in the change's worktree. It runs none for a change the list leaves out, even one with checks and no `PASS`. Its own pre-train accept loop and its reading of `landing._accept_state()` are removed. Checks: a new test, `test_land_batch_runs_the_checks_begin_names_after_it`, uses a fake `run_step`. Two changes have checks and no `PASS`, and `--begin`'s `accept` names one of them. The test fails if any `accept` call comes before `train --begin`, or if the other change's `accept` runs. `test_autopilot_runs_no_paid_or_unlisted_command` is updated so it fails unless the one `accept` comes after `train --begin`.

R2. A far-behind change whose checks pass on its brought-up tree lands with the rest of the batch. There is no eject and no `train --stop`. Check: `test_land_batch_lands_a_far_behind_change_whose_checks_pass_after_begin` (fake `run_step`; `--begin`'s `accept` names the far-behind change; its `accept` gives `PASS`; `train --run` lands both). It fails if `train --stop` or `train --eject` is called, or if anything is held. The existing `test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing` (632 R4) already shows that the train's commit step then has nothing `before` it.

R3. Some changes' post-begin `accept` doesn't give a pass by today's rule: the run failed, gave a verdict other than `PASS`, ran out of time, or was refused. Autopilot ejects each of them with `train --eject <NNN>` before `train --run`, then runs `train --run` for the rest and never runs `train --stop`. Each such change is held in today's words: `its acceptance checks timed out` for a run out of time, `its acceptance checks didn't pass` otherwise. The train's later `ejected` list doesn't replace a hold `land_batch()` already gave. Check: `test_a_change_whose_checks_fail_after_begin_leaves_the_train_alone` (fake `run_step`, one change failing, one timing out, one passing). It fails unless `got["held"]` is exactly those two words, the passing change is `landed`, the calls run `--begin`, then each `accept`, then the two ejects, then `--run`, and no `train --stop` call appears.

R4. `TRAIN_COMMANDS` gains `"eject": ("train", "--eject", "{num}")`. Every command `land_batch()` runs is one of `TRAIN_COMMANDS` or `AUTOPILOT_STEPS`. Check: R3's test asserts `_named(argv)` for every call it records, and fails on an eject run outside `TRAIN_COMMANDS`.

R5. `train --eject` gets a new fault in `plugins/factory/scripts/train.py`, `_train_eject()`. When the train names no other fault, a live change has one if its checks are still due before its commit: `landing.accept_due()` on its tree as it stands, with the checks `--begin` recorded for it. The cause is `refusal`. The reason is worded from its newest attempt on its build (`landing._accept_last()`):
- `its acceptance checks timed out on its tree as it stands`
- `its acceptance checks failed on its tree as it stands`
- `its acceptance checks haven't passed on its tree as it stands` when no attempt ran on it.

A live change whose checks aren't due is still refused (`the train names no fault in …`). This rule doesn't depend on who began the train. Check: `test_eject_takes_checks_still_due_as_the_fault` in `tests/test_train.py`, on a real scratch repo, parametrised over a failed check, a timed-out record and no attempt. Each case fails unless `--eject` exits 0 with the expected reason and cause `refusal`, the change's `HEAD` is unchanged, and a `PASS` case is still refused.

R6. A change ejected on that fault is recorded the way `train --begin` records a change it leaves out (`_record_left_out()`, 583). Its `runs/land-step.md` gets an `eject` after `begin`. That entry's problem gives the reason and then the way on: `fix what they say, then /sdlc-factory:land <NNN>, which runs them again after its yes`. Its `runs/ejections.jsonl` gets a `refusal` row. Both are left uncommitted. `status` and the board then put it under Needs you with that way on. Check: R5's test reads `run_records.read_land_stop(folder)` and the ejections rows, and fails unless `after` is `begin`, the problem ends with the way on, and the one row's cause is `refusal`.

R7. Sometimes `--begin` has brought the change up to date (`moved`, 422) and the eject doesn't undo that. Then the eject's JSON carries `moved_undo`, by the same rule `train --stop` uses for each change it puts back. The rule is a single helper called by both. Check: `test_an_ejected_brought_up_change_offers_its_bring_up_undo` (built on `_checked_behind()`), which fails unless `out["moved_undo"]` equals the train state's recorded `moved.undo`. The existing `train --stop` tests that read `moved_undo` still pass.

R8. If every change in the train is ejected this way, `train --run` ends it with nothing landed: the reading says `done` and no train state is left. Check: `test_a_train_whose_every_change_left_on_its_checks_ends_done`, which fails unless the reading after the eject names `done` and `factory.read_train(root)` is `None`.

R9. If an eject autopilot runs is refused, `land_batch()` ends the train with `train --stop` and holds every change not landed. The refused change's hold reads `train --eject <NNN>: <why>`, and the others name that stop. Check: `test_land_batch_stops_the_train_when_an_eject_is_refused` (fake `run_step`; the eject exits 1 with a refusal), which fails unless `train --stop` is called once, `train --run` never is, and every change in the batch is held with those words.

R10. Two of today's rules stay. A change whose newest attempt on its build already timed out is held before `land-check` and `--begin`, and nothing runs again (529 R13). A change whose `PASS` stands on a tree `--begin` didn't move runs nothing. Checks: `test_autopilot_holds_a_check_out_of_time_and_never_reruns_it` is rewritten for the new order. It fails if the timed-out change appears in `--begin`'s ids or gets an `accept`. `test_land_batch_skips_a_current_pass` is rewritten so `--begin`'s `accept` leaves out the passed change. It fails if that change gets an `accept`.

R11 (nit 2026-12-27-24). When `train --begin` leaves out every change, each refusal reads `NNN-slug: reason: way on`, including a change whose bring-up `fresh` refused. Today that refusal gives only the reason. The bring-up's way on is the one text `_record_left_out()` writes (`bring it up to date with /sdlc:ship <NNN> from its worktree or sdlc.py resolve; then /sdlc-factory:land <NNN>`), held once in `train.py` and read by both. Check: `test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up` (monkeypatched `factory.fresh_branch` refusing), which fails unless each refusal starts with its change's name and ends with that way on. `test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result` still passes.

R12. The docs say the new order. `cmd_accept()`'s docstring, `land_batch()`'s docstring and `docs/REFERENCE.md`'s `accept_stops` sentence say autopilot runs its checks after its train begins, not before it. The factory README's description of `--eject` names the new fault: checks still due before the commit. Check: a `checks.md` section, `## Autopilot's checks are said to run after --begin`. Its commands grep that `docs/REFERENCE.md` and `plugins/factory/scripts/factory.py` no longer hold `autopilot's, before its train` or `and autopilot before its`, and that `plugins/factory/README.md` names the eject's checks fault.

## Design

**Autopilot's landing (`land_batch()`).** The new order is:

1. **Before anything runs.** For each change with checks (`landing._checks_now()`) whose newest attempt on its build timed out (`_accept_last()`), the change is held as `CHECKS_TIMED_OUT`, as today. This reads a record and runs nothing.
2. **`land-check`.** Its holds are unchanged.
3. **`train --begin <ids> --by autopilot`.** A failed begin is held as today. Its refusals now name each change (R11).
4. **The checks.** For each change in `--begin`'s `accept` that is also in the batch, in that order, run `commands("accept", num=…)` in its worktree. The pass test is today's (`_failed(result)` or a verdict outside `None`/`PASS`), and so are the hold words. A change that doesn't pass is ejected at once with `TRAIN_COMMANDS["eject"]`. Ejecting before anything is stacked moves nothing else.
5. **A refused eject.** The change can't be left in the train, because `train --run` would stop at its commit for `accept`. So `land_batch()` runs `train --stop` and holds the whole batch (R9). This is the existing contract: a train stop autopilot can't take ends in `train --stop`.
6. **`train_ran()`.** It runs as before. One change: an `ejected` entry now uses `held.setdefault`, so a hold `land_batch()` gave keeps its words (R3). If no change is left live, `train --run`'s first reading names `done` and removes the state (R8). `_train_reading()` already does this, so no special case is needed in autopilot.

The checks run one change at a time, as the land skill runs them. Each `accept` holds its own weight in the machine's pool.

**The eject's fault (`train.py`).** `_train_eject()` reads `fault or failed` as today. When both are empty, a new helper `_accept_fault(state, name)` returns the reason from R5, or `None`. The rule is `landing.accept_due()`, the same rule `--begin`'s `accept` and the commit step's `before` follow (632 R5), so the three can't disagree. A change with checks still due has no landing commit and no `pre`. That means `_put_back()` finds nothing to return to (`_back_to()` is `None`) and resets nothing. The existing `if mine.get("pre")` branch records nothing for it. So a new branch records the stop through `_record_left_out(state, {name: reason}, {name: way})` (R6). `_record_left_out()`'s docstring widens to "a change left out before its commit".

The `moved_undo` rule in `_train_stop()` becomes a helper, `_moved_undo(tree, name, mine)`, called by both stop and eject (R7). The ejection goes into `state["ejections"]` with cause `refusal`. `train --run` therefore reports it under `ejected`, and the retrospective counts it with begin's left-out changes.

**The nit (`_train_begin()`).** The bring-up's way on, now written inline in `_record_left_out()`, becomes a constant `BRING_UP_WAY` (formatted with the number). When every change is left out, `_train_begin()` puts each change's way into `ways`, so every refusal is `f"{n}: {why}: {way}"`. `out["left_out"]` and the state's `ejected` reasons for a begin that goes ahead don't change.

**What's reused, not re-derived.** `landing.accept_due()`, `landing._accept_last()`, `_record_left_out()`, `_record_ejection()`, the `--begin` `accept` list from 632, `train_ran()`, and `TRAIN_COMMANDS`.

**Edge cases.**
- A far-behind change kept for its first stack (`to_resolve`) keeps its earlier `PASS` and isn't in `accept`. Nothing changes for it.
- A change `--begin` leaves out isn't live, so it isn't in `accept`. `train_ran()` holds it from the train's `ejected` list, as today.
- Ejecting a change can drop the train below two live changes. The marshal's plan is then cleared at the next reading, as `_train_reading()` already does.
- A refused `accept` run (a machine wait expired, an unvouched record) records no attempt. It is still a fault by R5, because its checks are still due, so it leaves the train instead of stopping it.

**Boundaries.**
- *Always:* run each change's checks at most once before its commit, on the tree that will be committed, and only for the changes `--begin` names.
- *Asks first:* none of these paths adds a question. Autopilot's one yes covers the run, and the person's landing is unchanged.
- *Never:* run a check `hold_causes()` held for the read-only list. Change the land skill, its way on at a `commit` stop, or the train loop's `RUN_EJECTS`. Change the loop's run of the checks again as stacked (185). Add an ejection cause.

## Contracts touched

- **Autopilot never runs a check the read-only list refuses** (AGENTS.md, *Autopilot*). `hold_causes()` still holds such a change before the landing. The post-begin `accept` runs only for changes that got past it, through the same `factory.py accept`.
- **`--by autopilot` is refused to every process but the loop's children.** `--begin --by autopilot` is unchanged. `train --eject` takes no `--by`. It is refused while a `train --run` loop holds the run lock (`RUN_UNDER_WAY`), and autopilot runs it before `--run`.
- **A train stop autopilot can't take ends in `train --stop`.** Kept, and a refused eject is one more such stop (R9). After an eject, `--stop` puts back only the live changes (`_train_stop()` walks `train_live()`, which leaves out an ejected one), so the ejected change is left as it is.
- **The undo is recorded before a branch moves (422); never a stash, a merge or a forced reset.** The new eject moves no branch: `_put_back()` has no `pre` to reset to. The bring-up's recorded undo is shown when the change leaves (R7), as `--stop` already shows it.
- **`[autopilot] guards`.** `autopilot.py` is autopilot's own code, so autopilot holds this change and it lands only through the person.
- **Retrospectives read ejection causes from a fixed list** (`scripts/retro.py`, `EJECT_CAUSES`, core `sdlc`). The new fault records `refusal`, a cause already in that list, so `sdlc` and the factory stay as they are towards each other.
- **The scripts run on Windows.** There is no new subprocess or file write beyond `_record_left_out()`'s existing ones.
- **The factory's modules are loaded by path.** `train.py` reaches `landing` through `factory.landing`, as it already does.

No invariant needs to change.

## Alternatives rejected

- **`train --begin --by autopilot` runs the due checks itself before writing the train state.** Begin would then run a host's commands without its own `accept` step, its machine-pool hold or its land-step record. Autopilot and the person's landing would also take two paths to the same checks, which 632 removed. The intent turns this down for the same reason.
- **Run `accept` before `--begin` for changes `land-check` doesn't mark `behind`, and after it only for far-behind ones.** That keeps two rules for when checks run, decided outside `accept_due()`, and the far-behind changes would still need this eject.
- **A failed `accept` record as a refusal in `_land_readiness()`, so the train's reading ejects it, as 632 R7 did for an unseen cases result.** This changes the person's landing: their loop would pause on an eject where today it stops at `commit` with `accept` to run again. Autopilot's loop would still pause on a `refusal`, unless `RUN_EJECTS` took `refusal`, and then the loop would eject every refusal unattended.
- **A new ejection cause, `accept`, as the notes lean.** It needs `EJECT_CAUSES` in core `sdlc`'s `retro.py` and a new kind for every reader of ejections. A change put out before its commit is already recorded as a `refusal` (`_record_left_out()`), and the reason text says it was the checks.
- **The fault only for a failed or timed-out record.** A refused `accept` run records no attempt, so autopilot would have no way to take that change out except `train --stop` for the whole batch.
- **The train's words (`ejected by the train: …`) for the hold.** These would replace the words 529 R13 pins, and the person would see two wordings for the same hold depending on when it happened.
- **The subtraction: no bring-up in autopilot's trains, leaving far-behind changes out.** No far-behind change would then ever land under autopilot, and every one of them would become the person's.
- **Another subtraction: autopilot following the land skill.** Autopilot is a script loop with no model to follow a `SKILL.md`. Its one yes approves a bounded run of `factory.py` commands. The shared rule is in the script (`accept_due()` through `--begin`'s `accept`), where both read it.

## Verification

- `./check.sh` is green: ruff, the format check, pytest, and `claude plugin validate --strict`.
- To see the new tests on their own: `uv run --group dev pytest -q tests/test_autopilot.py tests/test_train.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject or every_change_left or out_of_time or current_pass or couldnt_be_brought_up or unlisted_command"`. Healthy output is every test passing, with none skipped beyond the existing `needs_uv` marks.
- `factory.py accept <NNN>` from this change's worktree runs `checks.md`'s *Autopilot's checks are said to run after --begin* section green.
- For the person: on a host with acceptance checks, watch one autopilot run land a batch that has a far-behind change. Its train should reach that change's commit, with `land-accept.md` showing one `By: autopilot` attempt on the brought-up build. A run is paid, so it is never a requirement's check.

