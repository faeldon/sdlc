---
id: 609
slug: tests-pin-what-605-left
tier: 1
impact: none
stage: shipped
created: 2026-12-26
opened: 2026-12-26T12:51Z
updated: 2026-12-26
shipped: 2026-12-26
idea:
depends_on: []
serves: none
origin: self
---

# 609 — Three tests pin what 605 left unexercised

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

605-tests-moved-past-and-phrase-greps left three test gaps undone, filed as nits when it landed:

- **2026-12-26-34:** `tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command` says a
  `PowerShell` edit is known by its cmdlets, but it calls `_shell()` only as `Bash`. The code
  applies `PS_WRITES` to any tool, so a PowerShell call is never exercised.
- **2026-12-26-35:** in `tests/in_process.py`, `EXEMPT["_GIT_MEMO"]` explains `factory.py`'s memo.
  It covers `sdlc.py`'s own `_GIT_MEMO` only because the names match, so nothing says why
  `sdlc.py`'s is exempt.
- **2026-12-26-36:** no test asserts the deploy record's why, "its lock couldn't be taken", on
  `closing.py`'s `_note_deploying` path. The lifecycle test reaches it only as a state.

## Outcome

- `test_a_shell_edit_is_known_by_its_command` (or a test beside it) calls `_shell()` as
  `PowerShell` with a cmdlet edit and asserts it is known as an edit, and fails if `PS_WRITES`
  stops applying to a PowerShell call.
- `tests/in_process.py` gives `sdlc.py`'s `_GIT_MEMO` its own reason: either its own `EXEMPT`
  entry, or the one entry's text naming both memos and why each is safe.
- A test drives a deploy whose lock can't be taken and asserts the record's why is "its lock
  couldn't be taken".
- `./check.sh` passes.

## Adds or removes

It adds tests and one exemption's wording, and changes no behaviour. Nothing underneath could be
removed instead: each nit is a claim the suite makes but doesn't check.

## Affected

- **Area:** the test suite.
- **Files & components:** `tests/test_metrics.py`, `tests/in_process.py`, `tests/test_deploy.py`.
  `scripts/closing.py` only if the deploy lock's path can't be reached from a test without a seam.
- **Downstream:** none: tests only.
- **Contracts:** none.

## Constraints

- No production code changes unless a test can't reach the deploy lock's path otherwise. If it
  needs one, the smallest seam, said in the builder's report.
- Each new assertion must fail when the behaviour it pins is reverted.

## Open questions

None.

## Approach

Nits taken in: 2026-12-26-34, 2026-12-26-35, 2026-12-26-36.

Three small, separate edits. In `tests/test_metrics.py`, add a `PowerShell` case beside the `Bash`
one in `test_a_shell_edit_is_known_by_its_command`, using a cmdlet `PS_WRITES` names (for example
`Set-Content`). In `tests/in_process.py`, split `EXEMPT["_GIT_MEMO"]`'s reason so `sdlc.py`'s memo
has its own words, or word the one entry for both, whichever the exemption table's shape allows. In
`tests/test_deploy.py`, hold the deploy lock in the test (as the existing lock tests do), run the
close step that notes the deploy, and assert the record's why reads "its lock couldn't be taken".
