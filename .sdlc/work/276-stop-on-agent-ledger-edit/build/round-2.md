I fixed round 1's kept security change and the README nit; everything is uncommitted. The change's tests, along with the doc, shape, Windows and module checks, pass when run by name: 219 tests. Lint and format are clean. I didn't rerun the whole suite; the gate's own run covers that.

The first copy of this report cited the right test command, but the passing run of it was chained after a `sed` call. The script therefore matched the citation to the earlier failed run, where `test_no_test_takes_a_fixture_it_never_uses` failed on an unused `capsys` argument in the new test. That argument is gone, and I reran each cited command on its own.

**KEPT, security, C1 (an agent could supply the restore copy).** Fixed in two layers:
- **The copy belongs to one session.** Each time the script records an edit, it writes the file as it was to `runs/<name>.<session>.before`. It writes over anything already there and names the copy on a new `COPY:` line in the record. That record is registered in the records ledger, so an agent can't rewrite it unnoticed. The session id goes into a filename, and the agent can edit the file it's read from, so it's cleaned to letters, digits and `-`.
- **The copy is offered only if it still matches.** `edit_problems()` suggests restoring from the copy only while the copy's sha256 equals the record's `WAS:`. Otherwise it says to restore the file to the text with that `WAS` digest. For a file that didn't exist before, it says to remove it.

A copy the agent planted, rewrote afterwards, or left from an earlier stop is never offered.

- **New test:** `test_a_copy_the_agent_placed_is_never_the_restore_source`. It plants copies under both the old name and the session's own name; the script's copy replaces the planted one and is the only one offered. Then it rewrites that copy, and the stop names the `WAS` digest instead. It failed before the fix, as expected.
- Two existing tests now check the per-session copy name.

**Nit (README).** The `runs/edited.md` row now explains the `COPY:` line and the `WAS` match. It also says the check compares the files before and after each session and is not a sandbox: a process the agent leaves running can still write after the second look.

`plan.md` now describes the per-session copy and lists the new test. Nothing was added to `notes.md`, I raised no new decisions, and every requirement has a test.

## Evidence

$ uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_loop.py::test_move_never_trips_the_builder_s_next_session tests/test_factory_docs.py tests/test_suite_shape.py tests/test_windows.py tests/test_modules.py
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
