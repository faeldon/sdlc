---
id: 371
slug: undone-notes-as-nits
tier: 2
impact: minor
stage: shipped
created: 2026-12-14
opened: 2026-12-14T01:50Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-14-20
depends_on:
serves: [O3, O5]
origin: self
---

# 371 — The approver files nit-sized undone notes as nits, and the factory offers them to the next change on their paths

## Problem

A factory landing files every undone note in the approver's `decision.md` as an `[idea]` seed:
the approver's only dispositions are `→ seed:`, `→ dropped:` and `→ bug:`
(`UNDONE_RE` in `plugins/factory/scripts/factory.py`, read by `landing.read_proposals()`), and
`land` holds each seed in the change's `entries.md` for close to file. So the register grows by
3 to 7 entries a landing, most of them nit-sized follow-ups (a stale comment, a missing test
case, a wording) that will never be built as a change of their own. On 2026-12-14 it held 70
entries, 35 of them carried forward from landings, and 18 were filed that day alone.

The register already has a kind for these: a `[nit]` entry carries `Paths:`, `Cost:` and
`Value:`, and `sdlc.py nits --touching <paths>` finds the open nits on a set of files. A change
built by hand is offered them: `/sdlc:intent` lists the open nits touching a Tier 1 change's
paths, `/sdlc:spec` a Tier 2's, and those taken go on its `Nits taken in:` line and leave the
register when it ships. The factory path offers none: when the supervisor drafts a seed's intent
it takes "no nit but the group's", and the spec-writer takes "only the nits the intent names",
so a nit on a file is never offered to the next factory change that edits that file. Filing
undone notes as nits without that second part would only move the pile from ideas to nits.

## Outcome

- The approver can dispose of an undone note as `→ nit:`, with the note's paths, a cost and a
  value, and its prompt says when to use it rather than `→ seed:`: a small, local fix on named
  paths that a later change on those paths can take in.
- A factory landing files each `→ nit:` note as a `[nit]` entry with its `Paths:`, `Cost:` and
  `Value:` lines, in the change's `Close` commit as it files seeds today, and the landing's
  question shows it as a nit to file. A note with no disposition still falls back to a seed.
- When the factory drafts a change's intent from a seed, and when its spec-writer drafts a
  spec, the open nits touching the paths the change names are offered, as `/sdlc:intent` and
  `/sdlc:spec` offer them for a change built by hand; those taken go on its `Nits taken in:`
  line and leave the register when it lands.
- An approver reply in today's format reads exactly as it does now.
- **Moves O3:** fewer register entries a landing adds that no one will build, so `status`'s
  Next up stays a list of real work.
- **Moves O5:** small fixes ride along with the change already editing their code, rather than
  each costing a run of its own.

## Affected

- **Area:** the factory's approver, landing and seed path; core's register filing at close.
- **Files & components:** `plugins/factory/agents/approver.md`, `plugins/factory/scripts/factory.py`
  (`UNDONE_RE`, `land_parts()`), `plugins/factory/scripts/landing.py` (`read_proposals()`,
  `land`'s `entries.md`), `plugins/factory/skills/build/SKILL.md` (the seed path's intent
  drafting), `plugins/factory/agents/spec-writer.md`, `scripts/factory_records.py` (its copies
  of the undone-note parsing, if any), `scripts/sdlc.py` (close filing a held nit, if it doesn't
  already), the factory README, and tests.
- **Downstream:** every factory landing's question and `Close` commit; the register; `status`'s
  Next up; the factory's seed path and spec-writer.
- **Contracts:** the `decision.md` format the approver writes and `landing.py` reads; the copies
  of `factory.py`'s parsing in `scripts/factory_records.py`, pinned by `tests/test_modules.py`;
  "the register is committed only by `inbox-commit` or inside the `Close` commit"; the build
  skill's WAIT, whose question must still show what the yes approves.

## Constraints

- Nothing an approver proposes is filed without the landing's yes: a nit to file is shown in
  the landing's question, as nits from reviewers already are.
- A `[nit]` filed this way needs `Paths:`; a `→ nit:` with no paths is refused or falls back to a
  seed, never filed with none.
- The seed path still makes nothing before the build's yes, and the nits it offers are shown in
  that question.

## Open questions

- ~~How a `→ nit:` line carries its paths, cost and value: its own syntax, or the reviewers' nit form (`{<theme> <cost> <value>}`) that landing already reads?~~ Resolved: the reviewers' weights plus the bug's paths, `→ nit: <path>[, …]: <title> {<theme> <cost> <value>}`; anything unfileable is carried as a seed (spec R1, R2).
- ~~Does the factory's seed path offer touching nits in the intent the supervisor drafts, in the spec-writer's draft, or both, and how does the build's question show the ones taken?~~ Resolved: both — `seed`'s `offered_nits` for a Tier 1's Approach, the spec-writer's prompt for a Tier 2, and the seed's question names each nit taken beyond the group (spec R9–R14).
- ~~Does a filed nit count toward the landing's cap of 5 nits a change?~~ Resolved: no, an approver's nit is not counted against `NIT_CAP` (spec R6).
