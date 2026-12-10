VERDICT: CHANGES

- CHANGE: .sdlc/work/328-escapes-read-against-reviews/notes.md:108: Answer 3 does not set age aside, so its conclusion is unsupported. No 1.12.0 change had 15 days of exposure by 2026-12-07: 48 of the 51 had 3 days or fewer. The "Within 15 days" column therefore compares older changes' 15 days with a few days for 1.12.0. With equal exposure of 3 days (only changes closed at least 3 days earlier, only bugs reported within 3 days of close), I get 1.10.0 2/36 (0.06), 1.11.0 1/26 (0.04), unrecorded 8/83 (0.10) and 1.12.0 7/36 (0.19). That reverses "aged alike … 0.10–0.13 to 0.14" and "not by version". The 3-day figure is biased the other way, because the 2026-12-04 filing sweep falls inside 1.12.0's first days and outside the older changes'. Fix: show both measures with their n, and say this data can't settle whether the rise follows the version unless a better comparison does. Then correct lines 119–132 to match, including "The cause, as far as this reading goes", so it no longer attributes most of the 0.39 to counting and the sweep as if the version had been ruled out. The landing's summary of the change should not repeat the old claim.
- CHANGE: .sdlc/REVIEW.md:69: The bullet for the most frequent escape sends reviewers to the wrong place. It says "`factory.py` code that judges or parses an agent's reply", but the evidence citations it names first are read in `plugins/factory/scripts/evidence.py` (`cited_commands()`, `evidence_problems()`). `unrecovered()` and `read_proposals()` are in `landing.py`. A reviewer of a diff to either file could skip the class. Fix: say "code in `plugins/factory/scripts/` (`evidence.py`, `factory.py`, `landing.py`) that judges or parses an agent's reply".

## Notes

- NIT: .sdlc/work/328-escapes-read-against-reviews/notes.md:123: "Within each version the escapes are one or two changes" is contradicted by the same sentence, which lists three changes for 1.12.0 (244, 249 and 237); 237's escape is also on neither named subject {docs S med}
- NIT: .sdlc/REVIEW.md:76: "A reviewer's nit that says the mend can't fix it is a stop, not `minor`" is hard to act on; say what the reviewer should do, for example "raise it as a CHANGE, never as a nit" {docs S med}

**Done well:**
- The escape table adds up: 20 rows split into 2 with no record, 2 named, 6 nearby and 10 none.
- My recomputation of answer 2 from history matched exactly (Tier 2: 18 against 82 changes, 1.28 against 0.61; window: 3 against 48, 1.33 against 0.23).
- The records I spot-checked say what the notes say they do: 244's F2 and F8, 249's D2, 216's D8 escalation and 077's F4.

**What I ran:**
- No tests. `build/round-1.gate.md` records the round check as PASS.
- Read-only `git log`, `git show`, `git grep` and `git ls-tree`.
- Inline `python3 -B` scripts that recounted questions and escapes by version from history. My 15-day counts match the notes' (2, 4, 7 and 8), so the 3-day comparison uses the same bug set.
