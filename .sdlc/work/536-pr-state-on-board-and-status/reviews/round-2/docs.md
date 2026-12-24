VERDICT: PASS

## Notes
- NIT: scripts/board.py:1436: the comment still says the proposal's words are "what close last saw", but they now include GitHub's reading {docs S low}

**Kept change from round 1 (`docs/REFERENCE.md:391`): done.** The paragraph now says `status` and a running board each ask at most once every five minutes, so at most twice with both in use. This matches `scripts/pr_reading.py`'s docstring and the spec's *The board* section.

**The other two round-1 nits are fixed:** `AGENTS.md:199` and `docs/FEATURES.md:59` now say "each reading".

**Done well:** `AGENTS.md` now separates what close decides from (its record and its own reading) from what `status` and the board say GitHub shows now. It also counts the new cache among the four state writes made with no WAIT, as R21 asks.

**Read and run:**
- I read `docs/REFERENCE.md` (lines 340–429), `docs/FEATURES.md` (lines 45–74), `spec.md`, `scripts/pr_reading.py`, `scripts/board.py` (lines 1420–1459) and the round-1 `verified.md`.
- The first two shell calls exited 75 because no machine slot was free. A later call ran `git diff -U3 -- scripts/sdlc.py AGENTS.md` and greps over the docs for the interval and `On the remote` wording, and for the new function names in `scripts/sdlc.py`.
- I didn't re-read `README.md` or `docs/CONTRIBUTING.md` in full: the rework didn't touch them, and I saw nothing in the `sdlc.py` diff that would make them false.
- I ran no tests and no gate.
