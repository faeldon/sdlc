---
id: 600
slug: remote-fallback-says-why
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T04:54Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-28
depends_on:
serves: [O5]
origin: self
fixes: [2026-12-26-28]
---

# 600 — A remote gate that falls back says why, and a stalled install ends it sooner

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-26-28 (severity low). When a round or landing gate's remote command exits 75 and the
factory runs the local command instead (`cmd_gate()` in `plugins/factory/scripts/factory.py`, the
`REMOTE_FALLBACK_EXIT` branch), the gate record keeps the last `GATE_TAIL` (80) lines of the joined
output, all of them the local run's, and the factory's own fallback line goes only to the JSON's
`why`. So the remote's "The remote gate couldn't run: <why>" (`tests/remote_gate.py`'s `run()`) is
in no file, and the machine history's row for a 75 has no reason either.

On 2026-12-26, 585's round-3 gate fell back after one shard's `playwright install --with-deps
--only-shell chromium` step (`.github/workflows/gate.yml`) took 11 minutes on a slow apt mirror
while the other three shards passed in about 6; pytest started with under 4 minutes left, the job
hit its `timeout-minutes: 15`, the run read as cancelled, and the gate took 27 minutes instead of
about 10. Whether the job timeout or the 900 s budget fired is unknowable from the record. The slow
install recurs: 17 of 432 install steps took over 60 s, in 16 of the last 108 mirror runs.

`tests/remote_gate.py`'s docstring says only that a run short of its gate steps is 75; this one
reached pytest and was cancelled mid-run, which is 75 too, and a reader of the contract wouldn't
expect it.

- **Moves O5:** a stalled runner costs minutes, not a whole remote budget, and a fallback's cost
  can be traced to its cause.

## Outcome

- A gate record whose remote exited 75 holds a line of its own, `Fallback: <why>`, with the
  remote's own reason from its output (the text after "The remote gate couldn't run: "), or
  `Fallback: no reason printed` when it printed none; the JSON's `why` says the same. A record with
  no fallback has no such line.
- `gate.yml`'s playwright install step has its own `timeout-minutes`, well under the job's 15, so a
  stalled install fails its step (which `verdict()` already reads as 75) and the run ends when the
  other shards do. `test_the_budget_fits_the_gate_timeout` still passes.
- `tests/remote_gate.py`'s docstring says a run whose gate step was cancelled, by a job timeout or
  otherwise, is 75.
- A test feeds `cmd_gate()` a remote that exits 75 with a reason and asserts the record's
  `Fallback:` line; another asserts gate.yml's install step sets a `timeout-minutes` below the
  job's.
- `./check.sh` passes.

## Adds or removes

It adds one line to a fallback's gate record and one key to one workflow step. Nothing underneath
would do instead: the record's tail is the local run's by design (the local run is the verdict), and
raising the job's timeout is refused by `test_the_budget_fits_the_gate_timeout` (567 R13), which
ties it to the remote's 900 s budget; raising both would lengthen every fallback.

## Affected

- **Area:** the factory's gate, and the remote gate's workflow.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_gate()`), `.github/workflows/
  gate.yml`, `tests/remote_gate.py` (docstring), `tests/test_gate.py` or the remote-gate tests, and
  the step-name fixture in `tests/test_remote_gate.py` if the step's name changes (it shouldn't).
- **Downstream:** every gate record a fallback writes, committed with its change; the mirror, whose
  `main` copy of `gate.yml` must match the tree's or every remote gate falls back (R7, `UPDATE_STEP`).
- **Contracts:** nothing the remote prints names the mirror, so the `Fallback:` line is safe to
  commit; `gate.yml` stays the same for every mode.

## Constraints

- The `Fallback:` line carries only the remote's own printed reason, passed through
  `_placeholders()` as the tail is, never the mirror's name or a path on this machine.
- No gate's verdict changes: a stalled install is still 75, never red.

## Open questions

- None.

## Approach

In `cmd_gate()`, on the remote's clean 75, take the last line of `runs[0]["output"]` that starts
"The remote gate couldn't run: ", keep the text after it up to "The gate to run here", and append it
to `fallback`; write `Fallback: <why>` into the record beside its `Command:`/`Remote:` lines,
through `_placeholders()`. In `gate.yml`, add `timeout-minutes: 4` to the playwright install step
(its normal run is 13–17 s; slow ones that still passed took up to 504 s, so 4 minutes trades those
rare slow passes for an early fallback). Complete `remote_gate.py`'s docstring. Tests as the
Outcome says. Because this edits `gate.yml`, this change's own remote gates fall back until the
mirror's copy matches, and so does every remote gate after it lands until the mirror is updated:
`- PERSON:` update the mirror's `gate.yml` right after the landing, by the step in
`docs/CONTRIBUTING.md`, *The round gate off this machine*.
