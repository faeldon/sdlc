VERDICT: PASS

The change does what the intent's Outcome says. `_judged()` now reads a reply through `_own_folder()` and then `_placeholders()`, the same two steps in the same order that the record is written through.

- A bare-number citation of the change's own folder (`work/NNN`, `work/NNN/…`, `work/NNN*`) now matches the recorded run.
- Another change's number, or a command that never ran, is still refused as never ran.
- The module docstring's *Paths (300)* paragraph now describes the new reading order.

## Notes

- **Approach's second step:** I grepped `evidence.py` for the other places that read reply text against the record. The only other reply-vs-record comparison is line 1419, which is the change. Lines 339–340 and 1572 are the record-writing side, and they already use `_own_folder()` then `_placeholders()`. Nothing else needed the same order.
- **Gate:** I read `build/round-1.gate.md` and did not rerun the gate. It records PASS, scope round, exit 0.
- **`checks.md`:** none exists for this change, so there are no acceptance checks to read.
- **Spec:** the change is Tier 1 and has no `spec.md`. The Approach names no separate end-to-end command, so the closest path is the new test, which drives the judge with a record and a reply.
- **Fails on old code:** I did not run the new test against the old code. It would need a tree edit, and I write nothing. The assertion that `ls .sdlc/work/NNN/build` gives no problem against a record of `…/NNN-slug/build` can only pass with the new ordering.

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run
```
