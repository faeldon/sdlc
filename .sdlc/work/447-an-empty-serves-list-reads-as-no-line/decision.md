DECISION: READY

**Why:** The reviewers passed all three roles in round 1, and the gate record is green. Every Outcome item has code and a test. `serves_of()` reads `[]` and a bare `serves:` as None through all three readers: `load_change()`, `_change_record()` and `artifact_gaps()`. The ship, sync and close output check still refuses it with the missing line's gap, so `[]` is never taken as the person's `none`. The only finding is a style nit about wrapping in `docs/REFERENCE.md`. It can't stop a later run, so it isn't carried.

**Open items:**
- None. The one NIT, from the code and docs reviewers, is the `docs/REFERENCE.md` ~1416 paragraph left over the wrap width. It is minor and doesn't need carrying.

**Decisions to confirm:** none. There is no `decisions.md` for this change, so no defaults are open.

**For the person at ship:**
- Look first at `scripts/sdlc.py`: `serves_of()`, its three call sites, and the removed `serves: empty` branch in `serves_errors()`.
- Then look at the new `empty_serves` tests.
- No published interface is touched. Only values that were refused before now read differently. The intent's Contracts section says the same.
- The behaviour reviewer ran `vet` on a scratch repo for both spellings and saw no `serves:` problem.
- The reviewers did not run the `status` or board path by hand. It rests on the `needs_of()` unit test.

- IMPACT: patch — an empty `serves: []` or bare `serves:` no longer puts a building change under Needs you; nothing else changes for someone on the previous release.

**Undone items:** `notes.md` does not exist, so there are no unticked items and no `- UNDONE:` lines.
