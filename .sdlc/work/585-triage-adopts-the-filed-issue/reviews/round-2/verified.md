- KEPT: security: C1: scripts/register_github.py:988 (`filed_by_someone`), scripts/sdlc.py:13925 (`_closes_report`), plugins/factory/scripts/factory.py:2587 (`cmd_start`): A filer can close their own issue N, and the `issue` signal then fires on nothing. `fresh()` lists only open holders, so a closed issue is in neither `seen["issues"]` nor `seen["entries"]`, and `filed_by_someone()` returns False. `cmd_start` runs only `record_closes()`, and R10 keeps N off `closes:`. The only ledger records of N come from `record_own_issue()`, called in `open-seed` and autopilot, so a change opened by hand has none.
- KEPT: docs: C2: docs/REFERENCE.md:1373-1376 (the `filed` sentence in *Issues people file*): the sentence says `filed` is read "never from the body", but `filed_by_someone()` also returns true when the body holds `<!-- sdlc:filed -->`. A grep found no mention of `filed_unread` in the docs.

## Notes
- I ran nothing. I read `filed_by_someone`, `fresh`, `_closes_report`, `cmd_start`, `record_own_issue` and the REFERENCE.md passage.
- For C1, I assumed GitHub lets the person who opened an issue close it, and that a change's issue is still open when the landing runs. I did not check the landing's own reading of `said["filed"]` again.
- One fix for C1 would call `record_own_issue()` from `cmd_start` for a change whose own issue is a filed one. That is the builder's choice.
