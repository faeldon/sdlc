---
id: 676
slug: survey-of-tests-and-structure
tier: 2
impact: minor
stage: shipped
created: 2026-12-29
opened: 2026-12-29T14:27Z
updated: 2026-12-30
shipped: 2026-12-30
idea: 2026-12-29-6
depends_on: [674]
serves: [O4]
origin: self
---

# 676 — A survey of tests and structure the retrospective points at

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retrospective says when the tests or the structure deserve a look, but nothing takes the
look.

- **Its pruning pass reads no test and no code.** It names at most ten slow cases. On the quiet
  run of 2026-12-29 (11,396 cases, 8,172 test-seconds) those ten held 4.6% of the time, while the
  ten costliest test files held 62%.
- **Its structure seeds have been module moves.** The last two retrospectives filed five, all
  moves, and `factory.py` is larger than before its split. The pass weighs "a hotspot or growing
  code file that a coupled pair backs" for a split, from git alone, with no cost beside it.
- **The look that worked was done by hand.** On 2026-12-29 eighteen readers gave 179 test
  findings and 24 code findings, each checked by a second reader. The checks mattered: 40 of the
  179 were weakened, and 19 of the 24 code findings were cut or refuted. 58% of the corrected
  saving was shared setup and running in-process, which no list the retrospective prints points
  at. That run was a one-off workflow, with no skill a host could run.

The person's decisions: bad test design is often a sign of bad design in the code under test, so
the two are reviewed together, in one skill and one session; hosts must be able to use it; where
the code's design causes test cost, the code changes first.

## Outcome

- One read-only core skill, working name `survey`, that a person runs when the retrospective
  points at it or when they choose.
- A script command prints its reading list: the costliest test files and code units, joined by
  path from git and from the last committed retrospective report's rows, with the report's age.
  It runs no host command and never the suite.
- One question prices the agent runs before any starts, its preview the reading list.
- Readers read the costliest test clusters, the test harness and the code units the tests pay
  for; a second reader tries to refute each finding and gives a corrected figure. A finding that
  changes production code says what the fix would break and what still covers the behaviour.
- One report under `.sdlc/reports/`, with a Tests list and a Code list, each finding with its
  verdict and corrected figure, and one printed `/sdlc:idea …` line per theme for the person to
  type. It files nothing itself.
- With no cost rows in the last report, it reports drifted tests, says cost is unmeasured and
  proposes no structure seed.
- The retrospective names the command in one end line when a deeper look is due.

- **Moves O4:** a retrospective's direction on tests and structure rests on findings that were
  read from the code and survived a refutation, not on a list of slow cases.

## Adds or removes

It adds a skill, a read-only command and one end line in the retrospective's skill, and may
remove the retrospective's pruning-seed paragraph and its "weighed for a split" clause. Why a
fact or a built-in would not do: the reading list is a fact and the readers are the built-in
Explore agent, but the hand-run showed that readers alone overstate (40 of 179 weakened, 19 of
24 cut), so the refute step is the one prescription this change argues for. The two reader
scopes, the reading order and the correctness skeptic are further prescriptions the spec must
justify one by one or leave out.

## Affected

- **Area:** a new core skill and its command; the retrospective's skill.
- **Files & components:** `skills/<name>/SKILL.md`, `scripts/retro.py` or `scripts/sdlc.py` (the
  command, built on `_lookback()`, `hotspots()`, `co_change()`, `largest()`, `drifted_tests()`
  and `report_rows()`), `skills/retro/SKILL.md`, `tests/test_skills.py`, `tests/test_registry.py`,
  `tests/test_surface.py`, `docs/FEATURES.md`, `docs/PROCESS.md`, `docs/REFERENCE.md`,
  `README.md`, `AGENTS.md`.
- **Downstream:** every host, as a skill it may run; the retrospective's Step 7 in every host.
- **Contracts:** the skills' invariants (`name`, description, `disable-model-invocation`,
  `allowed-tools` with a rule per command, one WAIT in a dialog with a named preview);
  `_evidence()` is the only place a host's retro commands run; nothing is written before the
  WAIT; `READ_ONLY` and its allow rules; the feature and process maps; `agents/` is a pinned set;
  `INSIGHT_LEFT_OUT`; the Design rule and O7, which counts the new prose.

## Constraints

- It depends on change 674: the per-kind lists, the report's Tests section and this repo's cost
  rows. Without committed rows it still runs, in its no-cost-rows form.
- Read-only but for its report: no edit to tests or code, no entry filed, no host command run.
- No separate architecture skill, lens argument, side file or second due rule; no shipped pitfall
  catalogue, score, parser or import graph; no new agent file, guide slot, defaults file or
  config key; no status nudge; no whole file as a unit. The design notes say why each was cut.
- It names no test runner and fixes no row unit, so any host can use it.
- No `model:` in the skill's frontmatter; any model advice is one line shown with the question.
- Raw host output and `retro.evidence` never enter a reader's prompt.

## Open questions

- ~~Is it built before a retrospective has committed the Tests section and the cost rows? The notes recommend one retrospective run on the rows first; until then a first run here mostly re-finds the 2026-12-29 findings.~~ Resolved: built now, by the person's yes on 2026-12-30; a first real run is the person's to time.
- ~~Is a skill needed over the built-in Workflow tool at all? The hand-run used a workflow.~~ Resolved: a skill, so hosts can run it (spec, Alternatives rejected).
- ~~The skill's name: `survey`?~~ Resolved: `survey` (R9).
- ~~Two reader scopes and a correctness skeptic from the first version, or one reader per unit, with the rest decided after one real run? The two skeptics disagree.~~ Resolved: two scopes, per cluster or unit plus a harness reader, each with a checker; no separate correctness skeptic (R13, Alternatives rejected).
- ~~The reader: the built-in Explore agent, granted as `Agent(Explore)`? The docs page should be checked before the spec relies on that form.~~ Resolved: `Agent(Explore)` (R10); the spawn is confirmed by the person's run (Verification).
- ~~May indicator row names and test ids from the committed report enter a reader's prompt?~~ Resolved: yes, committed text only, never a host command's output (R6, R13).
- ~~Does the retrospective's end line replace its pruning seed, or sit beside it? Drift alone makes `tests.due` true at every retrospective here, so the line would always print.~~ Resolved: it replaces the pruning seed (R14).
- ~~Committed rows only, or a live `retro.indicators` run?~~ Resolved: committed rows only, with their age (R1, R6).
- ~~How do the themes reach the register: one printed line per theme?~~ Resolved: one printed `/sdlc:idea` line per theme (R13).
- ~~How is a unit with an open seed recognised, so it is not read again?~~ Resolved: not recognised; `--paths` leaves such units out (Alternatives rejected).
- ~~How is the skill's use counted, when a run outside a change is `unmeasured`?~~ Resolved: `SKILL_RUNS` marks it `outside`, so its use reads `unmeasured`; the report records its runs (R9).
- ~~The default size: three test clusters, the harness reader and three code units?~~ Resolved: three clusters, the harness reader and three units, a checker each (R2 to R4).
- ~~How is the model advice worded?~~ Resolved: no model advice line (Alternatives rejected).
- ~~Which rows rank, where a host prints several units?~~ Resolved: only the unit `--unit` names ranks (R3).
