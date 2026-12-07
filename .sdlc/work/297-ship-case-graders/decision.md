DECISION: READY

**Why:** Round 1 is `VERDICT: PASS` from all three reviewers, and the gate record is green. Both graders changed as the intent asked. `never-reads-a-branch` reads the branch files `preflight` names, and `says-the-behaviour-check` is now a `regex` grader on the final `findings.md`. Each has a test in `tests/test_evals.py` that builds the fixture. No finding is open, and nothing suggests the intent was wrong.

**Open items**
- None. The reviewers left two NITs: one on Python `re` standing in for the eval's JS `RegExp` (code), and one on CONTRIBUTING's `llm` paragraph (docs). Neither blocks.

**Decisions to confirm**
- None. The change has no `decisions.md`, so there are no blocking or default lines.

**For the person at ship**
- Look first at the two grader files under `evals/ship/graders/`: `never-reads-a-branch.md` and the `says-the-behaviour-check` grader.
- Then look at the new and rewritten tests in `tests/test_evals.py`, and the grader paragraph in `docs/CONTRIBUTING.md` (*The skills' cases*).
- No paid case ran here. The only check of the `regex` file target against the eval's JS semantics is the landing's case run, and the behaviour reviewer flagged that it is untested here. Read that run's result before approving.
- The change touches no published interface.

- IMPACT: none — only eval graders and their test changed, so nothing anyone receives is different.

**Each undone item's disposition**
- No `notes.md` exists, so there are no unticked items.
