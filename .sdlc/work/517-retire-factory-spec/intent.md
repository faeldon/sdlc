---
id: 517
slug: retire-factory-spec
tier: 2
impact: major
stage: shipped
created: 2026-12-21
opened: 2026-12-21T15:31Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-20-17
depends_on:
serves: [O5, O6]
origin: self
---

# 517 — Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two things the retrospective of 2026-12-20 found about how a factory change gets and keeps its spec.

- **A skill nobody runs.** `/sdlc-factory:spec` (`plugins/factory/skills/spec/`) hasn't run here
  for three retrospective windows, and none of the five host repos read shows a run of it. Every
  Tier 2 change got its spec through `/sdlc-factory:build`'s spec-writer, behind the build's own
  question, and a spec written without a build is `/sdlc:spec`'s. The skill is still a WAIT skill
  to keep in step, a set of `allowed-tools` rules, a row in `docs/FEATURES.md` and
  `docs/PROCESS.md`, and a name the build skill, the factory README, the board and the metrics
  still mention.
- **A spec the build can only add to.** Once a spec is approved, no agent edits it: the script's
  fixed edits add a requirement (`add a requirement:`, `amend`, `amend_spec()`), move one to
  Verification (`move`, `move_spec()`), or write a Tier 1's spec (`upgrade`). A person's answer that
  rewords or drops a numbered requirement, `follow R<k> over R<n>` included, lives in
  `decisions.md` alone, so the spec and the ledger can disagree, and the reviewers and the approver
  read a requirement the person has already changed. A host once had to rewrite a spec by hand for
  it.

## Outcome

- `/sdlc-factory:spec` is gone from the plugin, with a `.sdlc/deprecations.toml` entry pointing at
  `/sdlc-factory:build` and `/sdlc:spec`, and nothing in the repo still names it as a skill to run
  (history and past retrospectives aside). `/sdlc:spec` and `sdlc.py lookup` stay, since
  `/sdlc:intent` and `/sdlc:spec` call `lookup` for a host's issue fields: unmeasured, not unused.
- A person's blocking answer starting `change R<n> to: <words>` makes the script edit `spec.md` once,
  the requirement's text replaced and marked `(changed by D<n>)`; one starting `drop R<n>` strikes it,
  marked `(dropped by D<n>)`, its number kept, as `amend_spec()` and `move_spec()` mark theirs. A
  rerun finds the edit made and makes none. The builder offers these where it now offers `follow R<k>
  over R<n>`, and the next review reads the spec as it now stands.
- Only the person's answer runs it: no agent edits an approved spec, and autopilot never takes it,
  as it never moves or amends one.
- Tests show each, and `./check.sh` passes.

## Adds or removes

It removes a skill and every rule, test and doc line that is about it alone. It adds a fourth fixed
edit to an approved spec, beside `amend` and `move`, which closes the gap between the ledger and the
spec instead of adding a rule to keep them apart. Leaving the change in `decisions.md` alone, as
today, adds nothing but keeps the two disagreeing.

## Affected

- **Area:** the factory's skills, its spec edits, and the docs and tests that name them.
- **Files & components:** `plugins/factory/skills/spec/` (removed); `plugins/factory/skills/build/`
  (`SKILL.md` and `answers.md`, the answer that changes or drops a requirement);
  `plugins/factory/scripts/factory.py` (the new edit beside `amend_spec()` and `move_spec()`, its
  command and its `verdicts` step); `plugins/factory/agents/builder.md` (what it offers);
  `plugins/factory/scripts/autopilot.py` (never takes it); `plugins/factory/README.md`,
  `docs/FEATURES.md`, `docs/PROCESS.md`, `.sdlc/deprecations.toml`; `scripts/board.py` and
  `scripts/metrics.py` where they name the skill; `tests/test_skills.py`, `tests/test_surface.py`,
  `tests/test_feature_map.py` and the factory tests.
- **Downstream:** hosts that installed the factory, whose sessions offer `/sdlc-factory:spec` today;
  the board's and the metrics' readings of past runs that name it, which read history and keep
  working; the retrospective's `surface`, built from the skill folders.
- **Contracts:** a skill's WAIT step (SDLC.md: always Tier 2); no agent edits an approved spec,
  `move` and `amend` its only edits, each a fixed one on the person's answer (AGENTS.md, *The
  factory*); autopilot never moves a requirement (AGENTS.md, *Autopilot*); `tests/test_skills.py`'s
  list of skills that write; `tests/test_feature_map.py`'s maps.

## Constraints

- What history holds keeps reading: a past run's records, metrics or board figures that name the
  retired skill still parse, as a path kept for good, not a shim.
- The new edit is one fixed edit, made by the script, never an agent's Edit, and never under
  autopilot.
- A changed or dropped requirement keeps its number, so every reference to it in the ledger,
  reviews and tests still points at it.

## Open questions

- ~~Does `drop R<n>` strike the line in place (`~~R3. …~~ (dropped by D<n>)`) or replace its text
  with the marker alone, as `move` does?~~ Resolved: it strikes the text in place, its prefix and
  number outside the strikethrough (R10).
- ~~Does the retired skill's name need a deprecation entry at all, or is the folder's removal enough,
  with the deprecation file only for code shims?~~ Resolved: no entry; the file holds code shims, and
  `RETIRED_NAMES` guards the name (R3).
- ~~Where does the board or `metrics.py` still name `sdlc-factory:spec`, and does each read history
  (kept) or the live skill list (removed)?~~ Resolved: the board's next step changes (R6);
  `metrics.py` reads history and keeps the name (R5).
