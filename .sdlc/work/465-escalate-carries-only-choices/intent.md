---
id: 465
slug: escalate-carries-only-choices
tier: 2
impact: minor
stage: shipped
created: 2026-12-19
opened: 2026-12-19T10:15Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-24
depends_on:
serves: [O3, O6]
origin: self
---

# 465 — An approver's ESCALATE carries only choices: information moves to the landing's yes, and each actionable look shows its risk and offers what to do

## Problem

**A look asks the person to read, never to decide (2026-12-19-24).** The approver
(`plugins/factory/agents/approver.md`) escalates with `- ESCALATED: look: <what to look at> —
<why>` for "anything else the person must look at": an open Critical or High finding, a
disagreement, a departure from the spec, a requirement with no test, a destructive operation, a
secret or an unapproved published interface. `factory.py decisions` files each as a `look` line in
`decisions.md` (`escalation_reasons()`, `DECISION_LINE_RE`'s `look` kind), and
`/sdlc-factory:decide` asks it with two answers, `seen` and `checked something`. A `## Reconsider
the approach` section is filed as one more look (`reconsider_look()`).

Across the last 80 factory changes the approver escalated 14, 5 of them for looks alone, and every
one of the 16 looks was answered `seen`, changing nothing. They were not alike:

- six only informed: a question's wording to read (448 D5, D8), where a reading comes from (449
  D3), a cause written up with no fix (444 D4), a test that leans on the session's settings (388
  D2, 398 D2);
- three were open findings, two security Mediums (448 D6, 434 D6) and a code review's Important
  (366 D4), which `seen` filed nowhere, so 448's is still a loose follow-up outside the register;
- three were departures from the spec or intent (425 D3, 363 D12, D13), accepted without the
  person being offered "accept as built";
- two were person-only checks (448 D7, 363 D14), which the landing already shows as person's
  steps;
- two were "reconsider the approach" (366 D5, 363 D15), whose real answer was a restart.

The person types `seen` for each, nothing on a look says how risky it is or what they could do, and
a READY can't carry one: any look makes the change ESCALATE, and the board and `status` put it
under Needs you.

## Outcome

- An ESCALATE means a choice the person makes; nothing reaches them only to be read.
- A look that only informs is no reason to escalate: the approver lists it on a READY as a thing
  shown at landing, which the landing's question shows and its yes records as seen, by the
  person's yes, as a default carried to the landing (`- CONFIRM:`) is confirmed today. It never
  makes a change ESCALATE, and the board and `status` don't put it under Needs you.
- A look that needs action says what breaks if it is wrong and how bad (the finding's severity,
  or the approver's), and `/sdlc-factory:decide` offers choices for it instead of `seen`: accept
  as built, file it in the register as a bug or seed (so an open finding can't be lost), or send
  it back for a fix. Each answer is recorded in its line's form, a filing through the register's
  own path.
- A person-only check is a person's step (`- PERSON:`), shown by the landing; reconsidering the
  approach is a restart's choice, offered as one; neither is filed as a look.
- What still escalates is unchanged: an open Critical or High finding, a destructive operation, a
  secret, a published interface the person hasn't approved, a disagreement, a departure from the
  spec, a requirement with no test that would fail without it, each with its options. A look
  answered `seen` in a ledger written before this change still reads.
- Autopilot's answer to a look stays its own and never the person's, and it still never lands a
  change whose decision escalated for an actionable look.
- The approver's prompt, the decide and land skills, REFERENCE.md and the factory README say the
  new rule, and tests cover each part.

## Adds or removes

Removes the `seen` acknowledgement as the answer to an actionable look, and the information-only
look as a reason to escalate; adds a shown-at-landing list on a READY, a risk line on each
actionable look, and the options decide offers for it. Nothing underneath does it instead: the
landing already confirms carried defaults with its yes, and this reuses that path for information
rather than adding a second one.

## Affected

- **Area:** the factory's approver, its decision ledger, the decide and land skills, and core's
  reading of a factory run for the board and `status`.
- **Files & components:** `plugins/factory/agents/approver.md`; `plugins/factory/scripts/factory.py`
  (`escalation_reasons()`, `reconsider_look()`, `cmd_decisions()`, the ask/answer path, `REASON_KINDS`,
  the decision line shapes, `land-check`'s shown text); `plugins/factory/scripts/landing.py` (the
  landing's question and what `land` records); `plugins/factory/skills/decide/SKILL.md`,
  `plugins/factory/skills/land/SKILL.md`; `plugins/factory/scripts/autopilot.py` (its answer to a
  look); `scripts/factory_records.py` and `scripts/sdlc.py`'s `needs_of()` (what puts a change
  under Needs you); `docs/REFERENCE.md`, `plugins/factory/README.md`; their tests.
- **Downstream:** the person deciding and landing factory changes; the retrospective, which reads
  `Sdlc-Landed` and the ledger's answers; autopilot.
- **Contracts:** core reads a factory run's files only through `factory_records.py`'s pinned
  copies; only the person's answer approves (autopilot's calls are its own); skills with a WAIT
  ask in a dialog; the register is committed only through `inbox-commit` and close.

## Constraints

- No look is ever marked seen without the person: information moves to a question the person
  answers (the landing's), never to an automatic tick.
- Nothing that escalates today for a risk (an open Critical or High finding, a destructive
  operation, a secret, an unapproved published interface) stops escalating.
- A filing from a decide answer goes through the register's own commit path, never an edit on the
  change's branch.

## Open questions

- ~~Does a READY's shown-at-landing item need its own ledger line (so the landing's yes ticks it),
  or is it only text in `decision.md` the question quotes?~~ Resolved: a `- SHOWN:` line in `decision.md`, shown by the landing and recorded as seen by its yes (spec R1, R3).
- ~~Which options does each kind of actionable look offer: are an open finding's and a departure's
  the same three?~~ Resolved: the same three, accept as built, file, or fix (spec R6).
- ~~Does "file it" file at once from decide, or hold the entry in the change's `entries.md` for close
  to file, as the landing's dispositions do?~~ Resolved: held in `entries.md` at the landing's yes, filed by close (spec R7).
- ~~Is "send it back for a fix" a restart with the person's words, or a direction to a builder at
  `stage: test`?~~ Resolved: an unbuilt answer built by a patch round (spec R8).
