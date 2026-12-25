---
id: 571
slug: builder-check-runs-remote-first
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-25T10:05Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-16
depends_on:
serves: [O5]
origin: self
---

# 571 — The builder's full check runs on GitHub first

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`factory.py check`, the command a builder runs for a full run before its report (`cmd_check()` in
`plugins/factory/scripts/factory.py`), always runs the base branch's `[commands] check` on this
machine, at a gate's weight in the machine's pool. It never tries `[commands] round_remote`, which
only `gate`'s round scope runs first (567 R2). Since 559 a green `check` with no edit after it is
taken as the round's gate (`take_check()`), so the round gate that would have gone to GitHub
Actions on the gate mirror, holding one core here, never runs: the whole suite runs here instead.

Seen on 2026-12-25: 568's builder ran `factory.py check 568`, which held 10 of the machine's 18
slots for its `./check.sh` while the builders of 555, 558, 569 and 570 waited on CPU pressure, and
the person asked why it used the full suite and not GitHub.

## Outcome

- Where the base branch sets `[commands] round_remote` (and `round_check`), `factory.py check NNN`
  runs `round_remote` first, told the round's changed paths and fork as `gate` tells it
  (`_round_command()`'s `ROUND_ENV`), holding one agent slot's share while it waits, never a
  gate's. On its exit 75 with the tree as it found it, it runs here as today.
- Its ledger row names the command that decided and its scope, and `take_check()` takes a green
  remote run as the round's gate, its record `Scope: round` with the `round_remote` command, so
  559's saved gate holds and the round gate doesn't run on GitHub a second time.
- With no `round_remote` set, or a run that falls back, `check` behaves exactly as today.
- **Moves O5:** a builder's full run before its report holds one core here, not a gate's share,
  so the other builds' agent minutes no longer wait behind it.

## Adds or removes

It adds a remote first try to `check`, the one gate-like path that lacks it, by reusing `gate`'s
own (`_held_run()` and `REMOTE_FALLBACK_EXIT`), and widens the command `_check_stale()` accepts
from `check` alone to `check` or `round_remote`. Telling builders not to run `check` was turned
down: it rests on prompt wording and gives up 559's saved gate.

## Affected

- **Area:** the factory's builder-run check and the round gate it stands in for.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_check()`, `_record_check()`,
  `_check_stale()`, `take_check()`), `plugins/factory/agents/builder.md` (*the `check` command*),
  `plugins/factory/README.md` where it says what `check` runs, and tests beside 559's and 567's
  (`tests/test_factory*.py` for `check` and the remote gate).
- **Downstream:** a host's builders, only where its base branch sets `round_remote`; the round
  gate record `take_check()` writes, which the approver, the board and the landing's
  `reusable_gate()` read by its `Scope:`.
- **Contracts:** `_run_check()` (`gate`, `check`) stays the one place the factory runs a host's
  command; every heavy step holds its weight of `[machine] slots`; a gate or check record is a
  verdict only while the records ledger vouches for it.

## Constraints

- The landing's gate is untouched: it still runs `[commands] check` in full here.
- A remote run's green counts only on the tree it ran on, by 559's rules as they stand; a remote
  run that changed the tree, or a 75 that changed it, is a fail, as in `gate`.
- `check`'s exit code is still the deciding run's, and its output still goes to the session.

## Open questions

- Should a fallback after exit 75 run `round_check` here, as `gate` does, or the full `check`, as
  `check` does today? Running `check` keeps a builder's local full run what it was; running
  `round_check` keeps the two paths identical.

## Approach

In `cmd_check()`, read `round_remote` and, when set, `_round_command()`'s env; run it first through
`_held_run()` with `kind: "agent"` and one slot's share, as `cmd_gate()` does, then on
`REMOTE_FALLBACK_EXIT` with the tree unchanged run today's local path. Record in the ledger row the
command that decided and a `scope` (`round` for the remote, `full` for `check`). In
`_check_stale()`, accept a row whose command is the base branch's `check` or, with scope `round`,
its `round_remote`; in `take_check()`, write the row's command and a `Scope: round` line when it
has one. Update builder.md's paragraph on the `check` command and the factory README's line on what
`check` runs. Tests: a fake `round_remote` that passes is taken as the round's gate with `Scope:
round` and holds one agent slot; one exiting 75 falls back and runs the local command; none set
runs as today; a remote pass on a tree changed since is not taken.
