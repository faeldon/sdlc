---
id: 760
slug: a-changed-answer-waits-for-its-build
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T23:09Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-15
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-31-15]
---

# 760 — An answer that changes a default already built isn't read as built

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

An agent in a factory run can raise a question with a default, and the build goes ahead on the default. The
builder's report says so on a `- BUILT: D2` line. When the person later answers D2 with something else in
`/sdlc-factory:decide`, that older line still counts, though it says the default was built, not the answer.

So the tool says the change is ready to land. No patch round offers to build the answer, and the landing
shows no `unbuilt` signal. The change can land doing the opposite of what the person chose, and nothing
tells them.

`unbuilt_answers()` in `factory.py`, and its copy `unbuilt()` in `run_records.py`, compare the round of the
`BUILT` line with the round that raised the default. Neither asks whether a builder was ever sent the answer.
693 closed this for a default the approver had settled and the person overturned, but not for one still open
or left for the landing to confirm. Since 693 the builder is asked for a `BUILT` line on each default another
role raised, so the case is now an ordinary one.

- **Moves O6:** no factory change lands against an answer its person gave.

## Outcome

- When the person answers a default with something else after the build followed the default,
  `ask --answered` says `rebuild`, `/sdlc-factory:build` offers the patch round that builds the answer, and
  the landing, `/sdlc:status` and the board show the answer as not built.
- That holds whoever raised the default, the builder included, and whether the `BUILT` line is in a build
  round's report or in a patch round's that wasn't sent the answer.
- It reads as built once a finished patch round was sent the answer and says `- BUILT:` for it, or when a
  builder was sent it during the build, as today.
- An answer given before a restart still reads as built once the rebuilt change's report says `- BUILT:` for
  it. An answer given after that rebuild doesn't.
- A default the person kept or confirmed, a blocking question's answer, a look answered `fix:` and an
  overturned call all read as they do today.
- The factory and `sdlc`'s copy agree on every one of these cases.
- Each changed case has a test that fails on today's code. `./check.sh` passes.

## Adds or removes

It adds one line to a restart's record, naming the answers the rebuild starts from. Nothing on disk says when
an answer was given, so without it an answer the rebuild followed can't be told from one given after it. It
adds no setting, command, question or prompt text. Dropping the `BUILT` line for changed answers altogether
would need no new line, but every restarted change with such an answer would then need a patch round to build
what it already has.

## Affected

- **Area:** how the factory decides whether an answer is in the build
- **Files & components:** `plugins/factory/scripts/factory.py` (`unbuilt_answers()`, `cmd_restart()`,
  `read_restarts()`), `scripts/run_records.py` (`unbuilt()`), `tests/test_factory_decisions.py`,
  `tests/test_modules.py`, and the factory README's *The patch round* and its list of a run's files
- **Downstream:** `ask`, `start`, `land-check`, `/sdlc:status` and the board, which read these two functions
- **Contracts:** `sdlc` and the factory never import each other, and the two copies are pinned by tests; a
  record counts only while the records ledger vouches for it

## Constraints

- When the record can't show that a builder had the answer, the answer reads as not built. The cost of a wrong
  reading is then one patch round, not a change that lands against the person.
- No agent's word alone makes a changed default read as built: the script's own record says the builder had
  the answer.
- A restart's record written before this change still reads. A changed default on it, answered at
  `stage: test`, then reads as not built.

## Approach

1. **Ask for proof the builder had the answer.** In `unbuilt_answers()`, a default whose answer changed no
   longer clears on a `BUILT` line alone, whether from a later round, from its own round
   (`built_after_raise()`) or from a patch round. It clears on a vouched directed or answered record that names
   it, as today, or on a `BUILT` line from a done patch round whose ask record was sent it, the rule 693 already
   applies to an overturned call.
2. **Record what a restart starts from.** `cmd_restart()` adds a line to `build/round-<R>.restart.md` naming the
   changed answers decided by then, vouched like the run's other records. A `BUILT` line in a report of round
   `<R>` or later clears an answer that line names. `read_restarts()` still reads a record without it.
3. **Leave the other lines alone.** Kept defaults, blocking answers, looks and overturned calls keep today's
   rules and their tests.
4. **Make the same edit in `run_records.unbuilt()`**, with the parity tests in `tests/test_modules.py` covering
   the new cases.
5. **Tests first.** The bug's own case (D2 raised in round 1, built in round 2, then answered the other way); a
   builder's own default built in its round; a patch round not sent the answer; a restart with the answer given
   before it, and after its rebuild; and a restart record without the new line. Change what
   `test_unbuilt_answers_reads_both_halves_from_disk` pins only where the rule above changes it.
