VERDICT: PASS

The kept security finding is fixed. In `session_edits()` (`factory.py`), the restore copy is now written on every recorded section to `runs/<name>.<session>.before`, over whatever was there. `edit_problems()` cites a copy only when its sha256 equals the section's `WAS:` digest. Otherwise it says "restore it to the text whose sha256 is WAS <digest>". A test at `tests/test_factory_edits.py:168-180` pre-places `decisions.md.before` and `decisions.md.s-1.before`. It checks that the problem text cites the session-named copy, never the bare one, and that a replaced copy gets the WAS-digest wording.

## Notes
- `checks.md` doesn't exist in this change's folder, so there are no acceptance checks to read.
- The spec names no end-to-end command, so I ran the closest path, which is the change's own test file `tests/test_factory_edits.py`. All 7 tests pass.
- The round-2 gate record is `GATE: PASS`.

## Evidence
$ cat .sdlc/work/276-stop-on-agent-ledger-edit/build/round-2.gate.md
$ uv run --group dev pytest tests/test_factory_edits.py -q
