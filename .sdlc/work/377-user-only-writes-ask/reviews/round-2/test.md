VERDICT: PASS

## Notes

All the changes kept from round 1 are done:
- **Typed skills:** `active_skill()` now strips a leading `<command-message>` block, so the shape real sessions record is recognised. The `typed()` helper builds that shape for both the pass and deny cases. A tag quoted inside prose still counts for nothing.
- **Replies starting with a path:** the text form now requires `/<plugin>:<skill>`, and `a-reply-starting-with-a-path` covers it.
- **Harness cases:** their text now begins with the command, so removing `_harness()` would turn them into passes and fail the deny tests. `a-harness-command-after-it` covers the opposite direction.
- **The two nits handed to the builder:** `test_unreadable_skills_ask` reaches the "skills couldn't be read" `ask`, and the R12 test asserts each of its three folders holds files.

One nit from round 1 is still true:

- NIT: tests/test_guard.py:380: the end-to-end run uses `sys.executable`, not the hook's `uv run --quiet --script` command that the plan names, so the PEP 723 block is never exercised as the hook runs it {tests S low}

**`checks.md`, "User-only steps are documented":** the rework didn't touch it. I expect it to pass on this build and to fail without the change. It joins lines before matching phrases and leaves the tree unchanged. I did not run it.

**The run:** the gate record shows `PASS`, exit 0, `./round-check.sh` with `Scope: round`. Its quoted tail gives no test count. I ran `uv run --group dev pytest -q tests/test_guard.py`, which reported 58 passed.
