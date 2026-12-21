---
id: 509
slug: approver-reads-findings
tier: 1
impact: patch
stage: shipped
created: 2026-12-21
opened: 2026-12-21T11:09Z
updated: 2026-12-21
shipped: 2026-12-21
idea: 2026-12-21-4
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-21-4]
---

# 509 — The approver never escalates on an open finding line

## Problem

An agent's `- FINDING:` line stops nothing. `decisions` files it in the change's ledger as
`- [ ] D<n> (<role> round <N>, finding): …`, `ask` labels it `kind: finding`, and the landing's
question lists it under *Findings to read*, its yes recording it `→ decided: seen at landing`. But
`plugins/factory/agents/approver.md` describes only two kinds of unticked ledger line, a blocking
decision ("a blocking decision in `decisions.md` still unticked" is a reason to ESCALATE) and an
open `default`, and says nothing of a finding line. An approver can then read an open finding line
as an unticked blocking decision and escalate on it alone.

Seen on 2026-12-21: 505's approver escalated only because of D1, a builder's finding, saying "The
line is unticked and carries no `default` marker, so I treat it as blocking". 505 sat under Needs
you until the person answered `seen` in `/sdlc-factory:decide`, a stop that asked them nothing,
while 504's finding D3, in the same train, went through the landing question as it should.

## Outcome

- `approver.md` says that an unticked ledger line of kind `finding` (`(…, finding)` in its
  parentheses) is neither a blocking decision nor a default: it is no reason to escalate, never an
  `- ESCALATED: D<n>:` line, never a look, and never listed under *Decisions to confirm*; the
  landing's question shows it, and its yes records it seen.
- Its *ESCALATE when* list says a blocking decision still unticked, never a finding line.
- A test in `tests/test_skills.py` pins both sentences, so a later edit of the prompt that drops
  them fails the gate.
- `./check.sh` passes.

## Adds or removes

It adds one rule to the approver's prompt, for a kind of ledger line the prompt never named. A
script check was weighed instead (`verdicts` refusing or mending an ESCALATE whose only reason is
an open finding line), but the script can't tell an approver's reason from its wording without a
second parser of the decision, and the prompt is where the approver learns the ledger's kinds; the
prompt rule fixes the cause.

## Affected

- **Area:** the factory's approver agent.
- **Files & components:** `plugins/factory/agents/approver.md`, `tests/test_skills.py`.
- **Downstream:** every factory run's approver session, and through it whether a change lands from
  Ready or sits under Needs you. No script, record or skill changes.
- **Contracts:** none. No WAIT, trailer, record or ledger format changes.

## Constraints

- A finding still open stays visible: the landing still lists it under *Findings to read*, and
  `/sdlc-factory:decide` still offers it to a person who wants to answer it first.
- What escalates still escalates: an open Critical or High review finding (a reviewer's verdict,
  not a ledger `finding` line), a blocking decision still unticked, a default escalated.

## Open questions

None.

## Approach

In `plugins/factory/agents/approver.md`, where *What you're given* describes the ledger's lines, add
one sentence on a line whose parentheses end `finding`: an agent's note for the person, raised
with `- FINDING:`, which asks nothing of the build, is shown by the landing and recorded seen by
its yes, and is never a reason to escalate, an `- ESCALATED:` line or a look. In the *ESCALATE*
paragraph, make "a blocking decision in `decisions.md` still unticked" read "a blocking decision
(never a `finding` line) …". Add `test_the_approver_never_escalates_on_a_finding_line` to
`tests/test_skills.py`, beside `test_the_approver_weighs_each_open_default`, asserting both phrases
in the flattened prompt.
