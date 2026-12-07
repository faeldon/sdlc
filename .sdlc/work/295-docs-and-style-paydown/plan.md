---
id: 295
slug: docs-and-style-paydown
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 295 — Pay down the docs and style nits, and tell the supervisor to run the gate in the background · plan

> Written after reading each nit's file as it stands today. A Tier 1 change; its Approach touches
> more than a couple of files, so it gets this plan.

## Files to change

- `plugins/factory/agents/*.md`: rewrap prose lines past 100 columns (2026-11-19-27,
  2026-11-19-28), leaving frontmatter, fenced blocks and example lines as they are. No word
  changes.
- `docs/REFERENCE.md`: rewrap the paragraphs 2026-11-20-12, 2026-11-20-57, 2026-11-21-3 and
  2026-11-22-22 name, found by their text (each has moved lines since it was filed).
- `plugins/factory/README.md`: rewrap the paragraph 2026-11-22-27 names.
- `AGENTS.md`: rewrap the *Setup* paragraph's short line (2026-11-21-16).
- `skills/intent/batch.md`: rewrap the two `origin:` lines (2026-11-21-4).
- `docs/CONTRIBUTING.md`: add the sentence saying the pin of `preflight`/`ship` to the base
  branch's script also closes a hole (2026-12-05-1).
- `scripts/sdlc.py`: a comment on `update_line`'s first form (2026-11-21-9) and one on the nit
  claim check beside `_claimed_by` (2026-11-22-30).
- `scripts/indicators.py`: split `_names()`'s docstring into two sentences (2026-11-20-52).
- `tests/test_train.py`, `tests/test_autopilot.py`: drop each `# fmt: skip` whose statement
  formats acceptably without it, and run `ruff format` on the two files (2026-11-21-44,
  2026-11-21-52); those kept are named in `notes.md`.
- `plugins/factory/skills/build/SKILL.md`: the `gate` and `open-seed` steps say to run them with
  `run_in_background` and read their JSON when they exit (2026-12-07-22; `open-seed` runs the
  host's `worktree_setup`, allowed 15 minutes, added in round 2).
- `plugins/factory/skills/land/SKILL.md`: the same for `cases` and `accept`, which run there, not
  in the build skill.

## Work order

1. Agents rewrap, then run the tests that read the agents' text.
2. Docs rewraps and the CONTRIBUTING sentence, then the docs tests.
3. Comments and docstring in `sdlc.py` / `indicators.py`, then `ruff check`.
4. `# fmt: skip` pass on the two test files, then those two files' tests and `ruff format
   --check`.
5. The background sentences in the build and land skills, then `tests/test_skills.py`.

Each step leaves the tree working; none changes behaviour.

## Tests

No behaviour changes, so no new suite test. Outcome bullets are proved by:

- Agents within 100 columns: an acceptance check in `checks.md` (prose lines outside fences and
  frontmatter in `plugins/factory/agents/*.md` are ≤ 100 columns, but for named example lines).
- Build skill names `run_in_background` on the gate step: an acceptance check.
- Comments and sentences present: acceptance checks grepping a short token each.
- Nothing changes: the existing suites for the files touched (`test_skills.py`,
  `test_factory_docs.py`, `test_feature_map.py`, `test_defaults.py`, `test_train.py`,
  `test_autopilot.py`), then the gate.

## Rollback

`git revert` undoes all of it: docs, comments and test formatting only. Nothing is written outside
the repo.
