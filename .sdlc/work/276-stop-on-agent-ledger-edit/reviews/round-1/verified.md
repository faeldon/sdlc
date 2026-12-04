- KEPT: security: C1: plugins/factory/scripts/factory.py:4198: `runs/<name>.before` is neither watched nor vouched, and `session_edits()` skips writing it when the file exists. A builder can pre-place a copy holding its own tick, and a stale copy from an earlier incident would also be cited. `edit_problems()` then offers either one as the restore source.

## Notes
I read `session_edits()` and `edit_problems()` in `plugins/factory/scripts/factory.py` (lines 4150–4290) and ran nothing. The copy is written only when `not copy.exists()`, and `edit_problems()` cites it whenever the file exists, without comparing it to the section's `WAS:` digest. Checking the copy against `WAS:` (or a per-session name) would settle it.
