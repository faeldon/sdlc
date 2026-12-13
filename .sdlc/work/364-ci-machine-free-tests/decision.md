I've checked the diff's two test edits against the intent and the round-1 reviews; now writing the decision, with the one pre-existing docs item filed as a low bug.

DECISION: READY

**Why:** Both tests are fixed as the intent asks, only the two test files changed, and the word-for-word assertion and the barrier are unchanged. The code, docs and behaviour reviews of round 1 all pass, the behaviour reviewer showed each test still fails when what it guards is broken, and the round gate is green. Linux CI itself has not been run, so that part of the outcome can only be confirmed after the landing pushes.

**Open items:** none. No reviewer asked for a CHANGE. The docs reviewer's one nit (the order of the `none` tracker bullet, `docs/REFERENCE.md:1244`) is recorded as minor in `findings.md`.

**Decisions to confirm:** none. The change has no `decisions.md`.

**For the person at ship**
- Look first at `tests/test_factory_ui.py`, around lines 330–340. The pool size is computed from `slot_range` and `step_weight` (12 today) with `usable_cores` pinned to 1. The intent's Approach did not foresee that agents get only part of the pool, so twice the reviewer's weight was not enough.
- In `tests/test_evidence_record.py`, the probe is now the relative path `scratch/probe.py`, with `tempfile.tempdir` set to `/tmp` so that macOS reproduces the Linux condition.
- After the push, check that main's Linux CI job is green. No one could read the current CI log, so another Linux-only failure there has not been ruled out.
- No published interface is touched.

- IMPACT: none — only tests changed, so nothing anyone receives is different.

**Undone items**
- UNDONE: pre-existing: [context] docs/REFERENCE.md:658: lines 658-659, 680, 696, 706, 710, 752, 762, 816 and 1303 still call the change-folder and register audit `check` (`sdlc.py check`). Line 577 says it was renamed to `sdlc.py vet` with no alias, so each of these should say `vet`. The `[commands] check` mentions elsewhere are correct and stay. → bug: low: docs/REFERENCE.md: REFERENCE.md still calls the `vet` audit `check`
