VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:859: the sentence "A\nclick opens" now has an odd line break after the inserted text. Rewrap it. {docs S low}
- Done well: AGENTS.md's board paragraph and "factory" paragraph both gained the seed folder and `seed_drafts()`/`register()` pointers without repeating REFERENCE's detail. README's dashboard row matches the new behaviour. REFERENCE's "3-hour timeout" matches `AGENT_TIMEOUT = 3 * 3600` in `factory_records.py`.
- I found no doc that went false. `/state.json` is described only in general terms, so the added fields contradict nothing. CONTRIBUTING.md has no board-specific claim the diff changes.
- Read: AGENTS.md, README.md, REFERENCE.md (the diff hunks), the CONTRIBUTING.md and REFERENCE.md greps, `intent.md`, and the diff for `sdlc.py`. I ran only greps and `git diff`.
- Not read: the full `board.py`, `board.html` and `factory_records.py` diffs. The REFERENCE claims about the card states (drafting its intent, spec-writer running, waiting for your yes, no spec draft yet) are checked only against the intent and the `factory_records.py` timeout lines.
