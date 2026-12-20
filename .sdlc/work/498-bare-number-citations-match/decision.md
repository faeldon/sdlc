Notes.md doesn't exist, so there are no undone items.

DECISION: READY

**Why:** Round 1 is all PASS. `_judged()` now reads a reply through `_own_folder()` and then `_placeholders()`, the same order the record is written in. The new test covers bare-number citations that must match, and another change's number or a subpath that never ran, which are still refused. The builder reports watching the test fail with the fix reverted. The docstring is updated, and the intent's Approach is met. No spec was departed from.

**Open items:** none. The one docs nit, F1, is already dispositioned `minor` in `findings.md`.

**Decisions to confirm:** none. There is no `decisions.md` ledger and no open default.

**What the person should see at the landing**
- SHOWN: The change alters what the evidence judge matches. It now accepts bare-number citations of the change's own folder. It adds no new refusal and no new reader of agent text. — it is internal to the judge.

**For the person at ship:** Look first at `plugins/factory/scripts/evidence.py` (`_judged()`, near line 1419, and the *Paths (300)* docstring) and at `tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run`. No published interface is touched.

- IMPACT: patch — a reply citing its own change's folder by bare number no longer stops for a needless mend.

There is no `notes.md` and no unticked item, so I give no `- UNDONE:` lines.
