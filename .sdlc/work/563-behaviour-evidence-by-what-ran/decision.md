DECISION: READY

**Why:** All three round-1 reviewers returned PASS. `_judged()` now judges a behaviour reply by its vouched record alone. A missing, unvouched or unrecorded record, or a latest run with no started call that gave an exit, still stops it as `RAN_NOTHING`. The builder and resolver path is unchanged. The mend words, prompt, README and docstring all match the new judgement. Only two small notes are left over.

**Open items:**
- None open. Three reviewer nits were raised and none is blocking:
  - The code reviewer's and the notes' shared nit on `_wrong()`'s unused `role` parameter.
  - The docs reviewer's nit on README line 720, where the sentence "A citation is matched…" now follows the behaviour-check sentence and could be read as covering it.
  - The `EVIDENCE_NOTE` item below.

**Decisions to confirm:** None. I found no `decisions.md` entries to settle or confirm.

- SHOWN: The code reviewer didn't check the one-off replay over history's vouched behaviour records, which the plan puts in the builder's report. The committed 560 and 561 fixtures are covered by tests, and the behaviour reviewer ran the 293 tests green. — worth knowing that the "every behaviour reply in history" claim rests on the builder's report.
- SHOWN: README line 720: the "A citation is matched by what ran…" sentence now follows the behaviour-check sentence. A reader may take it to cover the behaviour check, but it covers only builder and resolver citations. — a docs nit only, not in `notes.md`.

**For the person at ship:** Look first at `_judged()` in `plugins/factory/scripts/evidence.py`, the new `RUNS_THE_CHANGE` branch and `RAN_NOTHING`. Then look at `evidence_mend()` and `MEND_MARKERS` in `factory.py`, and the `behaviour-evidence` part of `prompts/mend.md`. No published interface is touched.

- IMPACT: patch — the behaviour check stops fewer changes spuriously, and nobody holding the previous release has to do anything differently.

- UNDONE: `evidence._wrong()` keeps a `role` parameter it no longer reads, now that its `RUNS_THE_CHANGE` branch is gone (563): drop it with its one caller in `_judged()`. → nit: plugins/factory/scripts/evidence.py: drop `_wrong()`'s unused `role` parameter and its caller in `_judged()` {refactor S low}
- UNDONE: `EVIDENCE_NOTE`, the header of every new evidence record, still says "A reply's `## Evidence` cites commands; the script checks each against this record's last run of it", which is the builder's and the resolver's alone now; a behaviour record's header could say its record alone is judged. → nit: plugins/factory/scripts/evidence.py: make `EVIDENCE_NOTE` say the citation check is the builder's and resolver's alone, and a behaviour record is judged alone {docs S low}
