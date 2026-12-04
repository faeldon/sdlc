VERDICT: PASS

The kept security change is done. `session_edits()` now writes the restore copy itself, every time a section is recorded. It names it `runs/<name>.<session>.before`, overwrites whatever stands there, and records it on a `COPY:` line. `edit_problems()` cites a copy only while its sha256 equals the section's `WAS:` digest. Otherwise it says "restore it to the text whose sha256 is WAS <digest>". An agent-placed `.before`, or a stale one from an earlier stop, is therefore never offered as the restore source.

`test_a_copy_the_agent_placed_is_never_the_restore_source` covers this:
- It pre-places both `decisions.md.before` and `decisions.md.s-1.before` holding the ticked ledger.
- It checks that the script's copy replaces the agent's.
- It checks that the stop cites the session copy and not the bare `.before`.
- It then swaps the copy for the ticked text after the fact and checks the stop gives the `WAS` digest instead of a path.

Without the digest check the last step would offer the tampered copy, so the test can fail.

## Notes
- The gate's record, `build/round-2.gate.md`, is green (`./check.sh`, exit 0, `Validation passed`). It gives no test count.
- I ran `uv run --group dev pytest tests/test_factory_edits.py -q` and got 7 passed.
- `COPY:` is read back from the record, which is vouched. An agent that rewrites the copy only turns the advice into the digest form.
- NIT: tests/test_factory_edits.py: nothing exercises `EDITS_ROLES`' `resolver`, or the path where `_claude` returns a `problem` and an edit together; both go through the same code as the builder path {tests S low}
