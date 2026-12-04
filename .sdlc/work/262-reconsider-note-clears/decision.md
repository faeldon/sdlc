DECISION: READY

**Why:** The change does what the intent asks. The approver's `## Reconsider the approach` section is now filed as a `look` reason in both `factory.py` and the pinned `factory_records.py` copy. `reading()` and `card_reading()` show it only while the look is open, so `status`, the board and `decide`'s `next` agree. All three round-1 reviewers returned PASS. The gate record is green. The tests cover an answered look, an unanswered one, the archive case and the pinned copies.

**Open items:**
- NIT (code reviewer): `RECONSIDER_LOOK` and the first-sentence regex are duplicated across `factory.py` and `factory_records.py`. This is the repo's pinned-copy pattern, and tests cover it.
- NIT (docs reviewer): `plugins/factory/README.md:78` has one very long line and should be rewrapped.

**Decisions to confirm:**
- SETTLED: D1: The intent's Outcome keeps `restart` archiving the decision as today and allows the archive as enough. The code reviewer and the behaviour reviewer both found the diff consistent with that. An archived `decision.md` adds no current look, and ticking the old look on restart would write the person's mark for them.

**For the person at ship:**
- Look first at `escalation_reasons()` and `reconsider_look()` in `plugins/factory/scripts/factory.py`, and at `reading()` and `reasons()` in `scripts/factory_records.py`.
- The working tree also carries small edits outside the main fix: comments in `sdlc.py` (`_hand_digests`, `_vouch`) and a `deadline` read hoisted out of the loop in `cli_status`. These are the nits the intent says it takes in, and the behaviour reviewer found no problem with them.
- No published interface is touched.

- IMPACT: patch — an answered reconsider note now leaves Needs you, which is a fix to the factory's behaviour. Nothing anyone holding the previous release has to do differently.

`notes.md` does not exist, so there are no undone items.
