---
id: 602
slug: warn-before-actions-budget-runs-out
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T05:17Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-17
depends_on: [581, 585, 590, 594, 599, 600, 601]
serves: [O5, O3]
origin: self
---

# 602 — Warn before the remote gate's Actions budget runs out

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When the private gate mirror's GitHub Actions budget is spent, GitHub refuses every remote gate
(`tests/remote_gate.py run`), and each one falls back, by its exit 75, to a full local gate until
the month resets. Nothing warns before that cliff: on 2026-12-26 it was found only because a local
gate was seen running, and at about 90 round gates a day, 25–28 billed minutes each, this month's
included compute and $25 budget run out around Dec 28. The person wants to be asked, before then,
whether to raise the budget: "check first if it's already near the budget and preemptively ask me
if we can increase the budget". The fallback itself stays as it is: a billing refusal is one of
many reasons a remote can't run, and the exit-75 path already covers them all.

## Outcome

Within a few days of the budget running out, a gate the factory runs carries a fixed warning that
says when the budget is forecast to run out and how much would carry it to the month's end, and
`sdlc.py status` shows it, so the person can raise the budget before any gate falls back. With
the budget comfortably above the forecast, with no token that can read billing, or when the read
fails, no warning shows and no gate's exit or time changes. Nothing changes a budget: the person
raises it, or approves an amount the supervisor then sets.

- **Moves O5:** remote gates stay off this machine through the month, instead of every gate
  falling back to a full local run once the budget is spent.
- **Moves O3:** a cliff the person met by surprise becomes a question asked days before it.

## Adds or removes

Adds a forecast read of the Actions budget and usage to this repo's remote gate, cached at most
once a day in the git common dir, and a fixed signal line its output carries, which the factory
turns into a note and status shows. Removing something underneath wouldn't do it: the fallback
already handles the refusal, and the point is to see it coming. A refusal memory that skips the
remote for the day was turned down by the person (`notes.md`).

## Affected

- **Area:** this repo's remote gate (`tests/remote_gate.py`), the factory's gate record and notes,
  and `status`.
- **Files & components:** `tests/remote_gate.py`, `plugins/factory/scripts/factory.py` (the gate's
  result and the note it carries), `scripts/sdlc.py` (status's line), their tests, and
  `docs/CONTRIBUTING.md`, *The round gate off this machine*.
- **Downstream:** the person, who sees the warning; every gate the factory runs, whose exit and
  record must not change; a host, if the signal is made host-generic.
- **Contracts:** nothing committed names the mirror or its owner (the gate record's tail is
  committed with the change); `tests/test_nothing_local.py`; a host command's signal line is a
  signal alone, as `SDLC-PROBE:` is; the scripts run on Windows; no network on a gate's critical
  path when the cache is fresh.

## Constraints

- Never changes a budget, and never asks GitHub to: the read is read-only.
- No token with `admin:org`, a failed read, or a missing billing endpoint: no warning, no failure,
  no change to the gate's exit or verdict.
- Nothing printed into a committed record names the mirror, the org or an amount tied to them
  beyond what the warning needs.
- The fallback to a local gate on exit 75 is unchanged.

## Open questions

- ~~Where does the check live?~~ Resolved: in `tests/remote_gate.py`, cached at most once a day in
  the git common dir (spec R5).
- ~~How does the warning reach the person?~~ Resolved: a host-generic `SDLC-REMOTE-WARN:` line the
  factory reads from any remote and keeps as a note, shown in `gate`'s JSON, `check` and `status`
  (spec R11–R14).
- ~~The forecast?~~ Resolved: what's left over the larger of the gate's own logged billed minutes
  in the last day and the usage report's newest complete day, warning within 3 days (spec R1–R4).
- ~~Does the warning name the amount to raise the budget by?~~ Resolved: yes, the rate times the
  days to the reset, less what's left, rounded up to whole dollars (spec R2).
