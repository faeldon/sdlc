---
id: 264
slug: mend-spent-way-on
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 264 — A stop whose one mend is spent offers a way on that moves the run · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Terms used below. A **reply problem** is a problem of a kind a mend answers, as `loop_state()` and
`land_verdict()` already sort them into `mendable`:
- a missing or failing `## Evidence`;
- a reviewer's verdict lines that disagree;
- an approver's decision lines that disagree, an uncarried default, or an ESCALATE with no reason;
- an arbiter's `verified.md` the script can't read.

A **reask** is one fresh session of that role, for that round, approved by the person, whose reply
is written over the old one.

1. R1. In the build loop, a stop whose problems are all reply problems, where every role that has
   one has already used its mend for the round and has a reask left, names `way` `reask`. The roles
   go in a new `reask` list. It never names `rerun`.
   `test_a_spent_mend_names_reask_not_rerun` in `tests/test_factory_agent.py`, parametrized over
   builder evidence, behaviour evidence, a reviewer's disagreeing verdicts, the approver's
   disagreeing decisions and the arbiter's unread answers, fails if any case names `rerun`. The
   existing assertions that a spent mend gives `rerun` (`test_factory_agent.py` 569, 600, 629, 676,
   1184, and their twins in `test_factory_decisions.py` and `test_factory_loop.py`) change to
   `reask`.
2. R2. If the problems are all reply problems, some roles have a mend left and others have spent
   theirs, the way is `mend`, naming only the roles with a mend left. After that mend, the next
   reading names `reask` for the rest. `test_a_mixed_stop_mends_first_then_reasks` fails if the
   first reading names `rerun` or `reask`.
3. R3. A role gets one reask per build round. Once each role with a reply problem has used its
   reask for the round, and the problems are still all reply problems, the way is `hand`: ship it by
   hand. It is never `rerun` or `reask`. `test_a_spent_reask_names_hand` fails if a third reading
   names any other way.
4. R4. Every other stop keeps its way:
   - `ship` when `HEAD` moved;
   - `parked` for a park past its deadline;
   - `mend` while every problem is a reply problem whose role has a mend left;
   - `rerun` when any problem isn't a reply problem.

   `test_a_spent_mend_beside_another_cause_stays_rerun` (a spent builder mend beside a third red
   gate) fails if the way is anything but `rerun`. The existing tests for `ship`, `parked` and
   `mend` pass unchanged.
5. R5. `factory.py agent <NNN> --task reask --role <role>` works like this:
   - it runs the role's agent in a fresh session (`--session-id`, never `--resume`);
   - the prompt is the role's own task prompt for that round plus the problems the script found in
     its last reply, with a `reask` prompt part for the builder, which has no task prompt that fits;
   - it writes the reply over the file the mend for that role writes;
   - it writes `runs/step.md` as a `mend` of that role (`_record_mend()`), and puts it back if the
     session fails;
   - it tags the cost row's `purpose` as `rerun`;
   - it writes the evidence record for an `EVIDENCE_ROLES` reply, as a mend does;
   - it appends `<role> <round> reask` to `runs/mended`;
   - it never adds its session to `runs/<agent>.sessions`, so the role's next resumed step resumes
     the session that did the work.

   `test_a_reask_runs_a_fresh_session_and_writes_over_the_reply` checks each of these.
6. R6. `agent --task reask` is refused, with no `claude` call and no file written, in each of these
   cases:
   - unless `verdicts` names a `stop` whose way is `reask` and whose `reask` list holds the role;
   - a second time for the same role and round;
   - while `autopilot_running()`.

   `test_a_reask_is_refused_out_of_turn` fails if any case reaches `_claude()`.
7. R7. A reask line never counts as a mend, and a mend line never counts as a reask. `mended()` and
   `landing.land_mended()` read `runs/mended` as they do today and skip `reask` lines; a new
   `reasked()` reads only those lines. `test_mend_and_reask_lines_are_counted_apart` fails if
   either reader counts the other's line.
8. R8. At landing, `land_verdict()` uses the same rule (R1–R4) against the landing round's own
   allowance (`<role> land-<n>` and `<role> land-<n> reask`), which is separate from every build
   round's:
   - `mend` while a mend is left;
   - then `next` `reask`, with its `reask` roles;
   - then `stop`, whose problems end with one naming `/sdlc:ship NNN` as the way.

   `factory.py agent <NNN> --task land-reask --role <role>` follows R5 and R6 for the landing: the
   reply goes under `reviews/land-<n>/`, the landing step recorded is `mend`, and it is refused
   unless `land-verdicts` names `reask` for the role. `test_a_landing_round_reasks_once_then_stops`
   in `tests/test_land.py` checks all of this.
9. R9. A train whose landing reading names `reask` stops its loop. It never ejects the change for
   it, and never runs `land-reask` itself (`RUN_STEPS` gains no entry). `_run_plan()` gives a stop
   whose:
   - reason names the change, each role, and that a fresh session is a paid run, behind the
     person's prompt;
   - `way_on` names `factory.py agent NNN --task land-reask --role <role>` then rerunning
     `/sdlc-factory:land`, or leaving the change out.

   `test_a_train_stops_at_a_reask_and_never_ejects_for_it` in `tests/test_train.py` fails if the
   loop ejects, or runs any `agent` command.
10. R10. `WAYS` and `WAYS_WHY` gain `reask` and `hand`, and `STOPPED_RE` reads both beside the four
    it reads today. The change is in `factory.py` and in `factory_records.py`'s copy, which
    `tests/test_modules.py` pins. The `NEXT:` lines say:
    - `reask`: rerun `/sdlc-factory:build {id}` to ask the agent afresh, once, or
      `/sdlc:ship {id}`;
    - `hand`: only `/sdlc:ship {id}`, never `/sdlc-factory:build`.

    `test_stop_text_writes_every_way` in `tests/test_factory_loop.py` (the `set(WAYS)` assertion
    widened) fails if a way has no sentence, if `hand`'s text names `/sdlc-factory:build`, or if a
    record holding an old `rerun` no longer reads.
11. R11. `sdlc.py`'s `FACTORY_STOP_NEEDS` gains `reask` ("rerun to ask an agent afresh") and `hand`
    ("ship it by hand"). `mend_running()` treats a `reask` stop like a `mend` stop, so a card being
    reasked shows it mending, not waiting on the person. `tests/test_sdlc.py`'s needs table and a
    `tests/test_board.py` card test fail if either way shows the old `rerun` words or a generic
    `read runs/stopped.md`.
12. R12. `start --for build`, on a change whose reading names a `reask` stop, gives `reask`
    (`round`, `roles`), and its `question` and `preview` name each role's reask as one fresh paid
    session. With no such stop, `start`'s output is unchanged.
    `test_start_names_a_reask_in_its_question` fails if the question omits a role or a run without
    one gains the field.
13. R13. The build skill's Step 3 runs a reask only on a rerun whose `start` gave `reask`, after the
    yes and before step 2, as it clears an expired park. It runs
    `factory.py agent <NNN> --task reask --role <role>` for each role, with a matching
    `allowed-tools` rule (`tests/test_skills.py`). Its `stop` section names `reask` and `hand` in
    place of "verdicts then names that stop `rerun`".
    `test_only_build_and_land_name_a_reask` fails if any skill but `build` names `--task reask`, any
    skill but `land` names `--task land-reask`, or `autopilot.py` names either.
14. R14. The land skill's *Resuming* handles a reading whose `next` is `reask`. It asks the person
    in an `AskUserQuestion` dialog with three answers: ask the role afresh (a paid session), leave
    the change out (`train --eject`), or stop the train (`train --stop`). It runs only the command
    chosen, then the loop as before. `test_only_build_and_land_name_a_reask` also fails if the land
    skill's *Resuming* doesn't name `--task land-reask`.
15. R15. The factory README's account of a stopped run names every key of `WAYS`.
    `test_the_readme_names_every_way` in `tests/test_factory_docs.py` fails if a way is missing.

## Design

**One rule, two readers.** `run_state.loop_state()` and `landing.land_verdict()` already keep
`mendable` by role and drop the roles `runs/mended` names. The change keeps a copy of `mendable`
before that drop (`owed`), then reads three sets:
- `left`: roles with a mend left;
- `spent`: roles whose mend is used but whose reask isn't (`reasked()`);
- `done`: both used.

Each reader picks its way in this order:

1. `HEAD` moved → `ship` (build loop only, as today).
2. Every problem is in `left`'s problems → `mend` (`out["mend"]` = `left`'s roles), as today.
3. Every problem is a reply problem (in `owed`) and `left` holds any role → `mend`, naming `left`'s
   roles (R2).
4. Every problem is in `owed` and `spent` holds any role → `reask` (`out["reask"]` = `spent`'s
   roles) (R1). For the landing this is `next: "reask"`, beside `mend`.
5. Every problem is in `owed` → `hand` (R3). For the landing this is `stop`, with one problem added
   that names `/sdlc:ship NNN`.
6. The park case → `parked`, as today.
7. Otherwise → `rerun`, or the landing's `stop` (R4).

The order matters. A role with a mend left is always mended before anyone is asked for a paid
session. A stop with a cause a person can fix stays `rerun`, because that cause has to be fixed
whatever the agent says.

**The record.** A reask is recorded in `runs/mended` as `<role> <round> reask`, or
`<role> land-<n> reask` for the landing. `mended()` splits on the first space and wants digits, so
it already skips these lines. `land_mended()` matches `land-<n>` exactly, so it does too. A new
`factory.reasked(folder)` and `landing.land_reasked(folder, n)` read only the `reask` lines. Old
records hold no `reask` lines, so they read as before. `verdicts` reads no new state file.

**The command.**
- `TASKS` gains `reask` and `land-reask`, and `LAND_TASKS` gains `land-reask`.
- `TASK_PURPOSE` maps both to `rerun`, the purpose that already means "the same task, same round,
  again". So no new purpose enters `PURPOSES`, `WASTE` or `factory_records.py`'s copies.
- `LAND_TASK_STEP` maps `land-reask` to `mend`.

`cmd_agent()` checks the refusals of R6 before anything is written, alongside the existing mend
checks. Then it plans the prompt:
- **Reviewers:** a behaviour check that owes evidence already runs fresh on its mend. A reask
  reuses that branch of `_task()`, with the `review` prompt and the problems found.
- **Approver:** the `approve` prompt plus the matching `mend` part.
- **Arbiter:** the `arbitrate` prompt plus `mend`'s `arbitrate` part.
- **Builder:** a new `reask` prompt file, with `PROMPT_PARTS` entries that `_prompt_file()`
  checks. It tells the builder to read its round's report and the worktree as it stands, run what
  the report's claims rest on, and give the report again with its `## Evidence`. It never says to
  build anything new.

The session is new (`uuid4`, `--session-id`) and is never appended to `runs/<agent>.sessions`. The
reply target, `_record_mend()`/`_unrecord_mend()`, the evidence record and the `runs/mended` line
follow the mend's path in `cmd_agent()`.

**What the person sees.**
- `stop_text()` already writes `STOPPED:`, `NEXT:` and the `WAYS_WHY` sentence for any key, so the
  new keys need only their entries.
- `factory_records.read_stop()` reads them once `STOPPED_RE` (both copies) lists them.
- `status` and the board get their words from `FACTORY_STOP_NEEDS` and the `NEXT:` line.
- `mend_running()` accepts `way` `reask`, so a reask in flight within the agent's timeout reads as
  mending. The board needs no code beyond what `needs_of()` and the record give it.
- `WAYS_WHY["reask"]` says the reply still won't read after its mend, that a rerun of
  `/sdlc-factory:build` asks the role once more in a fresh session (a paid run, behind its
  question), and that `/sdlc:ship` is the other way.
- `WAYS_WHY["hand"]` says the mend and the fresh session were both used, no rerun can change the
  reply, and ship by hand reviews the change afresh.

**The build skill.**
- `start --for build` at `stage: build` calls `run_state.loop_state()`. When it reads
  `stop`/`reask`, `start` adds `reask` and one clause to `build_question()` and `build_preview()`.
  The existing single WAIT then approves the reask with the rerun. The skill gets no second WAIT.
- Step 3 gains one paragraph next to the expired park's: for each role in `start`'s `reask`, after
  the yes and before step 2, run `agent --task reask --role <role>` in the background, then step 2
  as usual.
- During a run, a `reask` or `hand` stop is reported and left, like any stop. The skill never runs
  a reask that `start` didn't show.

**The train.**
- `_train_step`'s landing-round loop: on `verdict["next"] == "reask"`, return
  `done("reask", name, verdict=verdict)` instead of ejecting.
- `_run_plan()` gains an explicit `reask` branch that returns `stop(...)` with R9's words, as
  `accept` does for checks not cleared.
- The land skill's *Resuming* gives the person the choice (R14). After a `land-reask`, the loop
  reads the round again: it passes, mends nothing (the allowance is spent), or ejects with
  `cause` `review` and the `/sdlc:ship` problem.

**Autopilot.**
- The `stop` branch in `autopilot.py` already holds any stop that isn't `mend`. A `reask` or
  `hand` stop is held, with no new code.
- The mixed case of R2, a hold today, now runs autopilot's existing `mend`, which is "mend while a
  mend is left".
- `agent` refuses `reask` and `land-reask` under `autopilot_running()` (R6). A train that autopilot
  runs stops at a landing `reask` like any person's step (R9).

**Edge cases.**
- A reask whose session fails files no reply and no `runs/mended` line, so the reask is still left
  and the next rerun can ask again. This matches a failed mend.
- A restart's or upgrade's new round counts its mends and reasks from zero, as mends already do by
  round.
- A builder reask writes over `build/round-<N>.md`, as its mend already does.

## Contracts touched

- **No agent edits another agent's reply, and the supervisor never writes one** (AGENTS.md, *The
  factory*). The new reply comes from a fresh session of the same role, written by `cmd_agent()`
  as every reply is. No skill text writes or patches a reply. The build skill's "never write the
  evidence or the verdict yourself" stays.
- **`verdicts` decides from the rounds alone and reads no state file but `runs/mended` and the
  vouched `runs/parked.md`.** Unchanged: reasks are lines in `runs/mended`, read by the same file's
  readers.
- **The one stop a run mends, once a round for each role, a landing round counting as its own.**
  Kept as stated. This change adds a second, separate allowance behind the person's yes: one reask
  per role per round, the landing's counted apart. **AGENTS.md's paragraph gets a sentence saying
  so.** This is a doc edit that follows the design, not a policy change: the mend's own bound is
  unchanged.
- **Autopilot never upgrades a change, moves a requirement, runs cases, …** It never reasks
  either, which the script enforces (R6) and R13's test pins. **AGENTS.md's autopilot list gains
  "or reasks an agent".** This tightens the policy and loosens nothing, but it is a line in the
  policy doc, so the person sees it here.
- **`train --run` takes `RUN_STEPS` and no other command.** Unchanged: `land-reask` is not a run
  step, and the loop stops at it (R9).
- **Every WAIT is one per skill, asked in a dialog with its preview.** The build skill's reask is
  approved by its existing WAIT, `start`'s question and preview widened (R12).
- **The land skill's resume dialog is not a WAIT.** It is an `AskUserQuestion` like build's
  `decide`, and it writes nothing before its answer.
- **Core's copies of a run's records live in `scripts/factory_records.py` alone, pinned.**
  `STOPPED_RE` changes in both copies in this change, and `tests/test_modules.py` holds them
  together. `FACTORY_STOP_NEEDS` stays in `sdlc.py`, where it is today.
- **The scripts run on Windows.** Every new write (`runs/mended`'s line) uses
  `open(..., newline="\n")` with `encoding="utf-8"`, as the mend's does. Tests that stand in for
  `_claude()` by monkeypatch, not the shebang fixture, are marked `portable`.
- **Paid runs are the person's.** A reask is a paid session. It runs only after the build WAIT's
  yes, which named it, or after the land resume dialog's choice. It never runs from `check.sh`, a
  test or autopilot.

## Alternatives rejected

- **Make a plain rerun start the fresh session by itself.** This would put a paid session behind
  no question that names it. And with no bound it would loop on a role that can't answer in shape.
- **Name `ship` the only way after a spent mend.** This is honest, but it ejects correct changes
  from trains, which is the 254 case. The intent asks for a way that moves the run, and one fresh
  session usually clears a reply that went wrong once in shape.
- **Reuse the `ship` way for "ship it by hand".** `ship`'s record says an agent committed. The
  board and `status` would tell the person to read a commit that doesn't exist. `hand` is its own
  word.
- **A separate `runs/reasked` file.** This would widen the list of state files `verdicts` reads,
  which AGENTS.md states as an invariant. A suffixed line in `runs/mended` is invisible to the old
  readers.
- **Resume the role's own session for the reask.** The mend already did that and failed. A fresh
  session is the part that differs.
- **Unbounded or configurable reasks.** Each is paid, and a role that fails twice in shape points
  at the prompt or the agent, not at chance. One per round, then `hand`. A `[factory]` key can come
  later if the figures show a second reask clears stops.
- **Let the landing share the build round's count.** The landing's reply is a different round on a
  rebased change. Mends already keep the two apart (`land_mended()`), and sharing would make a
  landing stop that had a reask in the build go straight to `hand`.
- **A new skill or command, `/sdlc-factory:reask`, with its own WAIT.** This adds more surface for
  one step. The build skill's rerun and the land skill's resume are where the person already is
  when a stop asks for them.

## Verification

- `./check.sh`: ruff check, the format check, the full pytest run and
  `claude plugin validate --strict` all pass.
- `uv run --group dev pytest -q tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_park.py`:
  every way test passes. No assertion of `rerun` is left for a stop whose problems are all reply
  problems.
- `uv run --group dev pytest -q tests/test_land.py tests/test_train.py`: the landing reask and the
  train's stop pass.
- `uv run --group dev pytest -q tests/test_sdlc.py tests/test_board.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py`:
  the needs table, the card, the pinned `STOPPED_RE` copy, the skills' rules and the README pass.
- `uv run --group dev pytest -q -m portable`: green, for CI's Windows job.
- **The person's:** on a host change stuck on a mend-spent stop, rerun `/sdlc-factory:build NNN`.
  Healthy behaviour:
  - the question names the reask;
  - after the yes, one fresh session of the role runs and its reply is written over the old one;
  - the run goes on, or stops with way `hand`, which the board shows as "ship it by hand".

  This is a paid run, so it is never a requirement's check. Likewise a train stopped at a landing
  `reask`: rerunning `/sdlc-factory:land` shows the three-way dialog, and choosing the reask runs
  one `land-reask` and then the loop.

