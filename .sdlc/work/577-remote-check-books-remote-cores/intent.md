---
id: 577
slug: remote-check-books-remote-cores
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-25T12:20Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-23
depends_on: [572]
serves: [O5]
origin: self
---

# 577 — A check run on GitHub books the remote's cores, not the local suite's

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

An agent's command is booked in the machine's pool by its kind (`command_kind()`, 566), decided
from its text before it runs: `factory.py check` and any `check.sh` are `suite`, booked at the
suite's measured p90 (`measured_cores()`). Since 571 a builder's `factory.py check` runs the round
gate on GitHub first (`./check.sh --round --remote`), using about no cores here, but it is still
booked as a local suite run. On 2026-12-25 three such checks (558, 569, 574) booked 5.94 cores each,
17.8 of 18, at a load of 3.8, and four builders' 0.92-core commands (555, 561, 572, 576) waited on
`cores reserved` for minutes. And the suite's measure, which those remote runs now write rows
into, will drift towards zero, so a check that falls back to a local run (exit 75) would in time be
booked at about nothing.

## Outcome

- An agent's command that runs the round gate off this machine is a kind of its own, `remote`,
  booked at the `remote` rows' measure, and writes its history row as `remote`: a `check.sh` given
  `--remote`, and a `factory.py check` where the base branch names `round_remote`.
- A `remote` command that falls back runs its local round check under the check's own gate hold,
  as today, booked at the gate's measure, so the cores a fallback uses are booked while it runs.
- The `suite` measure reads only local suite runs again: no `remote` row enters it, and a `remote`
  command with too little history books by its fixed weight, as any step with no measure does.
- **Moves O5:** remote checks no longer hold back other agents' commands on cores they never use,
  so while builds run their gates on GitHub, the machine runs the rest of the work.

## Adds or removes

It adds one value of the history row's `size` and of `command_kind()`; no config key, no new
step, no new file. Rewriting a running hold's declared cores when a check learns it went remote or
fell back was considered and not taken: the kind is known from the command and the base branch's
config before it runs, and a fallback already takes its own hold, so no hold changes under a wait.

## Affected

- **Area:** the factory's machine pool: how an agent's command is booked and measured.
- **Files & components:** `plugins/factory/scripts/factory.py` (`command_kind()`, its caller in
  `cmd_command_run()`, which reads the base branch's `round_remote`), `machine_pool.py`
  (`measured_cores()`'s sizes), `plugins/factory/README.md`'s *Per-command slots*, and tests
  beside 566's.
- **Downstream:** only a host whose base branch names `round_remote`; others see no change.
- **Contracts:** the history row's keys are the factory's own, in the git common dir; the `size`
  values grow by one and no reader folds `remote` into `suite`.

## Constraints

- `command_kind()` stays pure: the base branch's `round_remote` is passed in, never read there.
- With no `round_remote`, every command is booked exactly as today.
- Nothing about the admission rule changes (366: the larger of the load and the booked cores).

## Open questions

- Should 572's remote landing and bisect gates, when they hold a slot while GitHub runs, book by the
  same `remote` measure?

## Approach

Give `command_kind()` a `remote` flag (the base branch names `round_remote`), and return `remote`
for a `check.sh` with `--remote` in its arguments, and for `factory.py check` when the flag is set;
everything else stays as it is. `cmd_command_run()` reads `round_remote` from the base branch's
config as the factory already does for `check` (`_base_command()`) and passes the flag in.
`measured_cores()` reads, for `remote`, only rows of that size, and for `suite`, its own rows and
those with none, as today, so no `remote` row enters the suite's measure. `factory.py check`'s
fallback keeps its own `machine_slots(... "gate" ...)` hold under the session's held weight, so the
local run is booked at the gate's share while it runs; a test pins that the fallback's hold
declares its cores, so `_reserved_cores()` counts it. Tests: `command_kind()` gives `remote` for
`./check.sh --round --remote` and for `factory.py check 123` with the flag, `suite` for the same
check without it and for `./check.sh --round`; `measured_cores()` for `suite` ignores `remote` rows
and for `remote` ignores the rest; a `remote` command with fewer than `HISTORY_MIN` rows books by
its fixed weight; a command run under the prefix writes its row with `size: remote`. The README's
*Per-command slots* names the new kind.
