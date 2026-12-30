VERDICT: PASS

## Notes

This round only reworded part of `docs/REFERENCE.md`. No code changed, so the code I passed in round 1 still stands.

**The change kept from round 1 is done.** It was a docs finding, not mine. `docs/REFERENCE.md:1509-1511` now reads "…has its issue's title and summary rewritten too, except on an issue someone filed or one a change has taken, whose words are theirs." That is the wording the change asked for, and it matches `_Run.retitle()`, which leaves alone:
- an issue someone filed,
- an issue a change has taken,
- an issue whose body lacks this seed's marker.

**What the new text says about security:**
- **The "except" sentence** states the boundary between whose words an issue holds and whose it doesn't. Round 1 found that boundary enforced by the `TRUSTED` entry filter, the `adopt:` record and the change label, with D1's seed marker able to rule an issue out but never in. The doc now describes that correctly. The old "but on" wording could be read as the opposite.
- **The added line on sends records** ("a value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it again") describes what `_supersede()` already does. In round 1 I traced it to drop only same-kind, three-part keys on the same target. It exposes nothing new: the records sit in the git common dir as before.
- **No secrets** are in the reworded paragraph. Nothing in it describes a write that skips the `inbox-commit` yes.

**What I checked:** I read the `docs/REFERENCE.md` diff, `decisions.md` and the gate record `build/round-2.gate.md` (PASS, `Scope: round`, exit 0). I compared `build/round-1.files` with `build/round-2.files`: only `docs/REFERENCE.md`'s hash differs, so `scripts/register_github.py`, `scripts/trackers/github.py` and the tests are the same as in round 1. I ran no tests, since the only change is doc prose and the gate is green.
