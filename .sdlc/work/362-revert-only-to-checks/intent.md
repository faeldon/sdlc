---
id: 362
slug: revert-only-to-checks
tier: 1
impact: patch
stage: shipped
created: 2026-12-13
opened: 2026-12-13T15:04Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-13-24
depends_on:
serves: [O5]
origin: self
closes: [358]
fixes: [2026-12-13-24]
---

# 362 — A spec sends a revert-only requirement to checks.md, not a suite test

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The spec-writer's instructions (`plugins/factory/agents/spec-writer.md`) and `templates/spec.md`
tell each requirement to name "the test that would fail without it", and never say that a
requirement only a deliberate revert could break (a file removed, a name retired, a sentence added
to a doc) goes to a `checks.md` section. The spec-writer lists a `checks.md` section only as one
kind of check a requirement may name. The builder's instructions (`builder.md`) and reviewer-test's
(`reviewer-test.md`) do send such a check to `checks.md`, and `guide/process.md`'s *Acceptance*
says where the line is, but a builder follows the approved spec's check over its own rule, and
reviewer-test accepted the suite test because the spec named it.

A host landed three such tests in one change, and an audit of the same repo then found about 60
more of the kind (tombstones, prose pins, exact-list pins) accumulated over earlier changes: tests
every later gate pays for, which nothing but a revert can fail (issue #358).

## Outcome

- The spec-writer's instructions say that a requirement only a deliberate revert could break names
  a `checks.md` section as its check, never a new suite test, citing the process doc's
  *Acceptance*.
- `templates/spec.md`'s Requirements prompt says the same in a clause, so a spec written by hand
  is asked it too.
- reviewer-test's instructions say a suite test only a revert could fail is a CHANGE asking for a
  `checks.md` section, even when the spec's requirement names the test.
- The builder's instructions say that when an approved spec names a suite test for a revert-only
  requirement, it writes the `checks.md` section instead and says so in its report, rather than
  following the spec into the suite.
- **Moves O5:** a host's suite stops growing tests that only a revert can fail, so each gate runs
  less for the same assurance.

## Affected

- **Area:** the factory's agent prompts and the spec template.
- **Files & components:** `plugins/factory/agents/spec-writer.md`,
  `plugins/factory/agents/reviewer-test.md`, `plugins/factory/agents/builder.md`,
  `templates/spec.md`; perhaps `skills/spec/SKILL.md` if it words the same rule.
- **Downstream:** every host's specs drafted after this, and their factory reviews; a host's own
  `.sdlc/templates/spec.md`, if it overrides the template, keeps its own words.
- **Contracts:** `templates/` keeps one shape (`tests/test_defaults.py`); a template change runs
  `sdlc.py record` so `.sdlc/setup.json` matches what ships, if `drift` reads it; nothing public
  names the agent.

## Constraints

- The suite still holds regression and compatibility tests: only a requirement a deliberate revert
  alone could break moves to `checks.md`.
- No rule is restated where it already lives: the prompts point at the process doc's
  *Acceptance* rather than copying it.

## Open questions

- Should `/sdlc:spec`'s own skill, which drafts a spec by hand, say it too?

## Approach

Add one sentence to the spec-writer's *Requirements are the point* bullet: a requirement only a
deliberate revert could break names a `checks.md` section as its check, never a new suite test
(the process doc's *Acceptance*). Add a clause to `templates/spec.md`'s Requirements prompt saying
the same. In `reviewer-test.md`'s *How each test could fail*, add that this holds even when the
spec's requirement names the test. In `builder.md`'s `checks.md` paragraph, add that a spec naming
a suite test for such a requirement gets the `checks.md` section instead, said in the report. Check
`skills/spec/SKILL.md` for the same rule and add the line if it words requirements' checks. Run
`sdlc.py record` from the change's checkout if `drift` reports the template.
