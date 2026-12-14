DECISION: ESCALATE

**Why:** The build looks complete: all round-2 reviews pass, the eight changes kept from round 1 are fixed, the round gate is green, and the fixture rule follows your direction. Two defaults in `decisions.md` are still open and only you can decide them. One raises a cap the spec says to ask about first, and the other is about the scope of this change.

**Open items**
- None. There is no unresolved CHANGE. The remaining nits are marked `minor` in `findings.md`.

**Decisions to confirm**
- ESCALATED: D1: `PROSE_CAP` went from 27 to 28, but spec R3 says `PROSE_CAP` holds, and its Boundaries say to ask before any cap rises.
  - OPTION: raise it to 28 — keeps R8's reading that an overflowed path join may name any script, which can only widen a pick; the cost is that `test_resolve.py` now also runs on such a docstring-edit round.
  - OPTION: keep 27 and have `reads_source()` ignore the overflow marker — the cap holds, but R8's reading is lost for tests that read source, and the code and its R8 test need a rebuild.
  - WHY: R8 names this exact reading, and it can only widen.
- ESCALATED: D2: this is a question of scope. The spec's D1 step says to stop if a rule it doesn't name widens a pick, and the builder went on. Your direction R1 has since fixed the fixture half (371 and 372 now pick 66 and 67 files instead of the whole suite). What is left is 370's `factory.py` picking 46 through the caller walk, which the spec keeps.
  - OPTION: go on as specced, with your fixture rule added — 352, 370, 371 and 372 all narrow; `factory.py` changes still pick widely through the caller walk until a later change takes it on.
  - OPTION: stop and respecify — the caller walk could get its own rule, but this change waits for a new spec, and the spec currently forbids touching `CALLER_DEPTH` and `HUB_READERS`.
  - WHY: the spec keeps the caller walk, and no builder invents a rule.

**For the person at ship**
- **Look first at `kind()` in `.sdlc/round-tests.py`, a sensitive path.** A non-Python file in a folder under `tests/` now runs only its readers, not the whole suite. You directed this (R1), and it narrows the spec's *Doubt still widens* contract. The landing still runs the full `./check.sh`.
- **Then look at `PROSE_CAP = 28`** in `tests/test_round_tests.py` (D1).
- **The saving is smaller than hoped.** 352's diff picks 26 files, about a third of the suite, where the spec's Verification hoped for about a fifth. 370 still picks 56.
- **Real round times are not measured yet.** Whether factory round gates get much shorter than landing gates will only show in later changes.
- **Published interfaces:** none touched.

- IMPACT: none — only this repo's own round selector, its corpus and its tests change; nothing a host receives.

**Undone items**
- UNDONE: `FAILING_RE` in `.sdlc/round-corpus.py` takes every `tests/test_*.py` a failed tail names, so a path in an assertion's message (349's `test_land.py`, a parameter of `test_windows.py`) is a case too; reading only `FAILED tests/...` and `tests/...:<line>:` lines would be exact. → nit: .sdlc/round-corpus.py, .sdlc/round-corpus.json: Read only a gate tail's failing-test lines into the round corpus {robustness S low}
