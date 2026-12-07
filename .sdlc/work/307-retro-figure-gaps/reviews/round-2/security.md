VERDICT: PASS

## Notes

This round has no Critical, High or Medium findings. The rework changes how a scan labels reads, plus two pieces of docs wording. None of it adds or widens a trust boundary.

**Both changes kept from round 1 are done:**
- **test, R16, nested definitions.** `_exits()` in `scripts/retro.py` now returns False when the statement is itself a definition (`isinstance(stmt, _SCOPES)`). `KINDS_SCANNED` in `tests/test_surface.py` now has `def early(): return 1` followed by `s["after_def"]`, before any real exit, and the builder put `after_def` in `EVERY_RUN`. The fix is limited to `ast` analysis of the plugin's own sources: nothing is evaluated and no command runs.
- **docs, how far a hand spec's drift reaches.** I compared `docs/REFERENCE.md` with the wording the kept change asked for:
  - A spec the factory never built (no `decision.md`) gets `requirements` and `model`, plus drift when its intent has a `spec_hash:` line.
  - A spec the factory built gets the run's own fields and no drift.

  `scripts/metrics.py`'s docstring now says the same. D1 is still open, and both docs describe the narrower case that was built.

**Trust boundaries:** this round touches none. The ones I checked in round 1 are unchanged: `spec_hash:` is checked against `OBJECT_ID_RE`, and `mark-spec` gets its path from a branch name that must match `DIR_RE`. `scripts/sdlc.py` wasn't in the rework.

**Gate:** `build/round-2.gate.md` reads PASS (`./check.sh`, exit 0). I didn't run it again.

**Round 1's nit is still true:** `cmd_mark_spec()` is unchanged, and it still runs `hash-object -w` without checking for a symlink.

- NIT: scripts/sdlc.py:2575: `git hash-object -w` follows a `spec.md` that is a symlink, so it stores the target's content as a local, unreferenced blob. It's harmless, since the blob is never pushed and its text never leaves the counts, but `mark-spec` could refuse a symlinked `spec.md` {robustness S low}
