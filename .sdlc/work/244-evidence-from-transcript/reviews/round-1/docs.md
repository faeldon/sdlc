VERDICT: PASS

I found no CHANGE lines. Both doc edits match the code in the diff.

- **AGENTS.md** now says `evidence_problems()` judges `## Evidence` against the record `agent` writes (`session_calls()`, `build/*.evidence.md`). `read_evidence()`'s old rules apply only when there is no record to trust. All of these names exist in `factory.py`.
- **docs/REFERENCE.md** now says a note may follow the exit code (`exit: 2 (hook refusal)`). That matches the loosened `EVIDENCE_EXIT_RE` in `scripts/sdlc.py`.
- **README.md** and **docs/CONTRIBUTING.md** say nothing about the evidence format, so nothing in them is false.
- **Stale lines:** none were given.

## Notes
- NIT: docs/REFERENCE.md:~890: the phrase "the factory's one exit rule" is terse for a host-facing doc. {docs S low}
- Done well: AGENTS.md was edited in place without repeating the factory README's detail. The note on `sdlc.py`'s `EVIDENCE_EXIT_RE` points to the test that pins its match with the factory's `EXIT_RE`.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md. For the diff, I read the AGENTS.md, REFERENCE.md and `sdlc.py` hunks and ran a grep for the function names. I did not review the `plugins/factory/README.md` diff, since it was not in the docs I was given.
