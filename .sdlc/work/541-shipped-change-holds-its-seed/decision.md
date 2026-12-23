DECISION: READY

**Why:** A shipped change that hasn't closed now holds its seeds and nits in `status`, `status --json` and the board, and reviewers ran tests for both the shipped and dropped cases. All round-2 reviews pass, the one kept docs change from round 1 is made, and the round-scope gate is green. One default, D1, is left for your yes at the landing.

**Open items**
- None. The only kept CHANGE (docs C1, the board paragraph in `docs/REFERENCE.md`) was fixed in round 2.

**Decisions to confirm**
- CONFIRM: D1: The build shows a seed that comes after a shipped change's seed as `ready`, with that change in `depends_on`, the same as behind an open change. The intent's Outcome says it "stays `waiting`" and also "as it would for an open change", and both can't hold. `plan.md` follows the second, and your yes at the landing is enough to confirm that reading.

**For the person at ship**
- Look first at `analyze()`'s new `holding` list in `scripts/sdlc.py` and the three callers that pass it to `next_up()`: the two `status` forms and `register()` in `scripts/board.py`. `open` keeps its meaning.
- The intent's *Affected* section already names what changes for readers of `status --json` and the board: a shipped change's seed counts as being built.

- IMPACT: patch — a seed whose work has shipped is no longer offered for a second change, and nobody has to do anything differently.

- UNDONE: `status`'s `■ Bugs` count leaves out a bug an open change fixes, read from `analyze()`'s `open`, so a bug a shipped change fixes counts as open until its close. Left as it is: the intent keeps every other reader of `open` unchanged. → dropped: the same fault as the `pre-existing:` item below, which is filed
- UNDONE: pre-existing: scripts/sdlc.py:15373: `status`'s `■ Bugs` figures still read `a["open"]` alone, so a bug whose fix has shipped but not closed is still counted as open and pointed at `/sdlc:bug`, while Next up now counts it as being built. → nit: scripts/sdlc.py: status's Bugs figures should count a shipped, unclosed change's fix as being built {robustness S low}
