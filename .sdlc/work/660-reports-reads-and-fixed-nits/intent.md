---
id: 660
slug: reports-reads-and-fixed-nits
tier: 2
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-28T09:23Z
updated: 2026-12-28
shipped: 2026-12-28
idea: [2026-12-28-23, 2026-12-28-22, 2026-12-28-29]
depends_on:
serves: [O2, O3]
origin: host
closes: [658]
fixes: [2026-12-28-23, 2026-12-28-22, 2026-12-28-29]
---

# 660 — A builder's report survives, a read never waits, and a fixed nit isn't filed

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

- **Moves O2:** a builder's `- BUILT:` lines and Evidence are never lost to its closing message.
- **Moves O3:** no patch round is spent rewriting a lost report, no read waits behind CPU load,
  and no nit a patch round fixed has to be retired by hand.

## Problem

Three faults in the factory, each costing the person a step or a wait that buys nothing:

1. **A builder's own report is filed over (2026-12-28-23, #658, high).** When a builder writes its
   reply to the round's report path itself (`build/patch-<k>.md`) and ends its session with a short
   message pointing at that file, `cmd_agent()` (`plugins/factory/scripts/factory.py`, `reply =
   next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])`, then
   `target.write_text(text)`) files the closing message over the report: `holds()` finds no
   `## Evidence` in any reply, so the last one wins. The `- BUILT:` lines and the Evidence are lost,
   `patch-verdicts` still reaches `done`, and `status` then lists the change as `needs you: build
   answers <ids>`, so a second patch round is spent only to rewrite the report. Reported from a host.
2. **A read outside the checkout waits for a slot (2026-12-28-22, low).** `slot_free()` (560) makes a
   read-only command slot-free only when every path it names is inside the change's checkout,
   judging paths by the acceptance checks' read-only list (`landing.read_only_command()`,
   `landing._path_refusal()`). A builder's `cat /tmp/<log> | tail -5`, peeking at its own check's
   output, took a slot and waited behind CPU load ("cores reserved") for minutes on 651's round 2.
3. **A landing files a nit its own patch round fixed (2026-12-28-29, low).** When a patch round
   builds the fix for a nit a reviewer raised (`- NIT:`, gathered by `agent_findings()` and shown by
   `land-check` under "Agents' nits to file"), the landing still lists it, the approver's `- SHOWN:`
   note about it still shows, and close files it. On 657, patch round 1 fixed security F2
   (`carry_impact()` and `IMPACT_PATH`), and the landing filed it as 2026-12-28-24, since retired by
   hand as stale. `agent_findings()` already marks a nit `fixed` when a later complete *build* round
   of its role doesn't raise it again, but a patch round's reviews aren't weighed.

## Outcome

- A builder's report the session wrote to the target itself is never replaced by a reply without
  `## Evidence`; or the step refuses, naming the lost report, when the filed report lacks a
  `- BUILT:` line for an answer the round was given. Either way a patch round never reaches `done`
  on a report whose answers vanished. A test fails without it, with the closing-message shape #658
  reports.
- A read-only command naming a regular file outside the checkout takes no machine slot, while one
  naming `/dev`, a FIFO or anything not a regular file still takes one; the acceptance checks'
  read-only list is unchanged. Tests show both.
- A nit a done patch round fixed (its role's patch review no longer raises it, or the round names
  it as built) is not under "Agents' nits to file" and is not filed at close; one the patch didn't
  touch still is. A test with 657's shape fails without it.

## Adds or removes

Patches three rules, adding no new mechanism: which reply `agent` keeps (or a refusal beside it),
a path rule of `slot_free()`'s own beside the shared list, and one more case of a nit read as
`fixed`. Nothing underneath would do instead: the acceptance list must stay strict for checks, and
the patch round's records already say what it built.

## Affected

- **Area:** the factory: `agent`'s filing, the machine pool's slot rule, the landing's nits.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_agent()`, `holds()`,
  `slot_free()`, `agent_findings()`), possibly `plugins/factory/scripts/landing.py` and
  `plugins/factory/scripts/patch_round.py`; their tests.
- **Downstream:** `patch-verdicts` and `verdicts` read the filed report; the board and `status` read
  `needs you`; close files the nits `land-check` lists; every agent session's Bash goes through
  `command-run`.
- **Contracts:** "Agents that judge have no Write" and `holds()` "only picks which reply `agent`
  files, never what it says"; the machine pool bounds load and grants nothing; nits are disposed of
  by their weights and the rounds, never by a model (`agent_findings()`).

## Constraints

- The acceptance checks' read-only list stays as strict as it is.
- A report is still filed by the script from the session's replies; an agent's own write is kept
  only when it holds what `holds()` requires.
- A nit is dropped only on what a record shows, never on a model's word.

## Open questions

- ~~Keep a report the builder wrote itself, or refuse the step when the filed report lacks a
  `- BUILT:` line for an answer given?~~ Resolved: both. The session's own write is kept when it
  holds `## Evidence` and no reply does (spec R1–R4), and a patch round missing a `- BUILT:` line
  for an answer gets one mend, then stops (R5–R7).
- ~~How does the landing know a patch round fixed a nit: its role's patch review no longer raising
  it, a `- BUILT:` line naming the finding, or the person's patch words naming it (`F2`)?~~
  Resolved: by a done patch round's direction words naming the finding's `F<n>` (spec R12–R14);
  neither a patch review's silence nor a builder's line counts.
- ~~Does the approver's `- SHOWN:` note about such a nit go too, or does it stay as information?~~
  Resolved: it stays, shown at the landing; `decision.md` is never edited (spec, What it never does).
