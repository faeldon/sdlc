VERDICT: CHANGES

- CHANGE: [context] .sdlc/REVIEW.md:69: the new bullet says the code that judges or parses an agent's reply is "`factory.py` code", and its first example is the evidence check's citations. Those are read in `plugins/factory/scripts/evidence.py` (`cited_commands()`, `evidence_problems()`), and `- RECOVER:` items are read in `plugins/factory/scripts/landing.py`. A reviewer of a diff to either file could think the bullet doesn't apply. Edit: replace "`factory.py` code that judges or parses an agent's reply" with "Factory code (`factory.py`, `evidence.py`, `landing.py`) that judges or parses an agent's reply".
- CHANGE: [context] .sdlc/REVIEW.md:90: the new bullet names the board as a long-lived process that "keeps one version in memory while the steps it starts load another". A running board reloads `sdlc.py` and `board.py` from disk when a script beside them changes (the `scripts/board.py` docstring). It keeps the old pair only when the new one won't load, and says so in `reload_error`. Edit: drop "the board, " from the parenthesis, leaving "(autopilot's loop, a landing run from the base branch)".

## Notes

- NIT: .sdlc/REVIEW.md:69: "A reviewer's nit that says the mend can't fix it is a stop, not `minor`" can be read as a rule the run already enforces, but `notes.md` files it as a recommendation still to be built. Wording such as "describes a stop: raise it as a CHANGE, never a nit" would say what a reviewer should do. {docs S low}

**Done well:**
- The four bullets follow the shape of the ones already there: what goes wrong, where, and what to look for. None names a change by its number alone.
- The "nine, from `244`, `249` and three earlier factory changes" count matches the table in `notes.md` (103, 105 and 145 are the three).
- `guide/review.md` is left alone.

**Other docs:** I found nothing in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` that this diff makes false. It only adds bullets to `.sdlc/REVIEW.md`, and their mentions of that file still hold. I found no need for a new line in any of them.

**What I read and ran:**
- `intent.md`, `notes.md`, `checks.md`, the diff, `.sdlc/REVIEW.md` and the start of `build/round-1.gate.md` (PASS). This is a Tier 1 change, so there is no spec or plan.
- `AGENTS.md` as loaded in context. For the other three docs, I grepped for mentions of the review doc and read the relevant part of `docs/CONTRIBUTING.md`, not each file in full.
- Greps and excerpts of `scripts/board.py`, `evidence.py`, `landing.py`, `factory.py` and `guide/process.md`.

I did not recheck the history figures in `notes.md`.
