---
id: 295
slug: docs-and-style-paydown
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T08:36Z
updated: 2026-12-07
shipped: 2026-12-07
idea: [2026-11-22-49, 2026-11-22-51, 2026-11-19-27, 2026-12-07-22]
depends_on: [293]
serves: [O5]
origin: host
fixes: [2026-12-07-22]
---

# 295 — Pay down the docs and style nits, and tell the supervisor to run the gate in the background

## Problem

The register holds 14 open `docs` and `style` nits, each past the process doc's threshold of 5 for
its theme, the oldest from 2026-11-19: over-long lines in `docs/REFERENCE.md`, `AGENTS.md`,
`plugins/factory/README.md`, `skills/intent/batch.md` and the factory agents, docstrings and
missing comments in `scripts/sdlc.py` and `scripts/indicators.py`, a reason `docs/CONTRIBUTING.md`
leaves out, and `# fmt: skip` pragmas in two test files. The retrospective of 2026-11-22 asked for
both themes to be paid down in one change (2026-11-22-49, 2026-11-22-51), and 2026-11-19-27 asks
for the factory agents' prose lines past 100 columns to be rewrapped: eight agents its entry names
still have them, and six more have gained some since.

A host's supervisor session also reported that `plugins/factory/skills/build/SKILL.md` gives the
`gate` step as a bare command, so a supervisor following it literally runs a multi-minute check in
the foreground and blocks its person (2026-12-07-22), though the skill promises the supervisor
never waits on an agent and says `run_in_background` for `agent` and `park --wait`.

## Outcome

- Each nit below is fixed, or retired on the change's commit as stale where the code has moved
  past it: no line it names runs past the file's wrap, each comment or sentence it asks for is
  there, and no `# fmt: skip` stays where a plain form formats normally.
- The factory agents in `plugins/factory/agents/` keep their prose within 100 columns, beyond
  frontmatter descriptions and example lines that can't wrap.
- The build skill says to run `gate`, and every other script step that can take minutes, with
  `run_in_background`, then read its JSON when it exits, as it says for `agent`.
- Nothing a skill or the script does changes; the suite and `claude plugin validate --strict` pass.

## Approach

Nits taken in: 2026-11-19-28, 2026-11-20-52, 2026-11-20-57, 2026-11-21-9, 2026-11-22-22, 2026-11-22-27, 2026-11-22-30, 2026-12-05-1, 2026-11-20-12, 2026-11-21-3, 2026-11-21-4, 2026-11-21-16, 2026-11-21-44, 2026-11-21-52.

- Check each nit against today's file first (several have moved lines since they were filed), and
  fix it there: rewrap a paragraph to its file's width without changing a word, add the comment or
  sentence the nit asks for, split the docstring it names.
- Rewrap the prose lines past 100 columns in every agent under `plugins/factory/agents/`, leaving
  frontmatter, code fences and example lines as they are.
- In `tests/test_train.py` and `tests/test_autopilot.py`, drop each `# fmt: skip` whose literal
  formats acceptably without it; keep one only where the formatted form is plainly worse, and say
  which were kept and why in `notes.md`.
- In the build skill, add one sentence on the `gate` step, and the same where `cases` and `accept`
  run, saying to run it with `run_in_background` and read its JSON when it exits. Keep
  `tests/test_skills.py`'s rules satisfied (each command still has its rule).
- The refactor nits 2026-11-22-51 also named are out of scope: four remain, under the threshold,
  and two touch code another change is moving.
- **Moves O5:** the docs a session reads stay readable, and a supervisor's session is no longer
  blocked for minutes by a step it was told to run in the foreground.
