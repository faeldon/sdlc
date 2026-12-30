Nothing in the docs is false after this diff, so I'm passing it. I checked every doc pointer to `AGENTS.md`, every section it names, and the module rows.

VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:400: "(AGENTS.md, *The factory*)" is still true, but the pinned-parsing sentence is now one clause in that section. A short pointer to the factory README would hold up better. {docs S low}
- Done well: the new `AGENTS.md` still has every heading that `CONTRIBUTING.md` names, *The factory* and *Invariants the tests enforce*. Each list it dropped now sits where its pointer leads. The docstrings in `land_change.py`, `closing.py` and `sdlc.py` took over the "write before its WAIT" and "write with no WAIT" wording. The `CONTRIBUTING.md` *Layout* rows now cover `board.py` and `run_records.py`, and mark `metrics.py` and `indicators.py` as pure.
- Every module in `scripts/` and `plugins/factory/scripts/` is named in `CONTRIBUTING.md` or the factory README. This backs the new `AGENTS.md` line "CONTRIBUTING.md's *Layout* has a row for each".
- I read `AGENTS.md`, `docs/CONTRIBUTING.md` (the diff and the lines that mention `AGENTS.md`), and the `AGENTS.md` mentions in `README.md` and `docs/REFERENCE.md`. I also read `intent.md` and the diffs of `sdlc.py`, `closing.py` and `land_change.py`.
- I didn't read the test diffs or the gate record, and I ran no commands beyond reading and grep.
- The `README.md` and `docs/REFERENCE.md` mentions of `AGENTS.md` are about a host's own file, so this change leaves them true.
