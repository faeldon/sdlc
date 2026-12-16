VERDICT: PASS

## Notes
- I read the intent, plan and diff, and the gate record `build/round-1.gate.md`, which is `GATE: PASS` with exit 0. I ran no tests myself.
- Both requirements have code and a test that would fail without it.
  - **Doubled backslashes:** `_undoubled()` and the fallback in `evidence_problems()` are covered by `test_a_doubled_backslash_citation_is_judged_against_its_run`. That test checks the one-level limit, the one-way rule, and that a citation matching as written is judged as written.
  - **Hook refusals:** the fixture test, the `! ` pass, the plain-citation wording and the refused-part case are each tested for both roles.
- The refused-part case, `! X` for a refused `X && ls`, stays a problem, so the "nothing an agent didn't run passes" constraint holds.
- The new `hook-refused` mend cause is added to `MEND_CAUSE_NAMES` in `factory.py` and its pinned copy in `factory_records.py`, and `test_the_mend_markers_are_the_evidence_wordings` covers `CITED_HOOK_REFUSED`.
- The hook refusal is read from the record's `why` text at judging time. A record written before this change, such as #395's, therefore reads the same, and nothing is rewritten.
- NIT: `plugins/factory/scripts/evidence.py:1050`: the fallback's condition `undone[2:4] != (None, None) or undone[5] is not None` is hard to read as an index expression; unpack the tuple into names. {style S low}
- What is done well:
  - The fixture is a captured real stream, as the intent asked.
  - `lookup()` is factored out of the loop, so the fallback reuses the whole matching path instead of copying it.
  - The module docstring states both new rules once.
- I did not run the `checks.md` sections, and this change has none.
