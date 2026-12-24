---
id: 552
slug: cut-supervisor-prose
tier: 2
impact: patch
stage: shipped
created: 2026-12-24
opened: 2026-12-24T11:21Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-2
depends_on: [550]
serves: [O7]
origin: self
---

# 552 — The supervisor's prose is cut to a goal and the facts the scripts print

## Problem

The supervisor reads more prose than any other part of the plugin. `plugins/factory/skills/build/SKILL.md` is about 51 KB (8,000 words, 12,744 tokens), its seven side files (`answers.md`, `hold.md`, `park.md`, `patch-round.md`, `rerun.md`, `seed.md`, `words.md`) another 44 KB (11,062 tokens), and `plugins/factory/prompts/orienting.md` (12.5 KB, 2,200 words) is printed whole by the factory's `SessionStart` hook after every context summary. Retrospective 2026-12-24 counted the build skill edited by 8 of the window's 59 changes and `orienting.md` by 7: each new script output brought a paragraph telling the supervisor how to read and word it.

Much of that prose restates what a script already decides or prints. The build skill describes field by field what `start`, `verdicts`, `sweep`, `fresh` and `patch-verdicts` print, and when each step applies, though `verdicts`' `next` already names the one step and `factory.py agent` refuses any other. `orienting.md`'s *Reading and judging* explains how to weigh `status`, the sweep and the train, which `/sdlc:status`'s own Step 3 and its `factory.md` now hold since 524 made that report the one update layout. This is the steering the product doc's *Principles* (549) say to remove: prose dictating how the model thinks and organises its work, where facts and tools would do. It is M36's fourth removal, after 550 (2026-12-24-1) cuts the evidence check's citation rules.

## Outcome

- `orienting.md` holds the supervisor's goal, the reads that start each update (`status`, `sweep`, `train`, `instruct --list`) and the pointer to `/sdlc:status`'s layout, and none of the weighing that layout or a script's output already says. Its size falls by at least half, measured in bytes against the base branch.
- The build skill's `SKILL.md` and side files keep each step's command, each WAIT (its literal question, its dialog, its preview and what only a yes approves), every refusal and guard, every named write before a WAIT, and each condition that reads a side file, and drop what restates a script's output or decision. Their combined size falls by at least a third, measured in bytes against the base branch.
- `tests/test_skills.py`, `tests/test_supervisor.py` and the factory's skill tests still pass unchanged in what they assert: every WAIT, `allowed-tools` rule, side-file condition and script call they pin is still there.
- **Moves O7:** the tokens the supervisor reads per session, the build skill and `orienting.md` together, fall release on release, with no rise in the factory's stops, rework or escapes at the next retrospective.

## Adds or removes

It removes prose and adds none. Where a removed paragraph carried a fact the supervisor still needs and no script prints, the spec decides between keeping a line and having the script print it; a new script field is the only addition this change may make, and only where it replaces prose.

## Affected

- **Area:** the factory's supervisor: its build skill and its orienting prompt.
- **Files & components:** `plugins/factory/skills/build/SKILL.md` and its side files, `plugins/factory/prompts/orienting.md`, the tests that pin their text (`tests/test_skills.py`, `tests/test_supervisor.py`, and the factory's tests reading `skills/build`), and `docs/FEATURES.md` or the factory README where they quote the cut text.
- **Downstream:** every supervisor session, in this repo and in any host with the factory: the skill is the contract for when it asks and what it runs. The skills' cases in `evals/` that drive the build skill read it too.
- **Contracts:** each WAIT step (what it approves, and when), which the process doc makes always Tier 2; the skills' invariants in AGENTS.md (one WAIT heading, `AskUserQuestion` with 2–4 answers, previews, narrow `allowed-tools`, side files named in `SKILL.md`); the factory's rule that the supervisor never builds, reviews or edits code; the named writes before a WAIT.

## Constraints

- No WAIT is loosened, moved or reworded beyond what the script prints for it: the question stays `start`'s, asked literally.
- No guard the skill names is dropped: refusals stop, `HEAD` moving stops, a mend is once a round, nothing is committed.
- The person's update layout stays `/sdlc:status`'s Step 3 and its `factory.md`: this change points at them, never restates or changes them.
- Built after 550 lands, so the two M36 removals are watched one at a time.

## Open questions

- ~~Which of `orienting.md`'s sections the supervisor still needs that no script prints?~~ Resolved: six one-line facts stay; the picks, *Noise to filter* and *Claude Code's own features* go (spec R8, R9).
- ~~Does a side file whose condition rarely holds (`park.md`, `rerun.md`) fold into one?~~ Resolved: no, each keeps its own file (spec R6).
- ~~Should `start` or `verdicts` print a field that replaces a paragraph?~~ Resolved: no, they already word the question and name the step (spec R11).
- ~~Is a skills' case in `evals/` run on the build skill?~~ Resolved: none drives it; the new guard and command tests are the evidence (spec R4, R5).
