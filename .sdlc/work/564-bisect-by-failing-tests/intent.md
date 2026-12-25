---
id: 564
slug: bisect-by-failing-tests
tier: 2
impact: minor
stage: shipped
created: 2026-12-25
opened: 2026-12-25T01:23Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-6
depends_on:
serves: [O5]
origin: self
---

# 564 — A red train tip is bisected by the tests that failed there

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When the gate at a landing train's tip fails, `_named_gate()` in
`plugins/factory/scripts/train.py` bisects the stack by prefix, and each prefix runs the base
branch's whole `[commands] check`. On 2026-12-25, train 2 (552, 553, 559, 562) ran 4 full gates
of 6–7 minutes each to find that 559 broke one test,
`tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict`: the tip (red), the stack up
to 553 (green, 428 s), the stack up to 559 (red, 396 s), then the new tip. Each prefix only needed
to know whether that one test failed, a few seconds' run. The red tip's own record already names it:
`build/land-<n>.gate.md` keeps the last 80 lines of the check's output, and this repo's ends with
pytest's `FAILED <test id>` lines.

The plugin can't read a host's output for test ids: `[commands] check` is one command it knows
nothing about. So the narrower run must be the host's, as `round_check` and `land_rest` are.

- **Moves O5:** a train's red tip costs one full gate and a few short runs, not ⌈log₂ n⌉ full gates.

## Outcome

- A base branch that sets a new key, `[commands] bisect_check`, has each bisected prefix's gate run
  that command in `check`'s place, told where the red tip's gate record is; its attempt says so
  (`Scope: bisect`).
- This repo sets it: `./check.sh --failed` runs only the test ids the red tip's record names, and
  runs the whole check when it can't name them (no `FAILED` line, a failure outside pytest such as
  ruff or `claude plugin validate`, or fewer ids than pytest's count of failures).
- A prefix found green by `bisect_check` settles the bisect alone: it never stands as a green
  gate for a change that closes. The tip after an ejection, and any prefix that becomes the tip,
  is gated by `check` (or by the reuse and `land_rest` rules as today).
- Unset, nothing changes: every prefix runs `check`.

## Adds or removes

Adds one optional config key and one scope of the landing gate. Nothing underneath does the job:
the bisect has to stay correct for any host's check, and only the host can say which part of its
check failed. The key follows `round_check` and `land_rest`, the two narrower gates already there.

## Affected

- **Area:** the factory's landing train and its gate; this repo's own check.
- **Files & components:** `plugins/factory/scripts/train.py` (`_named_gate()`, `_train_gate()`, the
  verdicts it reads), `plugins/factory/scripts/factory.py` (`_gate_step()`, the attempt's scope),
  `check.sh` and `tests/conftest.py` (`--failed`), `.sdlc/config.toml`, `docs/REFERENCE.md`
  (*Configuration*, beside `round_check`), `plugins/factory/README.md`, `skills/land`'s text where
  it says how a red tip is bisected, and tests in `tests/test_train.py` and `tests/test_land.py`.
- **Downstream:** every host's landing train. A host that never sets the key sees no change; one
  that does trusts its command's answer for which change is at fault.
- **Contracts:** the train lands nothing its gate didn't pass as a whole (`check`, or a reused
  round gate with `land_rest`); `[review] sensitive` names `train.py` and `check.sh`; the base
  branch's config, never the change's, says what runs (`_base_command()`).

## Constraints

- A prefix's `bisect_check` pass must never count as a change's landing gate: a change closes only
  on a tip that `check` (or the reuse rules) passed.
- The command is read from the base branch's config, as every gate command is.
- A wrong answer from the host's command can only eject the wrong change, never land an
  ungated one: the new tip is gated whole.

## Open questions

- ~~Is the red tip's record enough?~~ Resolved: `./check.sh --failed` checks the `FAILED` ids
  against pytest's `N failed` count and runs the whole check when they differ (spec R11).
- ~~How is the command told the record?~~ Resolved: a path and an attempt number,
  `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT`, stripped from every other child (spec R3, R5).
- ~~A prefix that `bisect_check` finds red: is it at fault on that alone?~~ Resolved: yes, it is
  ejected on that alone, and the new tip is gated whole (spec R8, approved with the spec).
