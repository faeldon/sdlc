VERDICT: PASS

The kept security finding is fixed. `session_edits()` now writes the restore copy to a per-session name, `runs/<name>.<session>.before`. It overwrites whatever is there and records the name on the section's `COPY:` line. `edit_problems()` offers a copy only when its sha256 equals the section's `WAS:` digest. Otherwise it says "restore it to the text whose sha256 is WAS <digest>". A planted or stale copy is therefore never offered as the restore source. `test_factory_edits.py` covers this at lines 168–180: a pre-placed `decisions.md.before` and a replaced session copy are not cited, and the problem text names `WAS` instead. All 7 tests in that file pass.

## Notes
- NIT: tests/test_factory_edits.py:1: no test runs a resolver session, although `EDITS_ROLES` names it and the intent says the guard covers it {tests S low}
- The earlier nit about the nested conditional on the `text +=` separator line is still true. It was not raised here: `plugins/factory/scripts/factory.py:4189` still has that expression, so it stays with the weights from round 1, `{style S low}`.
- Done well: the fix is two layers. The copy gets a name unique to the session, and the offer is gated on a digest check against the vouched record, so a swapped file is caught even after it is written.
- I ran only `tests/test_factory_edits.py`, in the foreground. I did not run the gate, which is the script's.
