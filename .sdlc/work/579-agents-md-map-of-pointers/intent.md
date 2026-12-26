---
id: 579
slug: agents-md-map-of-pointers
tier: 1
impact: none
stage: shipped
created: 2026-12-26
opened: 2026-12-26T00:05Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-12
depends_on:
serves: [O3, O5]
origin: self
---

# 579 — Cut AGENTS.md's Architecture section to a map of pointers

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

AGENTS.md's `## Architecture` runs to exactly 400 lines, the cap
`test_agents_md_architecture_stays_a_map` (`tests/test_feature_map.py`) allows: about 5,160 words
that every session and every factory agent loads through `.claude/CLAUDE.md`. Its opening says each
rule's detail is said once, where its pointer leads, but its largest blocks restate that detail:
*Writes before a WAIT* (30 lines, the block cap) lists all ten exceptions in full, *The factory*
(30) and *Autopilot* (21) restate `factory.py`'s and `autopilot.py`'s docstrings and the factory
README, *Landing through a pull request* (25) restates `closing.py`'s docstring, *Updates* (24)
lists the caches whose rules `updates.py` and their readers hold, and *Modules loaded by path* (18)
names every module twice.

With no headroom, any open change that adds a line to the map is ejected at the landing gate once
it is stacked on another that did: 545 on 2026-12-24 (404 lines, after 543 and 546), and 561
several times since, most recently at 401 with 558 under it. 561 waits on this change now.

## Outcome

- `## Architecture` runs to about 300 lines, well under the 400-line cap, which stays as it is, so
  the headroom takes several open changes that each add a line or two.
- Each block keeps what a session needs to find its way: the boundary, the rule no one function
  shows, and the pointer (a function, a docstring, a doc section). The detail it restated is said
  once, where the pointer leads.
- Any detail no docstring or doc holds yet is moved into the one the block points at, never dropped:
  nothing a reader of today's map can learn is lost.
- Every test that reads AGENTS.md passes unchanged, the names and phrases they pin included
  (`git_env()`, the state-write caches, each module path, the skills' cases' wording).
- 561 lands with no patch round once this lands.
- **Moves O3:** a change that adds to the map no longer stops at the landing gate for want of room,
  so it lands on its first train.
- **Moves O5:** every session and every factory agent loads about a quarter fewer words of AGENTS.md.

## Adds or removes

Removes about 100 lines from AGENTS.md and adds nothing to the rules. Where a docstring lacks a
detail the map held, the detail moves there, so a docstring may grow by the lines the map loses.
Raising `MAP_LINES` would do the job for a while but was set aside: AGENTS.md loads into every
session, so a bigger cap only delays the same ejections and grows that cost.

## Affected

- **Area:** the contributor docs and the scripts' docstrings; no behaviour.
- **Files & components:** `AGENTS.md`'s `## Architecture`; the docstrings its pointers lead to
  (`factory.py`, `autopilot.py`, `closing.py`, `updates.py`, `landing.py`, `train.py` and the like)
  where one lacks a detail; `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` only where a pointer
  leads there.
- **Downstream:** every session and factory agent in this repo, which load AGENTS.md; the tests that
  pin its phrases. No host reads it.
- **Contracts:** `test_agents_md_architecture_stays_a_map` (400 lines, 30 a block); the tests in
  `tests/test_modules.py`, `tests/test_host_cases.py`, `tests/test_skills.py` and
  `tests/test_factory_docs.py` that read AGENTS.md; *Invariants the tests enforce* is not touched.

## Constraints

- No rule is lost: each line cut is either said where its pointer leads already, or moved there.
- `## Invariants the tests enforce` is out of scope.
- No change to code behaviour; docstring edits only.
- Build it alone, on a base where 555 has landed (it has), so nothing needs resolving.

## Open questions

- Should 2026-12-23-15 (warn when open changes together push the section past its cap) be retired
  once this lands, since the headroom may make it unneeded? The landing can show it; retiring it is
  the person's call.

## Approach

Go block by block through `## Architecture`, largest first. For each, keep the sentence or two that
says what the boundary is and the rule a session must not break, and a pointer to where the rest is
said. Before cutting a sentence, find it in the docstring or doc the pointer names; where it isn't
there, move it into that docstring in the same words. Keep every phrase a test reads (grep `tests/`
for `AGENTS.md` first). Aim for about 300 lines in all with no block over 20. Check with
`./check.sh`, and with a line count of the section.
