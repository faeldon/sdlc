---
id: 742
slug: a-reply-after-a-slash-command-counts
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T15:51Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-30-64
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-30-64]
---

# 742 — A reply typed after a slash command counts in a change's figures

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When the agent's turn has ended and the person types a slash command that starts no turn, then
replies, the reply isn't counted. The `Close` commit records one stop too few, no gate if the reply
was the approval, and none of the time between the command and the reply. The numbers stay wrong in
history, and nothing says so.

Run at `f2df064c` on a made-up transcript of a design session:

- **The gate is lost.** A finished turn and then `yes` gives one stop and one design gate. With
  `/reload-plugins` typed before the `yes`, it gives no stop and no gate.
- **The wait is lost.** A reply 60 minutes after the turn ended gives 60 minutes away. With a
  command typed two minutes in, it gives none.

`summarize()` in `scripts/metrics.py` clears `turn_end` on anything the person types, and reads a
stop or a wait only while it is set. A command that starts no turn clears it, and no new turn sets it
again. 047 stopped counting the command itself as a stop, which is when the total fell short.

It happens where Claude Code records the command as a typed message: `/reload-plugins`, `/effort`,
`/login`, `/compact` and sometimes `/model`. Recorded as a `system` entry, as `/rename` is, it does no
harm. A command recorded as a message has its output recorded beside it as a second message
(`<local-command-stdout>`), so keeping `turn_end` alone would take that output for the reply.

The same clearing drops commands from their own count: a second one in a row, and one typed before
any turn has ended, are missing from `command=`.

- **Moves O3:** the stops each change records include a reply typed after a slash command, so the
  figure O3 is measured by no longer reads low.

## Outcome

- A reply typed after one or more slash commands that start no turn is counted as it is with no
  command before it: the same stops, the same gate, the same kind of extra stop.
- The waits before and after the command add up to the wait with no command. Each part is a response
  or time away by its own length, since the person was there when they typed the command.
- A command's own output, `<local-command-stdout>` or `<local-command-stderr>`, is never the person:
  no stop, no wait, no words, and it isn't added to `harness=`.
- A slash command that does start a turn leaves nothing behind: an interrupt or a message typed
  during that turn is no stop, as today.
- Every slash command that isn't a plugin's skill is in `command=`, a second in a row and one before
  any turn included.
- No trailer gains, loses or changes a field. A `Close` commit already made keeps its figures.
- `./check.sh` passes.

## Adds or removes

It adds one rule, that a command's output isn't the person, and changes when `turn_end` is cleared.
Nothing could be removed to do the same: the reply is lost because the command clears `turn_end`, and
the output has to be told apart from a reply by its shape, as a background task's notice already is.

## Affected

- **Area:** the metrics reader.
- **Files & components:** `scripts/metrics.py` (`read_events()`, `summarize()` and the module's
  docstring), `tests/test_metrics.py`, and `docs/REFERENCE.md`'s paragraph on stops.
- **Downstream:** close's `Sdlc-*` trailers and the retrospective's medians. Changes closed from now
  on can show slightly more stops than earlier ones for the same behaviour.
- **Contracts:** the event list and the trailer format are extended, never redefined.

## Constraints

- `metrics.py` stays pure: no subprocess, and no import of `sdlc.py`.
- No message text leaves `read_events()`.
- Measuring never refuses a close.

## Open questions

None.

## Approach

In `read_events()`, skip a user entry whose text opens with `<local-command-stdout>` or
`<local-command-stderr>`, as an `isMeta` one is skipped: it makes no event, so `harness=` keeps its
meaning.

In `summarize()`, a `human` event that is a command and not a plugin's skill is counted in `command`
whether or not a turn has ended, in the stage the wait belongs to when one is open and the current
stage otherwise. When a turn has ended, it records the wait up to the command, then moves `turn_end`
to the command's time instead of clearing it. The next reply is then read as it is today. Remember
that `turn_end` was left by a command, and clear it at the session's next agent output, so a command
that starts a turn, a custom one or `/compact`, leaves no open wait. A plugin's skill, a reply and an
interrupt clear it as they do now.

Tests first, in `tests/test_metrics.py`, each comparing a session with the command and the same one
without it: the approval after a command, the 60-minute wait, two commands in a row, the output entry
between the command and the reply, a command before any turn, and an interrupt during a turn a custom
command started. `test_another_slash_command_is_not_a_stop` stays as it is.
