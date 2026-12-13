---
id: 362
slug: revert-only-to-checks
kind: plan
created: 2026-12-13
updated: 2026-12-13
---

# 362 — A spec sends a revert-only requirement to checks.md, not a suite test · plan

> Tier 1 with five files, so a plan: the Approach is the spec.

## Files to change

- `plugins/factory/agents/spec-writer.md`: one sentence in the *Requirements are the point* bullet,
  pointing at the process doc's *Acceptance*.
- `templates/spec.md`: one clause in the Requirements prompt.
- `skills/spec/SKILL.md`: one clause in Step 3's **Requirements** bullet, which words the
  requirements' checks (it answers the intent's open question: yes).
- `plugins/factory/agents/reviewer-test.md`: *How each test could fail* says the CHANGE stands even
  when the spec's requirement names the suite test.
- `plugins/factory/agents/builder.md`: the `checks.md` paragraph says a spec naming a suite test for
  such a requirement gets the `checks.md` section instead, said in the report.
- `.sdlc/setup.json`: `sdlc.py record`, since it hashes `templates/spec.md`.

## Work order

One slice: prose only, no code path. Each edit points at the process doc's *Acceptance* rather than
restating where the line is.

## Tests

Every outcome is a sentence only a deliberate revert could remove, so each is a `checks.md`
section, not a suite test (the rule this change writes down). The gate's own `drift` check proves
`setup.json` matches the template.

## Rollback

`git revert` undoes it all; nothing is written outside the repo.
