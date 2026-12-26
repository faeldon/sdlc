- KEPT: security: C1: scripts/register_github.py:974 (`filed_by_someone`), scripts/sdlc.py:13924 (`_closes_report`): the `issue` landing signal for a change's own issue now reads only the `<!-- sdlc:filed -->` line in the issue body. `landing.py` 1678-1684 checks `closes:` first (the ledger's copy, `factory.intent_closes`), then `said["filed"]`, so the ledger no longer covers the change's own number. The filer can edit that body, and nothing in the code I read keeps a copy the filer can't change. The signal can be cleared, and the landing can then approve itself with no person.

## Notes
- I read `_closes_report`, `filed_by_someone`, `filed_text`, `adopt`, `landing.py` around 1678 and `factory.intent_closes`. I ran nothing and didn't read the gate record.
- The change text was cut off after "can clear `filed` in two ways:". I judged only the stated defect. I found no ledger-held record of "filed" anywhere in the factory or `sdlc.py` (`grep` for `"filed"`), so the claim stands as stated.
- A fix could record the adoption in the ledger, or in a trailer or `closes:`-style line a branch can't edit, and have the landing read that instead of the body. I haven't judged any fix.
