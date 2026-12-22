---
id: 523
slug: lifecycle-tables
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 523 — The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The requirements come in five phases, built and reviewed in this order: the harness, the deploy, the
train, the stages, the docs. Each phase leaves `./check.sh` green on its own. "The table" in a phase
is that phase's declaration in `scripts/run_records.py`. `None` is no record, as in
`PATCH_LIFECYCLE`, and is never listed among a table's states.

**Phase 1: one harness**

R1. The checks in `tests/test_patch_lifecycle.py` that aren't about patch rounds move to a shared
helper, `tests/lifecycles.py`: a table is well formed, each command makes its declared moves and no
other, every reader has a cell for every state, every reader says what its cell does, and a source
scan finds readers left out. The patch round's tests run on the helper with `PATCH_LIFECYCLE`
unchanged. The helper's own tests give it a sample table and show it fails on each of these: an
undeclared state in a transition, a declared transition never reached, a move not declared, a missing
cell, and an unlisted reader.

R2. For every table in `run_records.py`, `PATCH_LIFECYCLE` included, a test fails when a transition
or a guard names a state the table doesn't declare. It also fails when a transition's command is one
neither script registers with the flags it names, `by hand` aside. The test finds the tables by their
`_LIFECYCLE` suffix, so a new one is never skipped.

**Phase 2: the deploy**

R3. `DEPLOY_LIFECYCLE` declares the states `running`, `deploying`, `stopped` and `waiting`.
`deploy_state(entry, held)` beside it gives the state from a deploy record's entry and whether its
lock is held. A test fails when any declared state, built as a real record and lock, reads as another,
or when an entry in a state the plugin doesn't write reads as anything but its own word.

R4. The table declares each transition of a landed change's deploy (Design, *The deploy*). A test
runs `close` and `deployed` on a change in each state and fails when a move it sees isn't declared, a
declared move is never seen, or an undeclared pair changes the state.

R5. Every Python function that reads a deploy's state is listed with a cell for each state, and a
test asks each one and fails when its answer isn't its cell. A source scan fails on a reader not
listed.

R6. `_open_deploys()` takes the states in which another change's deploy lets a close go ahead from
the table's `closes`, which holds `None` alone. A test fails when `close`, or `close --check`, of a
shipped change is refused in any other set of states. It also fails when an entry in an undeclared
state lets the close through, when a dropped change is held, or when adding a state to `closes`
changes nothing.

**Phase 3: the train**

R7. `TRAIN_LIFECYCLE` declares the train's states, `under way` and `running`, and `MEMBER_LIFECYCLE`
each member's, `live`, `landed` and `ejected`. `train_state()` and `member_state()` beside them give
the state from the train's state and its run lock. A test fails when a declared state, built as a real
state file and lock, reads as another.

R8. Both tables declare their transitions (Design, *The train*). A test runs each command on a train
in each state and fails on an undeclared move, a declared move never seen, or a state changed by an
undeclared pair.

R9. Every Python function that reads the train's or a member's state is listed with a cell for each
state, or as one that passes the state on or schedules the next step, with why. A test fails when a
reader's answer isn't its cell, and a source scan fails on a reader not listed.

R10. `train --begin` takes the states it may start from from the train table's `begins`, which holds
`None` alone. A test fails when it begins in any other state, or refuses in `None`.

R11. **A guard fixed.** `start --for build`, `patch` and `restart` refuse a change that is live in a
train, reading the member table's `builds`. The refusal names the train and the way on: finish it with
`/sdlc-factory:land`, or `train --stop`. Nothing is written. A test fails when any of the three goes
ahead on a live member, or refuses one that is ejected or in no train for this reason.

**Phase 4: a change's stages**

R12. `STAGE_LIFECYCLE` declares the eight stages in today's order, and `sdlc.py`'s `STAGES` and
`factory.py`'s `STAGES` are read from it. A test fails when a stage's name or order differs from
`plan, spike, design, build, test, ship, shipped, dropped`, or the factory's from
`plan, design, build, test`.

R13. These checks read their stages from the table, and `STARTS`, `HOLDS` and `UPGRADE_FROM` hold no
list of their own: where a build starts (`start`, `fresh`), a patch round opens, a restart or an
upgrade begins, a hold stands, a precheck runs, a spec or plan is owed (`vet`, `artifact_gaps()`), a
landing takes a change (`_land_readiness()`, `ready()`), and close takes one (`_close_refusals()`). A
test fails when one of those functions compares a stage with a literal list, or doesn't follow a
stage added to its guard in the table.

R14. The table declares every transition of a change's stage (Design, *The stages*), `spike`'s
included, one row for each stage it is entered from and left to. A test runs `new`, `stage`,
`upgrade`, `restart`, `ship`, `drop` and `close` on a change in each stage, and fails on an undeclared
move, a declared one never seen, or a stage changed by an undeclared pair. Each `by hand` row is
checked as the edit it is: `vet` accepts the stage it sets.

R15. **A guard fixed.** `factory.py stage` refuses a move the table doesn't declare, naming the stage
the change is at and the stages it may go to, and leaves `intent.md` and `runs/ready-waits.jsonl` byte
for byte as they were. Setting the stage a change is already at still works, for a rerun. A test fails
when a change at `shipped` or `dropped` is moved, or when a move the build skill or autopilot makes is
refused.

R16. **A guard fixed.** `sdlc.py ship` refuses a dropped change before its first write, naming
`/sdlc:close`. A test fails when a dropped change is stamped shipped.

R17. Every Python function that decides by a change's stage is listed in one of three ways: with a
cell for each stage that a test runs, when it is a guard or gives what `status` or the board shows; by
which stages its source names and which it doesn't, when it only asks whether the stage is one of a
few; or as passing the stage on, with why. A source scan fails on a function not listed, and when the
stages a function names differ from its entry. So a stage added to the table fails until every entry
says what it does there.

R18. Each guarded step in R13 is run on a change in every stage, and a test fails when the stages it
refuses aren't exactly those its guard in the table leaves out.

**Phase 5: the docs**

R19. `docs/PROCESS.md` has a *Lifecycles* section with one state diagram for each table,
`PATCH_LIFECYCLE` included, under a line saying what puts it in each state. Each diagram's text is
drawn from its table by `tests/lifecycles.py`. A test fails when a table and its diagram differ and
prints the diagram the doc should hold, and fails when a table has no diagram.

R20. `docs/CONTRIBUTING.md`'s *A patch round's states* becomes one section on all the tables: where
each is, how to add a state, and which test asks for what. `AGENTS.md` and the factory README name
the tables where they describe these states. Checked by a `checks.md` section,
`the docs name each table`.

R21. `run_records.py` stays pure, `closing.py`, `landing.py` and `train.py` keep their placement
rules, and no name is defined both there and in a factory script. The existing tests in
`tests/test_modules.py` pass with no exception added.

## Design

### Where the tables live

All of them go in `scripts/run_records.py`, beside `PATCH_LIFECYCLE`. Both scripts already load that
module, and `closing.py`, `board.py`, `landing.py` and `train.py` reach it through their bindings, so
no table needs a pinned copy. Beside each table sits the one pure function that gives its state from
values the caller has read. The module still runs no git and tries no lock: the caller reads the
record, tries the lock with today's function, and passes both in. The stage needs no such function,
since `stage:` is the state.

`sdlc.py` defines `STAGES` near its top and loads `run_records` much later, so the load moves above
`STAGES`. `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM` keep their names, which `AGENTS.md` cites, and
take their values from the table.

A table is a dict of `states`, `transitions` (from, to, command) and its guards. A guard is a key
naming the step, holding the states in which that step may go ahead, as `lands` does. Listing what is
allowed means a state nobody thought of is refused.

### The deploy

The record's `deploying` covers two situations today, told apart by the lock: a close is running the
deploy, or a close ended before it finished. `deployed` refuses only the first, and each reader says
something different for the two, so the table declares both. `running` is a `deploying` entry whose
lock is held, and `deploying` is one whose lock is free. What the record holds doesn't change.

| From | To | Command |
|---|---|---|
| `None` | `running` | `close` |
| `None` | `stopped` | `close` (its lock couldn't be taken) |
| `running` | `None`, `stopped`, `waiting` | `close` |
| `running` | `deploying` | `close` (it ended before the deploy did) |
| `deploying` | `running` | `close`, run again |
| `deploying`, `stopped`, `waiting` | `None` | `deployed` |

`close` makes several moves in one run. The harness therefore records the state at each write of the
record as well as at the end, and checks each step of that trail against the table.

`_open_deploys()` keeps its wording and its two calls, one before the merge and one under the lock.

### The train

There are two tables, because two things are guarded: a second train waits on the train, and a
build on a member.

| Train: from | To | Command |
|---|---|---|
| `None` | `under way` | `train --begin` |
| `under way` | `running` | `train --run` |
| `running` | `under way` | `train --run` (it stopped), `train --cancel` |
| `running` | `None` | `train --run` (nothing was left) |
| `under way` | `None` | `train --stop`, `train` (nothing was left) |

| Member: from | To | Command |
|---|---|---|
| `None` | `live` | `train --begin` |
| `None` | `ejected` | `train --begin` (it couldn't be brought up to date) |
| `live` | `landed` | `land --close` |
| `live` | `ejected` | `train --eject` |
| `live` | `None` | `train --stop` |
| `landed`, `ejected` | `None` | `train --stop`, `train` (the train ended) |

*Stopped* and *done* are how a train ends, not states: both remove its state file, and no record says
which it was. *Put back* is what an ejection and a `--stop` both do to a branch. It is read from git
(`put_back()`, `_unlanded_shipped()`), with or without a train, so it appears in the `shipped` cells
of the stage readers.

`train --cancel` returns while the step in flight goes on, so its move is seen when the loop ends.

The functions that choose the train's next step are listed as schedulers, with no cells: the intent
leaves them out.

R11 closes a gap. A change live in a train is at `test` or `shipped` with its landing commit made, so
today `start` offers it a patch round and `patch` opens one under the landing. The check goes where
the three commands share a reading, before anything is written. An ejected change is no longer live,
so the usual path from an ejection to a patch round is untouched.

### The stages

| From | To | Command |
|---|---|---|
| `None` | `plan` | `new` |
| `plan` | `design`, `build` | `stage`, by hand |
| `design` | `build` | `stage`, by hand |
| `build` | `test` | `stage`, by hand |
| `test` | `ship` | by hand |
| `build` | `plan` | `upgrade` |
| `test` | `build` | `restart` |
| `plan`, `design`, `build`, `test`, `ship` | `spike` | by hand |
| `spike` | `plan`, `design`, `build`, `test` | `stage`, by hand |
| `spike` | `ship` | by hand |
| every stage but `shipped` and `dropped` | `shipped` | `ship` |
| every stage but `shipped` and `dropped` | `dropped` | `drop` |
| `shipped`, `dropped` | `None` | `close` |

`write-spec` isn't in the table. It moves no stage; it only refuses off a Tier 2 at `plan`.

`spike` has one row per stage, written once as a loop over the open stages, so the harness needs no
wildcard. Nothing records which stage a spike came from, so "back to the one it left" stays a
sentence in the docs, not a check.

A hand-built change ships from whatever stage its line says, since nothing moves that line between
`plan` and `shipped`. So `ship` from every open stage is declared, as it works today.

The guards are `starts`, `holds` (both by tier and stage), `patches`, `prechecks`, `owes_spec`,
`owes_plan`, `lands` and `closes`. Where a restart or an upgrade may begin is read from their
transitions, with `upgrade`'s own start at `plan`, which moves no stage, declared beside them.

R15 and R16 are the two gaps found here. `cmd_stage()` checks only the stage it is asked for, so it
can take a shipped or dropped change back to `build`. `cmd_ship()` never reads the stage, so it can
stamp a dropped change shipped.

### The tests

There is one file for each lifecycle: `tests/test_patch_lifecycle.py`, `test_deploy_lifecycle.py`,
`test_train_lifecycle.py` and `test_stage_lifecycle.py`. Each holds its fixtures and its cells, and
calls the helper for the rest. A lifecycle's repo is built once for its file and copied for each case.
Steps run in process, as `tests/in_process.py` already does for the train.

The scan reads Python only. The board's page takes what `board.py` gives it, and its own tests stay as
they are.

The diagrams are Mermaid `stateDiagram-v2` blocks, so the test that counts three `flowchart` loops
still holds. Moves to one state by one command from three or more states are drawn as one arrow from a
node naming them, which keeps the stages readable.

### Edge cases

- **An unknown state** in a deploy record, from an older plugin: read as its own word, holds every
  other close, and `deployed` still clears it.
- **No readable `stage:`**: reads as `None`, and every guard refuses it as today.
- **A train's state file that won't read**: `None`, as `read_train()` gives.
- **A loop that has removed the train but still holds its lock**: `None`, and `--begin` still refuses
  on the lock until the loop exits.

### Boundaries

- **Always:** derive the state on each read; name every guard fix in the build report.
- **Ask first:** any guard fix beyond R11, R15 and R16 that a test turns up, if it refuses something a
  skill does today.
- **Never:** store a state, rename a stage, change what a record holds, add a command or a config key,
  or turn the build loop's or the train's next step into a table.

## Contracts touched

- **`run_records.py` is pure** (*Modules loaded by path*): the tables are constants and the state
  functions take what the caller read. No git, no lock, nothing bound in.
- **Placement in `closing.py`, `landing.py` and `train.py`**: no function moves in or out. Each edit
  there replaces an inline list with a read of the table. All three are `[review] sensitive`, so the
  change is reviewed at full depth.
- **`factory.py` never imports `sdlc.py`**: both read the tables from the module they already share.
- **Closing**: the lock order, the rerun that resumes, and the deploy that runs at most once stay as
  they are. Only where `_open_deploys()` and `_close_refusals()` get their states changes.
- **Tiers and stages**: `STAGES` keeps its values and order, since history holds them. `vet` requires
  the same files at the same stages.
- **Autopilot**: its steps make only declared moves, so R15 refuses none of them, and it never opens
  a patch round, so R11 doesn't reach it.
- **Skills**: no `SKILL.md`, WAIT or `allowed-tools` rule changes. The three new refusals reach the
  person through the refusals the skills already report.

No invariant needs to change.

## Alternatives rejected

- **A state machine that runs the transitions.** It would store a second copy of the truth that could
  disagree with the records. A table that only declares can't.
- **Removing code instead of adding tables.** The inline lists do go, but dropping them without a
  declaration leaves the readers as the only record of what each state means, which is what let the
  patch round's guard ask about the wrong states.
- **Each table beside its reader, with pinned copies.** The deploy's readers are in `sdlc.py`, the
  train's in both scripts. One shared module avoids the copies.
- **The deploy alone, with the train and stages as later changes.** The supervisor advised it, since
  the train is the most complex and all three touch sensitive files. The person chose one change. The
  phases keep each review round to one lifecycle.
- **One table for the train and its members.** A train under way can hold a landed member and a live
  one, so one state can't say both.
- **`stopped`, `done` and `put back` as train states.** No record holds the first two, and the third
  is true of a branch, not of a train.
- **A wildcard for `spike`.** Every reader of the table would need a special case for one row.
- **A run cell for every function that names a stage.** There are dozens, most asking only whether a
  change is closed. Running each in eight stages would cost minutes for answers its source already
  shows.
- **Tables for `verdicts`' `next` and the train's next step.** They choose from many inputs, so a
  table would become an engine.
- **Leaving `factory.py stage` as it is and declaring every pair.** The table would then say a dropped
  change may go back to `build`, which nothing intends.

## Verification

Run unattended:

- `./check.sh`: green.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_patch_lifecycle.py
  tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py
  tests/test_feature_map.py tests/test_modules.py`: all pass.
- The same four lifecycle files with `--durations=15`, and the whole suite's time before and after.
  The build report gives both. The suite should grow by seconds; a file that adds more than about
  half a minute of test time gets its fixtures shared further.
- For each guard in the tables, take one state out, run its test and see it fail on its assertion,
  then put it back. The build report lists them.

The person's:

- Look at the five diagrams in `docs/PROCESS.md` as GitHub renders them, the stages' most of all.
- No paid run is needed: no skill or case changes.

