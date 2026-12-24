---
id: 549
slug: simple-harness-rule
tier: 1
impact: none
stage: shipped
created: 2026-12-24
opened: 2026-12-24T08:16Z
updated: 2026-12-24
shipped: 2026-12-24
proposed: [I1]
idea: 2026-12-23-23
depends_on:
serves: [O7]
origin: self
---

# 549 — Every change applies the simple-harness principles, written once in the product doc

## Problem

On 2026-12-23 the plugin took "simple harness" as a product philosophy above its goals, and
Retrospective 2026-12-24 wrote its outcome, O7 (Simple harness), into `.sdlc/PRODUCT.md` and M36
into the direction doc. The principles themselves are written nowhere a change reads them. The
product doc has no `## Principles` section and no bet for the philosophy (proposed intent I1, still
open), AGENTS.md gives a session no design rule that asks for them, and `.sdlc/REVIEW.md` has no
class a reviewer can raise when a change adds the very thing O7 wants gone. So each change still
reaches for more prose, another fixed step or a script where Claude Code already has a built-in,
and nothing in its review names that as a cost. M36's removals (seeds 2026-12-24-1 to -5) are
chained behind this one.

Two limits shape where it goes: AGENTS.md's `## Architecture` section is at its 400-line cap
(`test_agents_md_architecture_stays_a_map`), and `.sdlc/REVIEW.md` holds only this repo's answers
to `guide/review.md`, under the guide's headings, never restating it.

## Outcome

- `.sdlc/PRODUCT.md` has a `## Principles` section after `## Problem`, holding the four principles:
  keep what controls what the model may do (the person's yes at each stage that writes, the named
  pushes, the records ledger, risk read from the base branch) and remove what dictates how it
  thinks or organises its work; give a model facts or a tool rather than more prose when it misses
  a step; use a Claude Code built-in (background sessions, `claude agents`, messages between
  sessions, worktrees, plan mode) where one covers the job, keeping a script only where it is a
  guard; and delete before adding, a change that adds a prescription saying why a fact, a tool or
  a built-in wouldn't do. Its `## Bets` gains one: removing a prescription costs no rise in
  escapes, rework or stops, which the retrospective's figures would break. Every `- O<n>.` line is
  unchanged, so `sdlc.py retro`'s `product.items` reads the same.
- AGENTS.md has a short design rule, outside `## Architecture`, that points at the product doc's
  Principles rather than restating them, and `test_agents_md_architecture_stays_a_map` still
  passes with the section at or under 400 lines.
- `.sdlc/REVIEW.md` has a `## Pass 3 — Cost and simplification` heading holding one class, "a
  prescription added where a fact, a tool or a built-in would do", with what it looks like in this
  repo, and `tests/test_defaults.py`'s checks that the review doc holds only answers still pass.
- The next retrospective's follow-through scores I1 done by this change's `proposed:` line.
- **Moves O7:** a change that adds prose, a fixed step or plugin plumbing is asked, at review, why
  a fact, a tool or a built-in wouldn't do, so what the plugin says to the model stops growing by
  default.

## Adds or removes

It adds a section to the product doc, a rule to AGENTS.md and one class to the review, all prose
and no code. Nothing underneath would do it instead: the principles have to be written somewhere a
session and a reviewer read, and pointing the rule and the class at one section keeps them said
once.

## Approach

Write the `## Principles` section and the bet in `.sdlc/PRODUCT.md`, in the words of the draft the
retrospective was offered (the design notes hold it). Add a `## Design rule` section to AGENTS.md
between `## Commands` and `## Architecture`, a few lines: apply the product doc's Principles, and a
change that adds a prescription says why a fact, a tool or a built-in wouldn't do. Add `## Pass 3 —
Cost and simplification` to `.sdlc/REVIEW.md` after Pass 2, with the one `- **lead**` bullet and a
line or two on how it shows here (a skill step a script could print, a side file restating a
docstring, a script doing what a built-in does that is no guard). Run `./check.sh`; if a test pins
AGENTS.md's section list or the review doc's headings, follow it rather than loosening it.
