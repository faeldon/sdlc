---
id: 693
slug: defaults-confirmed-not-asked
tier: 2
impact: minor
stage: shipped
created: 2026-12-30
opened: 2026-12-30T14:18Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-30-19
depends_on:
serves: [O3, O4, O6]
origin: self
---

# 693 — A default is confirmed at the landing, not asked on its own, and an overturned call is recorded

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A default is a call an agent made and built on without waiting. The retrospective of 2026-12-30
found the person was asked about 20 of them, one question each, and kept every one (n 20), beside
86 the approver settled and 8 the landing's yes confirmed.

The ledgers of the changes closed since 2026-12-24 say why those 20 were asked, and what the
answers did:

- **A rule sends them.** The approver may not settle or carry (`- CONFIRM:`) a default about scope,
  policy or cost, nor carry any default on a change that touches a sensitive path or closes an
  issue (202). So 17 of the 20 were escalated, almost all as a scope or policy call: a skill's line
  budget raised by three lines, a test left out of a set, which release impact to propose. Two
  more were on a `- CONFIRM:` line, and were asked only because the person ran
  `/sdlc-factory:decide` for something else, and one has no line in the approver's last decision.
- **They stop the change.** Those 20 were on 17 changes. On 10 of them the person answered nothing
  but defaults before the landing, whose own question they had still to answer.
- **Three answers did change the build, though each kept the default.** On 565, 584 and 651 the
  security reviewer raised the default, saying what should be done and assuming yes. The build
  didn't do it yet, so keeping the default sent the change back for a patch round. A landing's yes
  over those three would have confirmed something the code didn't do.

The other half is missing too. The approver settles four defaults for each one it asks about, and
nothing records when the person disagrees with one. `/sdlc-factory:decide` shows the settled calls
and offers no way to overturn one, short of editing the ledger by hand, which leaves no trace that
a settled call was changed. The retrospective lists it under what it can't measure, so nobody can
say whether the settled calls are good ones.

## Outcome

- A default the build already follows never makes a change stop before its landing. The approver
  settles it, or the landing's question shows it with what the build assumed and why, and its yes
  confirms it. That holds for a scope, policy or cost default, and on a change that touches a
  sensitive path or closes an issue, whose landing always asks the person.
- A default the build doesn't follow yet, such as a reviewer's "assuming yes, add it", is never
  confirmed by a landing's yes. It reaches the builder, or the person, before the change is ready.
- Blocking decisions and looks are asked as today. What touches a destructive operation, a secret or
  a published interface the person hasn't approved is still theirs to decide before the landing.
- The person can overturn a call the approver settled, before the change lands, without editing the
  ledger by hand. The ledger then shows both the approver's call and the person's answer, and the
  build follows the person's.
- The retrospective counts the settled calls the person overturned, over the settled calls they were
  shown, with its `n`. A window whose changes landed before this one reads as unmeasured, never as 0.
- **Moves O3:** defaults put to the person as questions of their own fall from 20 a window towards
  none, and all questions from 0.32 a change to under 0.2.
- **Moves O6:** the approver's settled calls can be checked, so how much it settles rests on evidence.
- **Moves O4:** the next retrospective can say how often a settled call was wrong.

## Adds or removes

It removes more than it adds: the approver's bar on carrying a scope, policy or cost default, and the
one on sensitive paths and `closes:`, with the prompt part and the mend that enforce them where they
no longer hold. It adds one mark in the ledger for an overturned call and the way to make it, since
no record today holds both the approver's call and the person's.

Removing alone wouldn't do. Without telling apart a default the build follows from one it doesn't, a
landing's yes would confirm work nobody did, as the three security defaults show.

## Affected

- **Area:** the factory's approver, its decisions ledger, the landing's question, and the
  retrospective's autonomy figures
- **Files & components:** `plugins/factory/agents/approver.md`, `plugins/factory/prompts/common.md`
  and `mend.md`; `factory.py` (`no_confirm_why()`, `weigh_text()`, `cmd_decisions()`, `cmd_ask()`);
  `run_state.py` (`uncarried()`); `landing.py` (what the question shows); `scripts/run_records.py`
  (the ledger's marks and `autonomy_counts()`); `scripts/retro.py` (`_autonomy()`); the
  `/sdlc-factory:decide` skill; the factory README and `docs/REFERENCE.md`
- **Downstream:** every host running the factory: fewer stops, and more defaults shown in the
  landing's question. The board and `status`, which read the ledger to say what needs the person
- **Contracts:** an agent never ticks a decision the person didn't answer; approval is per question,
  covering only what it showed; `Sdlc-Landed: by=auto` only for a batch with no signal; autopilot's
  calls are never the person's; the ledger's marks are read by both scripts

## Constraints

- A default confirmed at the landing is shown there first, with what the build assumed. The yes
  confirms nothing it didn't show.
- An open default stays a landing signal, so a batch that carries one never passes itself.
- The approver never settles a default that touches a sensitive path on its own word alone, unseen:
  the landing shows it.
- Autopilot gains nothing here: no default it couldn't answer or land on before becomes one it can.
- Ledgers and `Close` commits from before this change read as they do now.
- `/sdlc:ship` still shows every assumed default and every settled one.
- `landing.py` is a sensitive path, so this change gets the deep review.

## Open questions

- ~~How does the script know that the build follows a default?~~ Resolved: from who raised it and what
  came after. A builder's is built with it; anyone else's is followed only once a later builder
  report, or a done patch round, says `- BUILT: D<n>` (spec, R3).
- ~~What happens to a reviewer's default the build doesn't follow?~~ Resolved: the builder is told of
  it while rounds remain (R4); after that the approver escalates it, and a kept answer is built by a
  patch round (R5 to R7). It isn't made a look (spec, Alternatives rejected).
- ~~Where does the person overturn a settled call?~~ Resolved: in `/sdlc-factory:decide NNN D<n>`, by
  naming it (R11, R12).
- ~~What counts as shown, for the overturned rate?~~ Resolved: the settled calls a person's landing
  yes showed, recorded by that yes, plus any overturned before it (R16 to R18).
- ~~Should more than, say, five defaults in one landing's question be split or summarised?~~ Resolved:
  no, every one is shown.
