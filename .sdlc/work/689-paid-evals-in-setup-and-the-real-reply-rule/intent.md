---
id: 689
slug: paid-evals-in-setup-and-the-real-reply-rule
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T14:46Z
updated: 2026-12-30
shipped: 2026-12-30
idea: [2026-12-30-15, 2026-12-30-22]
depends_on:
serves: [O5]  # inferred: O5 (Light footprint), a host's paid runs and a change's review cost less
origin: self  # proposed from 2026-12-30-15
---

# 689 — Setup says where paid evals go, and reviewers ask for real replies only where a shape is missing

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two pieces of guidance send work, and money, to the wrong place.

**Paid evals.** A host with a paid eval suite for its skills has nothing steering it to `[cases]`.
Setup's command round (`skills/setup/drafts.md`) asks for a slow gate, "anything needing real
services or data", so the suite lands in `commands.build`. Ship then runs it whenever `build_when`
matches or is unset, or the diff is sensitive, and a landing train runs it at its tip, neither
showing what it costs. `docs/FEATURES.md` never mentions the skills' cases, and
`docs/REFERENCE.md` says nothing of `[cases]` where it describes the slow gate.

**The real-reply rule.** The test reviewer and the code reviewer both ask that a reader of
agent-written text be tested on real replies, and make its absence a CHANGE. All 3 important
findings the person judged wrong in the last window were this rule: 550 F3, 553 F8 and 591 F2. Each
fired for a different reason. 550's reader was already replayed over every committed record by an
acceptance check. 553's read a register entry, which a skill writes to a set shape. 591's tests
already held every shape the finding named. No round's `verified.md` since 2026-12-15 keeps a
request for real replies, by a search for the rule's wording.

- **Moves O5:** a host's paid evals run only behind a prompt that shows their cap, and no review
  round spends a finding on real replies when no missing shape can be named.

## Outcome

- Setup, on a repo with a task named for evals, shows it and says a paid suite belongs in `[cases]`
  and a free, deterministic check in the slow gate. It never writes `[cases]` itself.
- `docs/FEATURES.md` has an entry for the skills' cases, and `docs/REFERENCE.md` points to `[cases]`
  from the slow gate.
- A reviewer asks for a real-reply test only when it can quote a shape real replies take that no
  test or check covers. That every refusal says how to fix the reply stays a CHANGE, as now.

## Adds or removes

It adds one hint to `readiness`'s `candidates`, one sentence to setup's slow gate line, one entry to
the features map and one pointer. It narrows a rule said in two agents' files and in this repo's
review doc, and adds no new rule.

**It lightens review, on purpose:** invented replies alone stop being a fault. What is no longer
asked for is real text for its own sake. The escapes the rule was written for (244, 249) were
missing shapes, which it still asks for, by name.

## Affected

- **Area:** setup's command round; the factory's test and code reviewers.
- **Files & components:** `scripts/sdlc.py` (`CANDIDATE_KEYS`), `skills/setup/drafts.md`,
  `docs/FEATURES.md`, `docs/REFERENCE.md`, `plugins/factory/agents/reviewer-test.md`,
  `plugins/factory/agents/reviewer-code.md`, `.sdlc/REVIEW.md`, `tests/test_readiness.py`,
  `tests/test_skills.py`.
- **Downstream:** hosts see the hint the next time setup drafts, and the narrower rule in their next
  factory build.
- **Contracts:** `readiness`'s `candidates` gains a key; every key it has keeps its meaning.

## Constraints

- `readiness`'s `complete` doesn't change: a repo with evals and no `[cases]` is still set up.
- Setup's question and what its yes approves stay as they are.
- `guide/` and `defaults/` aren't touched, so no host is offered a refresh for this.

## Open questions

## Approach

**Setup.** `CANDIDATE_KEYS` gains `"cases": ("eval", "evals")`, so `readiness` lists such a task
under `candidates.cases`. A fact from the script, rather than a new question in the round. The slow
gate's line in `drafts.md` then says: a suite that pays for model calls never goes here; it goes in
`[cases]`, which asks before each run and shows its cap, and when `candidates.cases` lists a task,
show it with that and the pointer to `docs/REFERENCE.md`, *Your own skills' cases*. Setup drafts no
`[cases]` lines, since `scope` and `run` have a contract a task's name can't show it meets.

**Docs.** `docs/FEATURES.md`'s vocabulary gets `skills' cases` after `slow gate`: paid, scored,
scoped by the diff, asked before each run, capped, shown rather than blocking, run by
`sdlc.py run-cases`. `docs/REFERENCE.md`'s paragraph on `commands.build` gets one sentence pointing
to `[cases]` for anything paid.

**The rule.** In `reviewer-test.md`, the bullet becomes:

> **A reader of an agent's reply.** Code the change adds or narrows that judges or splits a reply an
> agent wrote freely (evidence, a decision's lines, a draft's split) meets shapes the spec never
> imagined. Look in history (a change folder's `build/` and `reviews/`) for a shape real replies take
> that no test covers and no check replays. A CHANGE names that shape, quotes it, and says what the
> reader does with it. Tests on invented replies alone are no fault, and neither is a file written to
> a set shape, such as a register entry. Every refusal the change adds says how to fix the reply in
> one mend, which a test asserts; one that doesn't is a CHANGE.

`reviewer-code.md`'s sentence says the same in its shorter form, and `.sdlc/REVIEW.md`'s bullet asks
for real shapes in tests or in a check that replays history.

**Tests.** `tests/test_readiness.py` asserts a `Makefile` task named `evals` is listed under `cases`,
and that `complete` is unmoved by it. `tests/test_skills.py` asserts `drafts.md` names `[cases]` and
`candidates.cases`. The rule's wording gets no test: a phrase check would only pin the words.
