VERDICT: PASS

## Notes

No nits. The rework changes only `_part_run()` and its tests, and makes none of the four docs false.

- **Kept changes (both done):**
  - `_part_run()` now skips a call only when its single part is its whole text, so a single command with a comment is matched and takes the call's exit.
  - The new test covers a comment line before the command, a trailing comment and a comment line after it, each with exit 0 and exit 1. I read the test but didn't run it.
- **Done well:** `_part_run()`'s docstring states the new single-command case next to the rule it is an exception to. The module's *Parts of a call* paragraph and `command_parts()`'s docstring still match the code.

**What I read:**
- the change's `intent.md`, `decisions.md`, `notes.md`, the round 2 build report and my round 1 review; this Tier 1 change has no `spec.md` or `plan.md`
- `git status` and `git diff`
- `_part_run()`, `_expected_run()` and the module docstring of `plugins/factory/scripts/evidence.py`
- `AGENTS.md`, from the session context
- `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, searched with `grep` for wording about comments, call parts, chains and pipelines, not read end to end
