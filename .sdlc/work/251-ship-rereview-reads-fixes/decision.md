DECISION: READY

**Why:** All four reviewers passed in round 1, and the gate record reads `GATE: PASS` on `./check.sh`. Every requirement R1–R17 has code and a named test. The wind-down sits inside the `fix` branch of `_question_head()`, so it can't recommend filing an Important or an `open` finding. `fix_scope()` hashes without `-w`, so a re-review scope check writes nothing. No `notes.md` or `decisions.md` exists, so there are no open decisions, defaults or undone items.

**Open items:** none. These are minor Nits from the round:
- code: `skills/ship/SKILL.md` has long lines in Steps 5 and 6 that should be re-wrapped.
- code: `fix_scope()` leaves `paths` and `new_paths` empty on a git failure; `why` still says why.
- test: the docstring at `tests/test_modules.py:980` is left short after the edit.
- docs: `docs/REFERENCE.md:771` could add "and its review rounds" to the marker paragraph.

**Decisions to confirm:** none.

**For the person at ship:**
- Look first at `record_review_round()`, `fix_scope()` and `_question_head()` in `scripts/sdlc.py`, and at the `--fixes` branch of `cli_preflight`.
- On a deep diff, `findings --shipping` now writes unreferenced blobs to the git object store (`hash-object -w`). The spec says so loudly and AGENTS.md documents it. If that write is unwelcome, the spec's fallback keeps the text in the marker instead.
- Spec's *Contracts touched* approves the ship-question wording, the 2–4 options with `yes` first, and the marker write. No contract is broken or relaxed: no `- CONTRACT:` or `- RELAX:` line.
- The paid, interactive `/sdlc:ship` pass on a deep diff, listed in the spec's Verification, was not run.

- IMPACT: minor — someone holding the previous release can now newly get a scoped re-review of fixes, and a question that winds down to filing Nits.
