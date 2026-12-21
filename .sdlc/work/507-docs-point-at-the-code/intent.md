---
id: 507
slug: docs-point-at-the-code
tier: 2
impact: none
stage: shipped
created: 2026-12-21
opened: 2026-12-21T10:33Z
updated: 2026-12-21
shipped: 2026-12-21
idea: [2026-12-20-15, 2026-12-20-16]
depends_on:
serves: none
origin: self
---

# 507 — The docs point at the code's lists and rules instead of restating them

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Three docs restate what the code already holds, and every change that touches the code has to
edit them too, or leave them saying something false.

- **`AGENTS.md` (2026-12-20-16).** 27 of the last retrospective's 117 changes edited it, most
  adding a clause to its factory paragraph, which now runs to about 195 lines (351 to 546) of rules
  the map itself says live in `plugins/factory/README.md` and `factory.py`'s docstring. Its own
  opening says it is "the map: the boundaries, and the rules no one function shows", and that each
  rule's detail is said once, where the pointer leads. Much of the growth is pinned: tests in
  `tests/test_modules.py` (`test_agents_md_names_every_state_write_and_factory_read` and the
  `names <module> and leave its rules to …` tests among them) assert phrases inside its paragraphs,
  so a clause added once is hard to move later.
- **`docs/REFERENCE.md` and `plugins/factory/README.md` (2026-12-20-15).** They changed together
  in 13 of the last 30 changes, and the docs review's important findings are mostly a count or a
  list they restate that the code changed, such as "six fields" where the code now names eight
  (359 F14, F15). Where a doc restates a list the code holds (`READY_CAUSES`, `IDLE_CAUSES`, the
  record names), it goes stale the next time the list changes.
- **Nit 2026-12-20-40.** Some test docstrings still call a moved name "core's copy" of the
  factory's (in `tests/test_board.py`, `tests/test_gate_queue.py`'s module docstring and
  `tests/test_modules.py`, among others), though 495 made `run_records.py` the one reader. The
  tests are right; their prose is stale.

## Outcome

- `AGENTS.md`'s factory paragraph, and any other paragraph of the map that has grown the same way,
  is cut back to the boundaries and the rules no one function shows; each rule's detail that
  leaves it is said in the doc or docstring its pointer names, so no rule is lost, only moved.
- The tests that pinned a phrase in `AGENTS.md` pin it where the detail now lives, or pin the
  pointer, so the gate still fails when a rule goes unsaid.
- Where `docs/REFERENCE.md` or `plugins/factory/README.md` restates a list or count the code
  holds, it names the constant instead, or a test pins the restatement to the constant, so a
  change to the list fails the gate until the doc follows.
- No test docstring calls a name "core's copy" that is no longer a copy.
- `./check.sh` passes.

## Adds or removes

Mostly removes: prose from `AGENTS.md`, and restated counts and lists from the two docs. It adds
pins only where a restatement stays, and moves the existing `AGENTS.md` pins to where the detail
goes. Nothing in the code changes.

## Affected

- **Area:** the repo's own docs: the agent map, the host-facing reference, the factory README;
  test docstrings
- **Files & components:** `AGENTS.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, possibly
  `docs/CONTRIBUTING.md` and module docstrings where moved detail lands; the tests that pin those
  docs' text (`tests/test_modules.py` and others); the test docstrings the nit names
- **Downstream:** every agent session in this repo reads `AGENTS.md` (through
  `.claude/CLAUDE.md`); a host's reader reads `docs/REFERENCE.md`; the docs reviewer reads all
  three; `docs.policy` is `AGENTS.md`, so its invariants section is what `/sdlc:intent` and the
  spec-writer read as constraints
- **Contracts:** `AGENTS.md`'s *Invariants the tests enforce* section is the repo's policy doc;
  "nothing public names the agent" and "nothing about a project or a workspace" bind the prose

## Constraints

- No rule is lost: every rule cut from `AGENTS.md` is said somewhere its pointer leads, and every
  invariant the tests enforce stays named in *Invariants the tests enforce*.
- `.claude/CLAUDE.md` stays the one-line import; `AGENTS.md` stays the file edited.
- No host project, change folder number from another repo, or machine path enters any doc
  (`tests/test_nothing_local.py`).
- A doc that names a constant names it as the code spells it, so a rename fails a test.

## Open questions

- ~~How far should the map be cut: the factory paragraph alone, or each paragraph past a length?~~
  Resolved: by a rule, no paragraph over 30 lines and the Architecture section at most 400 (R1).
- ~~For each restated list in REFERENCE.md and the README, point at the constant, or keep the list
  and pin it by a test?~~ Resolved: keep the list and pin it to its constant (R7 to R9).
- ~~Where does the detail cut from the factory paragraph go: the factory README, `factory.py`'s
  docstring, or each module's docstring?~~ Resolved: where its subject already lives, each
  module's docstring and the README's *Mechanism*, with a new README section for core's reads (R4).
