---
id: 611
slug: untold-pipes-never-pass
tier: 2
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T12:58Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-26-42
depends_on: []
serves: [O6]
origin: self
fixes: [2026-12-26-42]
---

# 611 — An untold piped run never passes a red producer, and command-run's capture edges close

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The review of 607-piped-runs-count-as-evidence found one hole in how the evidence judge reads a
piped run, and four edges in the capture 607 added. All five are in the code 607 just landed.

**Bug 2026-12-26-42 (severity med), from 607's F9.** Two ways a red producer still passes:

- `_expected_run()` (`plugins/factory/scripts/evidence.py`) takes the latest run whose exit is
  told, and an untold run "never outranks one that tells". So an earlier green `pytest -q`
  outranks a later `pytest -q 2>&1 | tail -5` whose stage exits weren't recorded. If the code
  changed between the two runs and the later pytest went red, the citation still passes on the
  earlier green.
- A cited pipe that isn't the call's final pipeline (`pytest -q | tail -5 && ruff check . | tail
  -1`, citing `pytest -q | tail -5`) is judged by its last stage, `tail`, which exits 0.

Both pass a red pytest, at HEAD and with 607's diff. 607 narrowed the first only where stage exits
exist.

**Nit 2026-12-26-38.** `cmd_command_run()` (`plugins/factory/scripts/factory.py`) calls
`tool_command()` for every Bash call told a stage file. `tool_command()` raises `ValueError` on an
eval word `shlex` can't close (an ANSI-C `$'…'` quote), so the agent's command never runs. It
should call it only once a capture would follow.

**Nit 2026-12-26-39.** `staged_calls()` hands out readable stage lines in order. A run that errexit
stopped before its capture, or one that left only its key, can take the next run's line, or a
sub-agent's, when the exits agree. Then a whole-pipe citation of the later run passes on a red
producer.

**Nit 2026-12-26-40.** `staged_calls()` leaves only `_refused()` calls out of `want`. A call a
`PreToolUse` hook refused (`_hook_refused()`) never reached `command-run` either, so it still costs
its rerun the stage line.

**Nit 2026-12-26-41.** `READING_RE` reads only the first option word after `set`, so `set -e -v`,
`set -x -v`, `set -euo pipefail -o verbose` and `shopt -o -s verbose` still get a capture that bash
echoes to stderr.

- **Moves O6:** the evidence judge is what lets a factory run go on without a person reading every
  claim. A citation that passes on a red producer is a false green the person never sees.

## Outcome

- A citation whose latest run is piped and untold never passes on an earlier told run of the same
  command: it is refused with the words that say to run it unpiped, as a piped run with no stage
  exits is today.
- A cited pipe that is not its call's final pipeline is judged by its producer's own exit when the
  stage exits tell it, and refused otherwise; never by its last stage.
- A Bash call whose eval word `shlex` can't split runs as written, uncaptured, and its citation is
  judged as a call with no stage exits.
- A run that wrote no stage line never takes another run's line.
- A call a hook refused costs no rerun its stage line.
- `set` and `shopt` with a verbose option anywhere in their words get no capture.
- Each is pinned by a test that fails on today's code, and `./check.sh` passes.

## Adds or removes

It patches the judge's choice of run and four edges of 607's capture, and adds no new mechanism.
Removing the capture wouldn't do instead: the capture is what lets a piped run count at all.
Removing "an untold run never outranks one that tells" in favour of "the latest run decides"
is the likely shape for the first part of the bug.

## Affected

- **Area:** the factory's evidence judge and its Bash capture.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_expected_run()`,
  `staged_calls()`, `READING_RE`, the pipe-in-a-chain reading), `plugins/factory/scripts/factory.py`
  (`cmd_command_run()`), and `tests/test_evidence_record.py` and `tests/test_machine.py`.
- **Downstream:** every factory run's `verdicts`, which reads the evidence records. A citation that
  passed before may now be refused and mended, which costs a mend round but never a false green.
- **Contracts:** the factory's evidence rules: a record is a verdict only while the script vouches
  for it, and a cited command must have run as written with the exit the citation expects.

## Constraints

- No citation that passes today on a green producer's own told exit may start failing.
- `command-run` must never stop an agent's command from running: a capture that can't be built is
  skipped, not an error.
- The words a refusal is said in stay in `evidence.py`'s constants, so `mend_causes()` still reads
  them back.

## Open questions

- ~~Should a later untold piped run refuse the citation outright, or should the judge fall back to an
  earlier told run only when nothing changed in the worktree between them?~~ Resolved: refuse
  outright (spec R1); the record can't say what changed between calls.
- ~~For a cited pipe inside a chain with no stage exits, is "refused, run it unpiped" the right
  words, or does it need its own cause for `mend_causes()`?~~ Resolved: the existing piped words,
  mapped to `part-run` (spec R3); no new cause.
