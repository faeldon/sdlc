DECISION: READY

**Why:** Both reviewers returned PASS, with no Critical or High findings open. Each of the nine question graders now takes an optional code mark around its marked-up part. The `setup` grader now matches only a statement that setup is done. Offline tests hold all of it: the right questions are built from the skills' own text or `sdlc.ship_question()`, and they run plain and marked against wrong replies. The builder recorded the red-first and deliberate-breakage runs, and the gate exited 0. The live `spec` rerun is an optional extra, and the offline tests already stand in for it, so it isn't a missing test.

**Open items:** None. The one reviewer note is the code reviewer's NIT, filed in `findings.md`. It says the `setup` pattern could match "isn't already set up". It is low risk, and the case's fixture makes that wording unlikely.

**Decisions to confirm**
- CONFIRM: D1: The build allowed a code mark around the outcome id (`` `O1` ``) in `intent-product`. This goes slightly past the intent's literal list of parts, which is a scope call. It is the same gap as the listed parts, a test covers it, and the code reviewer judged it reasonable. The person's yes at the landing is enough.

**What the person should see at the landing**
- SHOWN: `intent-product` also accepts a marked outcome id, beyond the intent's listed parts (D1) — it is the one scope extension in the change.
- SHOWN: The reviewer's NIT on `evals/setup/graders/says-set-up.md:4` — "isn't already set up" would still match `already set up`. It is unlikely given the fixture.

**A check only the person runs**
- PERSON: After landing, optionally rerun the `spec` case (about $1) to see it pass on a live reply. The maintainer runs it.

**For the person at ship:** Start with `tests/test_evals.py`, where `test_a_question_grader_passes_its_question_however_marked` and `test_the_setup_grader_passes_only_a_repo_set_up` are new. Then read the ten grader files under `evals/`. No published interface is touched.

- IMPACT: none — the change touches only the cases' grader patterns and their offline tests, and no host receives them.

There is no `notes.md`, so there are no undone items.
