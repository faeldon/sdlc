DECISION: READY

**Why:** The reviewers' round-1 verdicts are all PASS, with no open CHANGE lines, and the gate record is green. Each requirement R1–R13 has a test, or a `checks.md` section, that fails without it. The judge's removal is confirmed in the code. The record, its vouching and every reader of past records are kept, so old windows still read as before.

**Open items:** None. The nits are minor, and none is in `notes.md`.

**Decisions to confirm:**
- SETTLED: D1: The spec answers it. R1, R10 and R12 require removing the builder's citation judge and its "Run each command named again" mend, while R5 is about the behaviour role's assertions. The code reviewer, the test reviewer and the behaviour check all confirm the behaviour assertions are kept word for word and only the builder halves changed.

**What the person should see at the landing:**
- SHOWN: D2, the behaviour check's finding on D1. R5 says "assertions unchanged", but the builder changed the builder-side halves of two tests. The behaviour assertions are intact and the change follows R1, R10 and R12.
- SHOWN: The reviewers ran no `checks.md` section. They expect the four sections for R10–R13 to pass at `factory.py accept`, with some phrases unconfirmed. The landing's run of `checks.md` is the real test.
- SHOWN: This change stops writing `runs/never-ran.jsonl` and seven mend-cause tokens, and a builder report's `## Evidence` becomes prose that nothing parses. Past records keep every name and still read correctly.

**A check only the person runs:**
- PERSON: After landing, look at the next factory builds. Their `runs/mend-causes` should hold none of the seven citation causes, and no `runs/never-ran.jsonl` should appear. The next `/sdlc:retro` should show those causes only for changes closed before this one, and show `record_findings` with its `n`. The person runs this.

**For the person at ship:** Look first at `_judged()` in `plugins/factory/scripts/evidence.py`, now 870 lines, and at the `MEND_MARKERS` change in `factory.py`. Then look at the new `record_findings` read in `scripts/run_records.py` and `retro.py`. The spec's *Contracts touched* names the contracts this change affects, and the person approved the spec there. They include the records ledger, which is unchanged, and the writing of `runs/never-ran.jsonl`, which now stops.

- IMPACT: patch — Builders and resolvers stop being refused over how their evidence is cited. The record stays as it was, and a `retro` figure is added.

No `notes.md` exists, so there are no undone items to disposition. The prompt named no irreversible paths, so there is nothing to recover.
