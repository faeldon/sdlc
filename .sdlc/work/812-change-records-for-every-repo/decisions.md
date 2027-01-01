# Decisions

- [x] D1 (builder round 1, default): For the survey, R11's "file unavailable" test stubs `_records_path` to None, not `_ledger_dir`. Going ahead unless told otherwise. → settled by the approver: R11's comparison only means something if the survey still reads its kept cases. Stubbing `_records_path` hides only the records file, while `_ledger_dir` would null every figure. The code reviewer judged this sound, and `_failures()` is still tested with `_ledger_dir` stubbed as the spec words it.
  - OPTION: stub `_records_path` — only the records file is hidden, so the survey still reads its kept cases and the comparison means something; the wording differs from the spec
  - OPTION: stub `_ledger_dir` — the spec's words; it also hides the kept cases, so the survey's figures are all None and the comparison proves nothing
  - WHY: `_failures()` is still tested with `_ledger_dir` stubbed, as written; the survey alone needs the narrower stub
  - REASON: spec
  - SHOWN AT LANDING
- [x] D2 (builder round 1, default): `fixed_bug.introduced_by` is stored as `parse_trailers()` reads it, so a bare number like `introduced_by=042` is stored as `42`. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: keep the shared reader's value — no second parser, which the constraints ask for; `introducer` still resolves it through `names_change()`; the leading zeros are lost
  - OPTION: reparse the raw line — exact text; a second reader of `Sdlc-Fixes` that could drift from the first
  - WHY: the intent's "existing readers are reused" constraint, and `bugs_retro()` already reads it this way
  - REASON: spec
