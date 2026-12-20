The kept change is done. The skill now says `<n> minutes`. The REFERENCE nits are still true.

VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1017-1019: "how long it has sat (in hours past the hour, days past the day) and the command…" reads a little awkwardly. Rewording would help {docs S low}.
- NIT: docs/REFERENCE.md:1017-1019: the new text is wrapped unevenly. The paragraph could be reflowed {docs S low}.

Done well: the skill, REFERENCE's Stalled paragraph and the card example all use the new wording. A grep for `since HH:MM` and `stalled at` found no other stale copy. The only `since HH:MM` hits left are the `stopped: mending…` line at REFERENCE.md:1044, which is a different message.

I read AGENTS.md, README.md and the diffs of `docs/REFERENCE.md` and `skills/status/SKILL.md`. I ran only the grep.
