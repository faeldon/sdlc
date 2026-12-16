---
id: 406
slug: no-build-after-the-decision-goes-unreviewed
kind: spec
created: 2026-12-16
updated: 2026-12-16
---

# 406 — A build made after the approver's decision is never handed back unreviewed · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

The intent's choice between refusing and voiding is settled as **refuse**. The reason is under
Alternatives rejected. "A run has a decision" means here that `decision.md` exists in the change's
folder, whether it reads as READY, as ESCALATE, or doesn't read. A restart moves it to
`decision-<n>.md`, and after that the run has no decision again.

1. R1. `factory.py agent <NNN> --task decided --decision <D>` is refused while the change has a
   `decision.md`, whether it reads READY or ESCALATE or won't read. No `claude` session starts.
   No `build/round-*.md`, `build/round-*.answered.md`, `runs/builder.sessions` line or
   `runs/costs.jsonl` row is written, and `decisions.md` stays byte for byte as it was. Check:
   `tests/test_factory_decisions.py::test_decided_is_refused_once_a_decision_is_in`, parametrized
   over `READY`, `ESCALATE` and an unreadable `decision.md`. It fails if the stand-in `_claude` is
   called or if any of those files changes.
2. R2. The R1 refusal says the change's decision is in (naming `decision.md`) and that `<D>`'s answer
   stays in `decisions.md`. It names what comes next: `/sdlc-factory:decide <NNN>` once the change
   is handed back, `/sdlc:ship <NNN>` to rework a READY by hand, and `/sdlc-factory:build <NNN>` to
   send an ESCALATE back. Check: the same test asserts each of these in `refusals[0]`.
3. R3. The refusals `decided` already gives still come first and keep their words: an id that isn't
   a decided line ("… isn't a decided line in decisions.md"), an upgrade's own answer, and a
   `move` still owed. A READY `decision.md` with an unanswered id still gets "isn't a decided
   line". Check: the existing `tests/test_factory_decisions.py` tests that run `decided` against a
   READY decision (the settled-line case at its `"D1 isn't a decided line"` assertion) pass
   unchanged.
4. R4. Once a restart has moved `decision.md` to `decision-<n>.md`, `decided` is no longer refused
   for having a decision. Check:
   `tests/test_factory_decisions.py::test_decided_runs_again_after_a_restart_archives_the_decision`,
   which runs `cmd_restart` on an ESCALATE and then gets past the R1 guard. It fails if the refusal
   reads `decision-<n>.md` as a decision.
5. R5. `verdicts` (`run_state.loop_state()`) gives a `stop` when the change has a `decision.md`
   and a builder report newer than the last review round (`built` above the last round's number,
   or any report with no review round at all). Its problem names `build/round-<N>.md`, says it was
   written after `decision.md` with no gate or reviewer after it, and says to ship it by hand with
   `/sdlc:ship <NNN>`, which reviews the change afresh. That reading never names `handback`,
   `precheck` or `done`, at `stage: build` or at `stage: test`. Check:
   `tests/test_factory_loop.py::test_a_build_after_the_decision_stops_the_run`, parametrized over
   both stages and over READY and ESCALATE.
6. R6. #369 reproduced: a run with a READY decision whose `- CONFIRM:` carries an open builder
   default D2, D2 then ticked `→ decided:` by the person, then `agent --task decided --decision
   D2`. The agent call is refused (R1), no `build/round-2.md` appears, and the next `verdicts`
   names `handback` on round 1's reviewed build. If a `build/round-2.md` is written by hand
   instead, as the old code did, the next `verdicts` is the R5 stop. Check:
   `tests/test_factory_loop.py::test_369_a_default_answered_after_ready_never_hands_back_unreviewed`.
7. R7. `direct` stays refused once a decision is in. With a READY `decision.md`, an unsent person's
   direction in `decisions.md` and a builder session to resume, `agent --task direct` is refused
   with "verdicts says 'handback', not 'direct'" and no session starts. Check:
   `tests/test_factory_decisions.py::test_direct_is_refused_once_a_decision_is_in`. This pins the
   `TASK_STEP` guard the open question asked about.
8. R8. Autopilot gets no way around R1. With `autopilot_running()` true, the R1 refusal stands
   word for word. Check:
   `tests/test_factory_decisions.py::test_decided_is_refused_once_a_decision_is_in_under_autopilot`,
   which monkeypatches `factory.autopilot_running` to return true.
9. R9. The build skill (`plugins/factory/skills/build/SKILL.md`) says, in its `decide` step, what
   happens once the reading holds a `decision`. The supervisor writes no answer into
   `decisions.md` and runs no `decided` for a line the person answers then, at `handback`,
   `precheck` or `done`. It tells the person that `/sdlc-factory:decide <NNN>` asks that line once
   the change is at `stage: test`, and that `decided` refuses after a decision. Check: a `checks.md`
   section, `## The build skill says what an answer after the decision does`, a `grep` for the
   sentence's fixed words (`decision` with `decide`) in the `decide` step's span. It exits non-zero
   if they're gone.
10. R10. The factory README (`plugins/factory/README.md`) says what happens to a default answered
    after the decision: in *Decisions*, beside the **Default** bullet, and in *The loop's states*
    `stop` row or the prose under it, which names the R5 stop and its way out (`/sdlc:ship`).
    Check: a `checks.md` section, `## The factory README says what an answer after the decision
    does`, a `grep` for both sentences.
11. R11. `./check.sh` passes: ruff, the formatter check, the whole suite (which includes
    `tests/test_factory_park.py`'s hold of `STEPS` and `WAYS` against the README's table) and
    `claude plugin validate --strict`.

## Design

**The refusal (R1–R4, R8).** It goes in `_task_prompt()`'s `decided` branch in
`plugins/factory/scripts/factory.py`, right after the `entry is None or not entry["decided"]`
check and before the prompt is built. Placed there, the upgrade, `move` and not-a-decided-line
refusals keep their order and words (R3), and `cmd_agent()` refuses before it starts the machine
hold, records `closes:`, writes a session id or starts `claude`. It does all of that already for
any string `_task()` returns (`if isinstance(planned, str)` at the top of `cmd_agent()`'s body).
The test is `(folder / "decision.md").is_file()`, not `state["decision"]`. A `decision.md` that
won't read is still a decision being made: its approver's mend is due, and a builder resumed now
would write round R+1 under a decision about round R. A restart renames the file
(`cmd_restart()`), so the guard lifts by itself on a restarted run (R4). The refusal's words name
the decision and the next step (R2), and they read the decision as `read_decision()` gives it: a
READY names `/sdlc:ship <NNN>` first, an ESCALATE names `/sdlc-factory:build <NNN>`, and an
unreadable one names both. Nothing in `autopilot.py` changes. Its `finish()` already answers
defaults with `carry_on=False` and runs no `decided`. Its `decide` path (`answer_calls(...,
True)`) can meet a decision only when a blocking line is raised after one. That happens only in a
late builder report, and R5 now stops on that first, since `problems` is read before `pending`.
A refused `decided` is a failed step, which autopilot already turns into a hold (`hold:
decided <D>: …`), so R8 needs no autopilot code.

**The stop (R5, R6).** In `run_state.loop_state()`, right after `unreviewed` is computed, a
`decision.md` on disk together with `unreviewed` adds one problem to `problems`. Because
`problems` is read before every other branch, the reading is a `stop` and never `handback`,
`precheck` or `done`. The problem matches no reply problem and no park, so its `way` is `rerun`
by the existing rule. `WAYS` and `STEPS` don't change, and neither do the board's copies or
`stop_text()`'s shape. The problem's own words name the real way out, `/sdlc:ship <NNN>`. This
stop is defense in depth. R1 closes the path #369 took, and the stop catches any other path that
writes a builder report after the approver, for example a report written by hand or a future
task. It reads only what the loop already reads: `build_round()`, the review rounds and whether
`decision.md` exists, so no new state file joins `run_state.py`'s list.

**Every way out of the stop** (REVIEW.md, *A state an off-path end leaves*). `/sdlc:ship <NNN>`
by hand reviews the whole diff and stamps `stage: shipped`. After that no build skill reads the
change and `runs/stopped.md` goes with the folder. Nothing else clears it, and that is on purpose:
only a review of the code as it stands can say the late build was read.

**`direct` (R7).** `TASK_STEP["direct"]` already requires `verdicts` to name `direct`, and
`loop_state()` names it only in branches after `elif decision:`, so it can't run once a decision
is in. The test pins this so nobody loosens it while adding a task.

**Skill and README (R9, R10).** The build skill's `decide` step gets a paragraph: once the reading
holds a `decision`, a line the person answers isn't written by the supervisor. They're told that
`/sdlc-factory:decide <NNN>` asks it after handback, where `ask --answered` says `rebuild` or
`ship`. The paragraph gives no bash command, so `allowed-tools` doesn't change. The README's
*Decisions* section and its *loop's states* `stop` row (or the prose under it) say the same, and
name the R5 stop.

**Tests.** The refusal cases go in `tests/test_factory_decisions.py` beside the existing `decided`
refusals, built with its `_change`, `_round`, `_decision` and `_write_ledger` helpers. The stop
and the #369 reproduction go in `tests/test_factory_loop.py` beside the `move`/`decided` cases,
with a stand-in `_claude` that records every call.

## Contracts touched

- **Only the current `decision.md` is ever a run's decision, and an escalated one sent back is
  kept as `decision-<n>.md`, never written over** (AGENTS.md, the factory). The refusal writes
  nothing and archives nothing, and the stop only reads. No new archive path is created, so
  `decision-<n>.md` still means one thing: an ESCALATE sent back by `restart`.
- **`verdicts` decides from the rounds alone and reads no state file but the listed ones**
  (AGENTS.md; `run_state.py`'s docstring). The new stop reads `decision.md`'s existence, which
  `read_decision()` already reads, and the round numbers `loop_state()` already has. The list
  doesn't change, and neither do AGENTS.md or the docstring's list.
- **`STEPS` and the README's table bound every step** (`tests/test_factory_park.py`). No step and
  no `way` is added.
- **A skill's WAIT is unchanged, and every bash command has its rule** (`tests/test_skills.py`).
  The build skill gains prose only, so its WAIT, its `allowed-tools` and its commands stay as
  they are.
- **Autopilot never upgrades, moves, reasks …, and its loop holds what it can't take**
  (AGENTS.md). Untouched. `autopilot.py` is in `[review] sensitive` and isn't edited, and a
  refused step or a stop is a hold by its existing code.
- **`[review] sensitive`.** `landing.py` and `autopilot.py` aren't touched, so the change gets no
  deep review for them. `factory.py`, `run_state.py`, the build skill and the README aren't on
  the list.
- **The landing's `unreviewed` signal** (`land_unreviewed()`) is unchanged. It still compares
  the tree to the last complete round's snapshot.

No invariant needs to change.

## Alternatives rejected

- **Void the decision and run the round again** (keep it as `decision-<n>.md`, gate, review and
  approve anew). Rejected for four reasons. First, `restart_state()` refuses a READY by design,
  and every reader of `decision-<n>.md` (`next_archive()`, `restart_state()`, the board, the
  retrospective's restarts through `factory_records.py`) reads an archive as an ESCALATE sent
  back. A voided READY would be a second meaning, with copies in core to change and pin. Second,
  `agent` would become a step that renames the run's decision, a write no WAIT approves. Third,
  under autopilot it would let a run approve itself a second time on a build no person has
  seen. Fourth, refusing loses nothing: the answer stays in `decisions.md`, an ESCALATE already
  goes back through `restart` with the answers, and a READY whose answer the build doesn't
  follow is what `ask --answered` already sends to `/sdlc:ship`.
- **Bind `decided` to a step in `TASK_STEP`** (`"decided": "decide"`). Rejected: `decided` runs
  right after `move` and `amend` and after an answer ticked in the same dialog. By then `verdicts`
  no longer names `decide`, so the binding would break those flows.
- **Only a `verdicts` stop, with no refusal.** Rejected: the builder session would still run and
  be paid for, and it would change the worktree under a READY, which only a ship by hand could
  then recover. The refusal stops it first, and the stop stays as defense in depth.
- **A new landing signal for a build after the decision.** Rejected: `landing.py` is sensitive,
  and its `unreviewed` signal already reports paths changed since the last complete round. The
  fault is upstream, where the run hands back.
- **Let `/sdlc-factory:decide` run at `stage: build`.** Rejected: its contract is that a run
  still building asks its own questions, and the gap is the supervisor's resume, not the skill
  the answer goes through.

## Verification

- `./check.sh` exits 0: `ruff check` and `ruff format --check` clean, pytest all passed with
  nothing skipped beyond the usual, and `claude plugin validate --strict` reporting no errors.
- `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_factory_loop.py -k
  "decision_is_in or after_a_restart or after_the_decision or 369"` passes, with every test the
  requirements name collected (none deselected by name drift).
- `uv run --group dev pytest -q tests/test_factory_park.py tests/test_skills.py
  tests/test_prompts.py` passes: steps, ways, skill rules and the recorded prompts are unchanged.
- The two `checks.md` sections (R9, R10) exit 0 through `sdlc.py accept`, or through the
  landing's `factory.py accept` for a factory landing.
- The person's, optional and paid: one `/sdlc-factory:build` run on a throwaway change whose
  approver carries a default with `- CONFIRM:`, with that default answered at `handback`. The
  supervisor should say `/sdlc-factory:decide` comes next and run no `decided`, and the landing's
  question should show no build newer than the last review. This needs no requirement: R6 covers
  the mechanism offline.

