---
id: 566
slug: size-commands-by-kind
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-25T03:56Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-11
depends_on:
serves: [O3]
origin: self
---

# 566 — Size each agent command by its own kind, not one shared estimate

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Every Bash command an agent runs goes through `factory.py command-run`, which holds it in the
machine pool by `command_hold()` with the step `command`. Admitted by measured fit, it reserves the
cores `machine_pool.measured_cores()` gives for `("command", level)`: the 90th percentile of that
key's last `HISTORY_ROWS` (20) rows in `MACHINE_HISTORY`. One key covers every command, so a quick
`ruff check` or one test file reserves what a full `pytest -n auto` run used, and two agents'
commands at once look like the whole machine to `_cpu_busy()`, which takes the larger of the load
and the cores every live hold declares.

Seen 2026-12-25: of the last 79 agent commands in the history, the median used 0.9 cores, the 90th
percentile 2.4 and the 95th 10.3, yet each command reserved 10.1. 564's builder held 10.1 cores for
a command that had just started, so 565's builder's next command waited as "cores busy" (10.1 +
10.1 over 18 cores) while the load was 6.3; behind 563's landing gate, five of 554's round-2
reviewers and 565's builder each waited reserving 10.1; 554's builder had commands refused after
waiting 5 minutes each (`COMMAND_WAIT`). And `status` and the board say "cores busy" for a wait on
reserved cores, which reads as load the person can't find in `top`.

## Outcome

- A command that runs the whole suite (`./check.sh`, `factory.py check`, or `pytest` given no test
  path or more than one worker by `-n`) is measured and admitted under a key of its own, apart from
  every other command, so a small command reserves what small commands have used and a full run
  what full runs have used. A test pins the classification on each of those shapes and on a
  single-file `pytest -n 1`, `ruff check` and `git status`.
- With no history yet for a kind, it is admitted by the fixed weight exactly as a command with no
  history is today; the existing `command` rows keep counting for the full-suite kind, so the one
  that needs the conservative estimate keeps it from the first run.
- Replaying 2026-12-25's history through the new keys, a small command reserves about 1 core
  (its key's 90th percentile), and the full-suite kind about 10.
- A wait on cores says it is waiting on reserved cores, not load: `CAUSE_WORDS["cpu"]` reads
  `cores reserved`, in `status`, the board and the step's own stderr line, which also names the
  load beside the reserved total.
- **Moves O3:** fewer agent commands wait or are refused for slots while the machine has cores
  to spare.

## Adds or removes

Adds one classification of an agent's command and a history key per kind; it removes the one
shared estimate. Lowering `HISTORY_PERCENTILE` or the shared key's rows instead would let two full
suites overlap again (the comment in `.sdlc/factory.toml` records two at once filling the swap),
since the estimate would fall for the runs that do use 10 cores. Counting a running command by its
load rather than its reservation is left out: once small commands reserve about 1 core, the
reserved total is mostly full suites, which do use what they reserve, and the reservation is what
keeps a second suite from starting while the first is still spinning up.

## Affected

- **Area:** the factory's machine pool and per-command holds.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_command_run()`,
  `command_hold()`), `plugins/factory/scripts/machine_pool.py` (`measured_cores()`, the history
  row and trim key, the wait's stderr line), `scripts/sdlc.py` (`CAUSE_WORDS`), the factory
  README's and `MACHINE.md`'s account of measured fit, and their tests.
- **Downstream:** every agent command in every factory run; `status`'s gate queue and the board's
  card, which word a wait by its cause; retro's and the board's readers of `MACHINE_USE` and
  `MACHINE_WAITS`, which read the step name.
- **Contracts:** `run_records.py` is the one reader of a run's records: a new step or field in a
  record read there goes through it. *The scripts run on Windows* for any new code. 560 edits the
  same functions (`command_hold()`, `cmd_command_run()`) to take read-only commands out of the
  pool: the two land as a train.

## Constraints

- A fit weight never exceeds the fixed weight, and a forged or missing history buys no more slots
  than today (366 R2).
- The history stays a measure, never a verdict: one trimmed by key, readable by today's readers.
- A check run inside an agent's session (`held > 0`) is unchanged.

## Open questions

- Does the full-suite kind need more shapes than the three named (a `uv run --script` of a test
  file with xdist, `pytest` given only `-k`)? The builder names any it adds in the plan.
- Is the new key a new `step` value or a field beside `step` in the history row? Whichever keeps
  `run_records.py`'s readers and the trim correct.

## Approach

`cmd_command_run()` classifies the Bash tool's command before `command_hold()`: a pure function,
`command_kind(script) -> "suite" | "small"`, reading its words (`shlex` with a fallback to plain
splitting) for `./check.sh`, `factory.py check`, or `pytest` with no path argument or `-n` greater
than 1. `command_hold()` passes the kind through to `machine_pool`'s admission, whose
`measured_cores()` reads the rows of that kind; the full-suite kind also reads today's untagged
`command` rows, the small kind only rows tagged small. `_use_end()` writes the kind on each history
row it adds, and `_append_history()` trims by the kind's key. `CAUSE_WORDS["cpu"]` becomes `cores
reserved`, and the `waiting for cores` line says `reserved` and the load. Tests: the classifier
over its shapes; admission with a small command's history low and a suite's high, a small command
starting beside a running suite where today it waits; old untagged rows counted for the suite;
the wording in `status`. The README's *Per-command slots* and `MACHINE.md` say the two kinds.
