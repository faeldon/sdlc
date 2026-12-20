---
id: 502
slug: tests-that-can-fail
tier: 2
impact: none
stage: shipped
created: 2026-12-20
opened: 2026-12-20T13:26Z
updated: 2026-12-20
shipped: 2026-12-20
idea: [2026-12-20-18, 2026-12-20-38]
depends_on:
serves: [O6, O5]
origin: self
---

# 502 — Every test in the suite can fail: the tautological and drifted tests looked at again

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The suite keeps growing (about 100 files and 107k lines, 2,248 tests on the last CI run), and
nobody can say which tests still earn their place. In the person's words: "One of our challenges
really is growing number of tests that we're not sure whether they are useful or not, and
evaluating if they are tautological tests would be one of those evaluation criteria that we will
incorporate. Maybe as part of an offline process, maybe through retrospective."

A test earns its place only if it can fail. An audit on 2026-12-20, kept in
`.sdlc/reports/test-audit/2026-12-20-tautologies.md` (ignored, the context for this change, with
each test's file, line, shape and proposed fix), found:

- **Twelve tautological tests**: each passes when the behaviour its name claims is broken. Among
  them `tests/test_evidence_record.py:2249` computes its expected value with the code under test,
  `tests/test_factory_gate.py:1414` asserts a value a catch-all makes always true,
  `tests/test_hand_gate.py:1282` greps `check.sh` where it claims what pytest is told, and
  `tests/test_git_template.py:47` asserts nothing on the Windows job that runs it.
- **Two rules the code breaks while a source-text test claims to pin them.** Release reads the
  register (`cmd_release` → `unreleased()` → `analyze()` at `scripts/sdlc.py:8904`, which calls
  `inbox_entries()`), though `test_release_publish_and_measuring_never_read_the_register`, which
  AGENTS.md cites for the rule, greps only `cmd_release`'s own body. Retro-commit opens the git
  memo (`cmd_retro_commit` → `retro_report()`, decorated `@_memoised` at `scripts/retro.py:3929`),
  though `test_retro_commit_never_opens_the_memo` asserts the text `git_memo` is absent from its
  source.
- **A gap in the gate itself**: no test checks that a plain `./check.sh` runs every step, so
  deleting `set -euo pipefail` (`check.sh:4`) or either `claude plugin validate` line passes the
  suite, though the file promises "a green finish means every step ran and passed".
- **A golden that checks itself**: `tests/test_prompts.py:596` with `SDLC_RECORD_PROMPTS` set
  writes the golden from the code and then compares the code with what it wrote.

The retrospective of 2026-12-20 also found ten test files that load code which changed since the
change that last touched them, each in 12 or 13 later changes: `tests/test_factory_docs.py`,
`tests/test_factory_edits.py`, `tests/test_indicators.py`, `tests/test_output_checks.py`,
`tests/test_patch_round.py`, `tests/train_driver.py`, `tests/test_config_resolution.py`,
`tests/test_factory_depth.py`, `tests/test_factory_seed.py` and `tests/test_suite_shape.py`, most
last touched by 456 or 458. Each may now test what the code no longer does, or nothing it does.

And there is no written way to look again: the next audit would start from nothing, and the
retrospective's test-pruning pass reads only slow and drifted tests, never whether a test can fail.

## Outcome

- Each of the audit's twelve tautological tests is rewritten so it fails when the behaviour its
  name claims breaks, or deleted where another test already pins that behaviour, each said in the
  change's notes with the test that covers it.
- The two rules the code breaks are tested by what the code does when it runs (a stand-in that
  raises if the register is read or the memo opened, on a fixture), and the code keeps the rule,
  or the rule and its AGENTS.md line are narrowed to what the code does, whichever the spec
  settles.
- A test runs a plain `./check.sh` with stand-ins that record each step, and fails when any step
  (ruff check, the format check, pytest, either validate line) is missing or a red step's exit is
  lost.
- The prompt goldens' record mode fails the run after writing, so a recorded run never reads as a
  passing one.
- Each of the ten drifted test files is read against the code it loads now, and merged, rewritten,
  moved or deleted, its review deciding; one that still tests what it says is left, saying so.
- The way to look again is written down once, where a contributor finds it
  (`docs/CONTRIBUTING.md`): what makes a test tautological, its six shapes, and the check (name the
  line it protects, imagine it broken, ask whether the test would still pass).
- `./check.sh` stays green, and the suite's test count and time are said before and after.

- **Moves O6:** the gate a factory landing trusts fails when what it guards breaks, so a green
  landing means more.
- **Moves O5:** tests that pin nothing are gone, so the suite a gate runs costs a little less.

## Adds or removes

It adds one test of `check.sh`'s steps and a section of `docs/CONTRIBUTING.md`, and removes or
rewrites tests that can't fail. Removing alone would not do: a test that guards a real rule
weakly is rewritten, not dropped, or the rule loses its guard. Where the code breaks a rule, the
fix is either to the code or to the rule, never a test that keeps passing.

## Affected

- **Area:** the test suite, `check.sh`, and the two code paths whose rules are broken
- **Files & components:** the twelve tests' files (`tests/test_evidence_record.py`,
  `tests/test_factory_gate.py`, `tests/test_hand_gate.py`, `tests/test_git_template.py`,
  `tests/test_board.py`, `tests/test_gate_queue.py`, `tests/test_machine.py`,
  `tests/test_land.py`), `tests/test_nits.py`, `tests/test_retro.py`, `tests/test_round_gate.py`,
  `tests/test_prompts.py`, the ten drifted files, `docs/CONTRIBUTING.md`; and, if the rules are
  kept rather than narrowed, `scripts/sdlc.py` (`unreleased()`'s call to `analyze()`) and
  `scripts/retro.py` (`retro_report()`'s memo) and `AGENTS.md`'s rule lines
- **Downstream:** every gate run (the round check, the landing gate, CI) runs these tests; the
  release and the retrospective commit, if their code changes
- **Contracts:** AGENTS.md's *Release, publish and measuring never read the register* and
  retro-commit's memo rule (R12 of 429), both named above; the Windows job's `portable` marks

## Constraints

- No rule loses its guard: a test is deleted only where another test, named, already fails when
  that rule breaks.
- The audit file stays ignored and uncommitted; the change cites it, never copies it into the repo.
- No test is made slower than its rewrite needs: a rewrite that needs a real subprocess says why.
- The board's page-text tests (about 38 in `tests/test_board.py`, the audit's softer pattern) are
  not rewritten here, unless the spec takes them in.

## Open questions

- ~~Is this one change or several?~~ Resolved: one change; the release fix is one small helper and
  the retro rule needs no code, and each rule passes or fails with its rewritten test (spec,
  Alternatives rejected).
- ~~Release reads the register: take `unreleased()` off `analyze()`, or narrow the rule?~~
  Resolved: the rule is kept and the code fixed; `unreleased()` takes the open changes from the
  change folders alone (spec R15, R16).
- ~~Retro-commit opens the memo: keep it out of `retro_report()`, or relax R12?~~ Resolved: 429 R12
  is narrowed to "never held across retro-commit's writes", pinned by behaviour (spec R17,
  Contracts touched).
- ~~Does the retrospective's test-pruning pass gain "can it fail?" here?~~ Resolved: not here; the
  method goes in `docs/CONTRIBUTING.md` (spec R19), the retrospective step a later seed.
- ~~Do the board's page-text tests come in?~~ Resolved: no; only R5 and R9 among the twelve are
  touched (spec, Alternatives rejected).
