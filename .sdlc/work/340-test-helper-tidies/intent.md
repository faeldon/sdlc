---
id: 340
slug: test-helper-tidies
tier: 1
impact: none
stage: shipped
created: 2026-12-12
opened: 2026-12-12T00:33Z
updated: 2026-12-12
shipped: 2026-12-12
idea: [2026-12-12-4, 2026-12-12-6, 2026-12-12-7]
depends_on:
serves: none
origin: self
---

# 340 — Three tests drift from the helpers and the list they check

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

339-tests-pruned-1-14 left three small test gaps, each carried forward as a seed:

- `tests/test_decision_alternatives.py` keeps its own copy of `EVIDENCE`
  (`"\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"`). `tests/factory_helpers.py`'s
  docstring says its `EVIDENCE` is never copied, so a change to the shared one would leave this
  copy behind (2026-12-12-4).
- `tests/test_records_ledger.py`'s `_rows()` filters the ledger with `row["record"]`. A `closes`
  ledger row (`{"change", "closes"}`, `factory.py`'s writer) has no `record` key, so the helper
  raises `KeyError` on the first test that writes one. No test writes one yet (2026-12-12-6).
- `tests/test_findings.py::test_the_note_says_whether_each_pass_ran` is parametrized over
  security, behaviour, ui and ux, but `sdlc.PASS_LINES` also has `docs` (`DOCS_RE`, `Docs
  review:`), so the docs pass's note line is never checked this way (2026-12-12-7).

## Outcome

- `tests/test_decision_alternatives.py` imports `EVIDENCE` from `factory_helpers` and has no copy
  of its own.
- `_rows()` reads a row's record with `row.get("record", "")`, or an equivalent, so a `closes` row
  is kept, not a `KeyError`.
- `test_the_note_says_whether_each_pass_ran` runs for `("Docs review", "docs")` too, and passes.
- `./check.sh` passes. No file outside `tests/` changes.

## Affected

- **Area:** tests only
- **Files & components:** `tests/test_decision_alternatives.py`, `tests/test_records_ledger.py`,
  `tests/test_findings.py`
- **Downstream:** none. No host reads the tests.
- **Contracts:** none. Changes no script, skill, doc or default.

## Constraints

- Change no script under `scripts/` or `plugins/`. If the docs pass's note doesn't read as the
  others do, that is a finding for a seed, not a fix here.
- Keep each test's assertions as strong as they are now.

## Open questions

- ~~Should `_rows()` keep `closes` rows or drop them?~~ Resolved: keep them. The filter exists
  only to drop evidence records, so its own count stays the gate's.

## Approach

Three edits. In `test_decision_alternatives.py`, drop the local `EVIDENCE` and import it from
`factory_helpers`, as `test_evidence_record.py` imports its helpers (the tests directory is on
`sys.path`). In `test_records_ledger.py`, change `_rows()`'s filter to
`row.get("record", "")`, so a row with no `record` is kept. In `test_findings.py`, add
`("Docs review", "docs")` to the parametrize list of `test_the_note_says_whether_each_pass_ran`.
Run the three files, then `./check.sh`.
