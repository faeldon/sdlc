VERDICT: PASS

## Notes

**Round 1's kept security change is fixed** (`plugins/factory/scripts/factory.py`, `session_edits()` and `edit_problems()`):
- **The script writes the copy itself.** Each time it records an edit, it writes `runs/<name>.<session>.before`, replacing anything already at that path. The record's new `COPY:` line names the copy, and the records ledger vouches for that record. The session id comes from a file the agent can edit, so it is cleaned with `[^A-Za-z0-9-]` → `_` before it becomes part of a filename. A crafted session id can't reach outside `runs/`.
- **A copy is offered only while it still matches.** `edit_problems()` suggests restoring from a copy only while the copy's sha256 equals the section's `WAS:`. Otherwise it gives the `WAS` digest to restore to. For a file that didn't exist before, it says to remove it. This rules out three cases:
  - a copy the agent planted under the old `decisions.md.before` name, which is no longer cited;
  - a copy the agent planted under its own session's name, which the script overwrites;
  - a copy changed after the record was written, which fails the hash check.

  A copy left from an earlier stop belongs to a different session and carries its own record section and `WAS:`, so restoring it can't wipe answers given since.
- **The new test covers it.** `test_a_copy_the_agent_placed_is_never_the_restore_source` covers both planted names and a copy rewritten after the stop.

**The nit handed to the builder is done.** The README's `runs/edited.md` row now says the check compares the files before and after each session and is no sandbox, because a process the agent left running can write after the second look.

**Low, no change needed: the copy is written through a symlink.** `(folder / copy).write_bytes(was)` follows a symlink. An agent could place a symlink at `runs/decisions.md.<session>.before` and the script would write the ledger's earlier text to wherever it points. This gives the agent nothing it lacks: a builder already has Write and Bash as the same user, and the content is the person's own earlier ledger. Not a finding.

**What I checked and ran:**
- Read the reworked diff in `factory.py` and the README, the builder's round-2 report, and the round-2 gate record: PASS, `./check.sh`, exit 0.
- Ran `uv run --group dev pytest -q tests/test_factory_edits.py`: 7 passed.
