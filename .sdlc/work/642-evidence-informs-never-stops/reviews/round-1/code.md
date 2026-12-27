VERDICT: PASS

I found no Critical or Required problems. I read the diff and the gate record, and ran no tests myself.

The round gate record `build/round-1.gate.md` is green. Its `Scope: round` run took 430.7 seconds.

## Notes

- **Requirements walk:**
  - R1–R3: `_judged()` in `evidence.py` now reads only the record. A builder's report passes when any run holds a call that started and gave an exit. A behaviour check is judged on its latest run only. Otherwise it returns `RAN_NOTHING` with the record's path. The record-missing and unvouched checks (R4) are untouched.
  - R6/R7: `factory.py` no longer computes `replaced_digest()` or `never_ran_findings`, and writes no `runs/never-ran.jsonl`. `MEND_MARKERS` keeps only `RAN_NOTHING` and `EVIDENCE_NO_RECORD`.
  - R8/R9: `run_records.py` keeps every past name and shape. It adds `_record_findings()`, which counts only reviewer `- CHANGE:` lines naming a `.evidence.md` path and leaves out `verified.md`. `retro.py` sums it and states it in the spurious-stops line.
  - R10–R12: `evidence.py` is 870 lines against the 1,200 limit. A grep for the removed names finds only comments and tests that cover reading old `Replaced:` lines. Reviewer-code carries the record pointer. `mend.md`'s `evidence` part no longer asks for a citation.
- **D1:** keeping the behaviour assertions and changing only the builder halves of the two R5 tests is the right reading. R5 is about the behaviour role.
- **Test coverage:** coverage comes from the new cases in `tests/test_evidence_record.py`, `tests/test_patch_round.py`, `tests/test_retro.py` and `tests/test_factory_agent.py`. I did not open each of the eight R1 cases individually.
- **Done well:** the change removes about 3,500 lines while keeping the record, its vouching and every reader of past records. Old records and old windows still read correctly. The "any run" choice for the builder avoids a new stop on resumed reports.
- NIT: plugins/factory/skills/build/SKILL.md:455: the reflowed line is longer than its neighbours {style S low}
