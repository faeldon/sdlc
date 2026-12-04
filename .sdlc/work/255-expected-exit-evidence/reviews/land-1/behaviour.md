VERDICT: PASS

The `! ` citation behaves as the intent says: it passes when nothing matches and fails when a match remains. The gate passed for this round.

## Notes
- **Absence form passes.** The two negated-citation tests pass. A negated citation passes when the record shows the bare command exited non-zero, or the negated one exited 0. This holds for a whole call and for a part of a chained call.
- **Match and unrun cases still fail.** A remaining match, a command never run, and a run with no exit each fail, `!` or not. A bare citation keeps the old exit rule.
- **Behaviour reviewer unchanged.** The behaviour reviewer's rule stays as it was.
- **Briefs updated.** `builder.md` and `resolver.md` each carry the `! git grep …` sentence, and `README.md` has a matching note.
- **Nit 2026-12-04-6.** I didn't run `test_a_requirement_ends_at_a_heading` by name. The `-k "negated"` filter I used deselected it. It is part of the round-1 gate record, which is PASS.
- **`factory_records.py` copies.** The diff touches nothing in `plugins/factory/scripts` except `factory.py`. `evidence_problems()` isn't one of `factory_records.py`'s pinned copies, and the gate's pinning tests passed.
- **`checks.md`.** The change has none, so there is nothing to read.
- **End-to-end path.** The spec names none, so I ran the closest path the change's own tests exercise: the negated-citation tests.

## Evidence
$ cat .sdlc/work/255-expected-exit-evidence/build/round-1.gate.md
$ uv run --group dev pytest -q tests/test_evidence_record.py -k "negated" tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading
