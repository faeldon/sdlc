I've made the change: the spec-writer's brief now tells it to return its draft unwrapped, and a new test fails if the brief stops saying so. The new test, the `split_draft` tests and the skills tests all pass, and lint is clean; the full gate hasn't been run yet.

This is a Tier 1 change touching two files, so there is no `plan.md`, no `checks.md` and nothing added to `notes.md`. Everything is left uncommitted.

**The brief** (`plugins/factory/agents/spec-writer.md`, *What you return*):
- **Before the spec:** "with nothing before its opening `---`" now reads "with nothing before its opening `---` but an optional preamble line", as the intent's Outcome asks. `split_draft()` already treats text there as the preamble, so this matches what the script reads.
- **New sentence:** "Return both as plain text: never wrap the spec, or the questions, in a code fence, which the person would read as one block and the script could cut in the wrong place."
- **Left alone:** `split_draft()`, `_wrapped_end()`, the spec template and the `---` separator.

**The test** (`tests/test_factory_agent.py`): `test_the_spec_writer_is_told_not_to_wrap_its_draft` reads the brief's *What you return* section and checks it holds both phrases above. Before the brief edit it failed as expected, because the sentence was missing.

**Tests run:**
- The new test and the 11 `split_draft` tests: 12 passed. The 266 tests for wrapped replies still pass.
- `tests/test_skills.py`, which reads `spec-writer.md`: 507 passed.
- `ruff check` and `ruff format --check` on the test file: clean. My first run of these was joined to a `grep` with `;`, so I ran them again on their own.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_factory_agent.py -q -k "spec_writer_is_told or split_draft"
$ uv run --group dev ruff check tests/test_factory_agent.py && uv run --group dev ruff format --check tests/test_factory_agent.py
$ uv run --group dev pytest tests/test_skills.py -q -n auto && git status --short
