DECISION: READY

**Why:** All thirteen requirements (R1–R13) are built, and each has a test named in the spec. Every round-1 reviewer, including the behaviour check, returned `VERDICT: PASS`. The gate failed once on an unused `capsys` fixture, which was fixed, and the final record reads `GATE: PASS`. The depth stays script-decided, because `docs_round()` reads only paths, snapshots and the arbiter's file. A docs round that strays outside the docs turns the run full, so a change cannot lighten its own review.

**Open items:**
- None. The reviewers raised three NITs, none of them a CHANGE:
  - code: `_sensitive()` is called more than once on `cmd_start()`'s path.
  - test: the R12 test is arithmetic only, which the spec defines it to be.
  - docs: the README passage is dense.

**Decisions to confirm:**
- There is no `decisions.md` and no `notes.md`, so no blocking decision or default is open.

**For the person at ship:**
- Start with `plugins/factory/scripts/factory.py`: `docs_round()`, `_rounds_at_depth()`, `_judge_rounds()` and `depth()`'s two new options. Then `run_state.py`'s `loop_state()` and the new `## docs` part of `prompts/rework.md`.
- No published interface is touched beyond what the spec's *Contracts touched* names. The factory README bullet and the build question and preview wording change together from the same `start` output.
- The full suite has run once, in the gate, on this build. I did not see an end-to-end paid factory run, which the spec says no requirement rests on.

- IMPACT: patch — a light factory run whose last round keeps only doc changes now gets one docs-only round instead of escalating. It's a better outcome for existing runs, and nothing anyone has to do changes.

**Undone items:** `notes.md` has no unticked items, so there are none to dispose of.
