---
id: 323
slug: checks-rerun-docs
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T05:15Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-08-13, 2026-12-08-15, 2026-12-08-25, 2026-12-08-14]
depends_on: [321]
serves: [O2]
origin: self
fixes: [2026-12-08-13, 2026-12-08-15, 2026-12-08-25]
---

# 323 — Who runs a host's command and who reruns a change's checks, said truly everywhere

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

314's and 313's reviews left five small untruths about two facts, each where a reader acts on it:

- **Who runs a host's command.** `_run_check()`'s docstring in `plugins/factory/scripts/factory.py`
  (line 5618) still calls it "the one place this script runs a host's command", though
  `_run_setup()` and `shots()` in the same script run host commands too (bug 2026-12-08-13). The nit
  2026-12-08-16 asks the same fix in `landing.py`'s words ("the one function that runs a host's
  check and build"), so the host-command lists agree.
- **Who reruns a change's checks.** `docs/FEATURES.md:166` says each `checks.md` block is one "ship
  reruns before it commits", leaving out the factory landing's `factory.py accept` (bug
  2026-12-08-15). `guide/process.md`'s checks block (around line 292) says the same, the guide every
  host reads (idea 2026-12-08-14, which asks whether it should say so).
- **What the landing's question says.** `plugins/factory/skills/land/SKILL.md`'s fullest question
  (line 144) says "its build check run once at the tip" where `land_question()` says "its slow gate
  run once at the tip", and leaves out the "failed, inconclusive or skipped skills' cases approved as
  shown" clause the script now words (bug 2026-12-08-25). The skill asks the printed question, so
  nothing is asked wrong; only its copy is stale.

## Outcome

- `_run_check()`'s docstring calls it the one function that runs a host's check and build, as
  `landing.py`'s now reads, and names `_run_setup()` and `shots()` as the other places
  `factory.py` runs a host's command.
- `docs/FEATURES.md`'s `checks.md` entry says ship reruns each block before it commits, and the
  factory landing reruns them through `factory.py accept`, before the commit and again as stacked.
- `guide/process.md`'s checks block says the same in a guide's terms, with `.sdlc/setup.json`
  recorded again (`sdlc.py record`) so `sdlc.py drift` reports nothing.
- The land skill's fullest question reads as `land_question()` words it today, "its slow gate" and
  the cases' approval clause included.
- `./check.sh` passes, `test_feature_map.py` and the docs tests included.
- **Moves O2:** a host reading the guide, a reader of the feature map, and a session reading the
  land skill each learn the same truth the code holds.

## Affected

- **Area:** docs and docstrings
- **Files & components:** `plugins/factory/scripts/factory.py` (`_run_check()`'s docstring only),
  `docs/FEATURES.md`, `guide/process.md`, `.sdlc/setup.json`, `plugins/factory/skills/land/SKILL.md`
- **Downstream:** hosts reading the process guide (it reaches them through `/sdlc:setup`'s drift
  nudge); sessions reading the land skill
- **Contracts:** "This repo's process docs hold only its answers" (the edit is the guide's, never
  mirrored into `.sdlc/SDLC.md`); a change that edits `guide/` runs `sdlc.py record`; `breaking`
  is untouched (no heading the script reads changes)

## Constraints

- No code changes behaviour: only docstrings and docs.
- The guide's checks block stays a block the setup reads by heading, its heading unchanged.

## Open questions

- ~~Should the process guide say who reruns a factory change's checks (2026-12-08-14)?~~
  Resolved: yes, one sentence, since a host running the factory meets that rerun at every landing.

## Approach

Edit `_run_check()`'s docstring to "the one function that runs a host's check and build", naming
`_run_setup()` and `shots()` as `factory.py`'s other host commands. In `docs/FEATURES.md`'s
`checks.md` entry, add that the factory landing reruns each block through `factory.py accept`,
before its commit and again as stacked. In `guide/process.md`'s checks block, add the same sentence
in a guide's terms, then run `sdlc.py record` from this checkout so `.sdlc/setup.json` matches.
In `plugins/factory/skills/land/SKILL.md`, bring the fullest question's text in line with
`land_question()`: "its slow gate run once at the tip", and the cases' approval clause, "its
failed, inconclusive or skipped skills' cases approved as shown".

Nits taken in: 2026-12-08-16.
