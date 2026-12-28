---
id: 648
slug: checks-and-skips-read-what-they-say
tier: 1
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T02:33Z
updated: 2026-12-28
shipped: 2026-12-28
idea: [2026-12-28-8, 2026-12-28-9]
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-28-8, 2026-12-28-9]
---

# 648 — An acceptance check fails on any failing command, and a kept review is never read as a skip

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two records say something other than what was written.

- **2026-12-28-8.** `cmd_accept()` (`scripts/sdlc.py`) runs each acceptance check as
  `_sh(check["command"])`, `/bin/sh -c` with no errexit, so a check of several lines passes
  whenever its last command exits 0, whatever failed before it. 642's landing behaviour review
  found its acceptance check hollow this way, and its patch round found two more of the same kind.
  Acceptance checks are never run again by a later change, so a hollow one lands a requirement
  nobody verified. To see it: a check whose command is `false`, then `true` on the next line,
  passes.
- **2026-12-28-9.** `skipped_reviews()` (`scripts/run_records.py`) treats only a body that is
  exactly `none` or `n/a` as no skip. 627's builder wrote
  `- SKIP REVIEW: behaviour: none (left out on purpose: the diff changes what sweep outputs, so
  behaviour review stays)` to keep its behaviour review; the reader took `behaviour` as the
  reviewer and `none (…)` as the reason, and 627's round ran without behaviour review.

## Outcome

- An acceptance check fails when any command in it fails: `accept` runs each check under errexit
  (`sh -e -c`), on every platform `_sh()` serves, so `false` then `true` is a failed check, while
  the forms errexit leaves alone keep working (a command in an `if` or `while` test, `||` and `&&`
  lists, a `!` negation, and a pipeline's earlier stages, which POSIX `sh` can't make fatal). The
  precheck and the train's recheck, which run checks through the same `accept`, follow it.
- The checks template (`templates/checks.md`) and the factory builder's checks guidance
  (`plugins/factory/agents/builder.md`) say a check runs under errexit, and the reference doc's
  account of acceptance checks says so too.
- A `SKIP REVIEW` line whose reason is, or starts with, `none` or `n/a` is no skip, whatever words
  follow it in brackets: 627's line keeps behaviour in the panel. Every other skip line reads as
  today.
- Tests fail without each fix: a two-line check whose first line fails is failed, and one whose
  failure sits in an `if` test or after `||` still passes; 627's exact line reads as no skip, and a
  real skip with a reason still skips.

## Adds or removes

Adds a flag and a reading rule; removes two ways a record says less than was meant. Running each
line of a check apart was turned down: it breaks a multi-line `for`, `case` or here-document.

## Affected

- **Area:** acceptance checks (core `sdlc.py accept`, used by ship, the factory's precheck, the
  landing and the train), and the factory's light-depth panel.
- **Files & components:** `scripts/sdlc.py` (`cmd_accept()`, perhaps a flag beside `_sh()`, whose
  pinned copy in `trackers/command.py` must stay as it is for a host's commands),
  `scripts/run_records.py` (`skipped_reviews()`), `templates/checks.md`,
  `plugins/factory/agents/builder.md`, `docs/REFERENCE.md`, and their tests.
- **Downstream:** a host's acceptance checks now run under errexit. No open change here has a
  `checks.md` (2026-12-28), and closed changes' checks are never run again.
- **Contracts:** `_sh()` stays the one way a host's command runs; checks gain `-e` only.

## Constraints

- No change to how a host's other commands run (`commands.*`, deploy, cleanup): only acceptance
  checks get errexit.
- Windows' `sh` (Git for Windows) takes `-e` the same way; the portable tests stay portable.

## Open questions

- Is errexit a host-visible change that needs an `impact:` above `patch`? Recommended, not
  decided: `patch`, since it makes a check fail where it already should have, and say so in the
  reference doc; the approver proposes it.

## Approach

Run a check as `sh -e -c <command>` (a flag `_sh()` takes, or a sibling used only by `accept`),
test-first with a two-line `false`/`true` check, and checks that errexit must leave passing (`if
! grep …; then exit 1; fi`, `grep -q x f || exit 1`, `! grep -q y f`). Update the template's and
builder.md's line on how a check runs, and the reference doc. In `skipped_reviews()`, read a reason
whose first word (lower-cased, `.`/`(` stripped) is `none`, `n/a` or `na` as no skip, with 627's
line as the test, and a real skip beside it.
