# Decisions

- [x] D1 (builder round 1, default): Treat the single lines `land_shown()` writes (`Impact`, `Skills' cases`, `Host's probe`, `Deploy after its close`, `Cleanup after its close`) as items of their own, each heading the `  - ` items under it? Going ahead with that unless told otherwise. → settled by the approver: This is an implementation detail of how the preview reads `land_shown()`'s output. Spec line 20 names the single lines (`Host's probe`, `Skills' cases`, `Deploy after…`, `Cleanup after…`), and the code reads them by label (`SINGLE_LINE_RE`). Round 1 flagged keeping the label list in step with `land_blocks()` (F2, minor). Rounds 1–3 passed it.
  - OPTION: known single lines — a case failure reads `+ Skills' cases: failed: …`, and a single line after a list is never taken as the last item's continuation; the label list must stay in step with `land_shown()`
  - OPTION: the spec's rule as written (head = last `  <Head>:` line) — simpler; a case failure would read under the previous part's heading, and `  Host's probe: …` after a list item would be glued onto that item
  - WHY: continuation lines and single lines have the same two-space indent, so only their labels tell them apart
  - REASON: spec
- [x] D2 (builder round 1, default): A record file that doesn't exist yet counts as none with no warning; a record missing its keys warns as the wrong shape. Going ahead with that unless told otherwise. → settled by the approver: Spec R8's own check, `test_a_broken_shown_record_is_a_warning_never_a_refusal`, covers a corrupt or wrong-shaped record. Round 3 confirms it now covers records with missing keys and an entry that isn't a dict. An absent file on a first landing is the normal case, and a warning there would be noise on every first question.
  - OPTION: no warning when there is no file — every first landing stays quiet
  - OPTION: warn whenever there is no record — R8's "missing" taken literally; every first landing question carries a warning
  - WHY: a first showing is the normal case, and R8's own test checks a corrupt record, not an absent one
  - REASON: spec
- [x] D3 (security round 1, default): Should `land-check --asking`'s write go on AGENTS.md's list of writes made before a WAIT? Assuming no, as the spec chose. The spec left this to the person ("a person may want it listed"), but no ledger line records it. → decided: the assumed default, confirmed
  - OPTION: leave it off the list — it is factory state in the git common dir, like the train state and the gate queue. It dirties no checkout and commits nothing, and no step reads it as a verdict. The downside is that a reader checking "what writes before a WAIT" can't find it in the map.
  - OPTION: list it beside the eight, as a ninth named exception — the map stays complete for anyone auditing writes made with no prompt. The cost is a longer list of exceptions, for a write that decides nothing.
  - WHY: what the yes approves stays the full `shown` (R5), and the record is only a way to read it, so it is no artifact write.
  - REASON: policy
- [x] R1 (person, patch): move or tighten the Step 2 text so land's SKILL.md is under 33,000 bytes
