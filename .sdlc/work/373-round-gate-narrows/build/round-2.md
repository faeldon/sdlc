## Build report: 373, round 2 rework

All eight kept items and the nit are fixed. This session reran every command the report cites, and all passed:
- `tests/test_round_tests.py`: 105 tests pass.
- `test_windows`, `test_nothing_local`, `test_suite_shape` and `test_modules`: 414 tests pass.
- Ruff and the format check are clean on the changed files.
- The R14 acceptance check passes.
- A fresh draw of the corpus matches `.sdlc/round-corpus.json` byte for byte.

HEAD is still `4b8ad63d`, with everything uncommitted.

The test-only items were checked earlier in the session, not in this rerun. I removed the line behind each one at a time and confirmed its test fails, restoring the file after each run; that was six checks in all. I didn't run the full suite myself; the gate runs every test anyway, because `.sdlc/round-tests.py` is on the run-everything list.

**Kept items:**
- **code, line 828 (R7, a name the callee also uses):** I first added the reviewer's three cases to `WIDE_LISTERS`: the caller's local `d`, the keyword `d=`, and a pass-through `_g(d)`. All three failed. Fixed in `_arguments()`: a name the passed value reads now reaches the callee under a caller-qualified name such as `d@test_it` (the new `_renamed()`), which no code can spell. The callee's own parameter `d` can no longer hide the caller's. All three now pass.
- **code, line 1357 (R4, a shared-name file read through a helper):** I first added a helper `readme_help.py` that reads the factory README by its path, plus a test that only calls it. That test failed. Fixed with a new `helper_path_readers()`: a helper function that names the file and reads it by its path makes every test calling it a reader too. On this repo, `templates/spec.md` and `templates/plan.md` pick `test_factory_depth.py`, `test_factory_loop.py` and `test_factory_decisions.py` again (16 files each). The factory README stays at 36.
- **test, the `<parent>/<name>` string:** added `test_factory_suffix.py`, which reads `ROOT / "plugins" / "factory/README.md"`. It fails with the `endswith` branch removed.
- **test, `select()` using `helper_listers()`:** added `test_md_docs.py` calling `md(ROOT / "docs")`, checked against `docs/guide.md`; the test names neither the file nor its folder. It fails with the `helper_listers()` check removed from `select()`.
- **test, R8 in `reads_source()`:** a read whose path overflows the join guard now counts as reading `scripts/unnamed.py`, a script none of its strings names. It fails with the marker check removed.
- **test, R8 in `_folders()`:** the test now asserts `"**" in folders`. It fails with the `**` marker removed.
- **test, R9:** added `test_the_corpus_reads_land_records_and_drops_gone_definitions`. Change 401's land record yields a case, and change 402, whose only definition is deleted later, is dropped and counted on stderr. It fails with `land` removed from `RECORD_RE`, and with the dropping rule removed.
- **test, `checks.md`:** the check now greps for `tracked path shares`. A copy of the selector without that sentence fails the check.
- **nit:** deleted `_helper_trees()`, which had no callers left.

**Also changed:**
- The selector's docstring now says the shared-name rule also applies through a tests' helper's function.
- `plan.md`'s "As built" section records this rework.
- `notes.md` is unchanged.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_round_tests.py
$ uv run --group dev pytest -q tests/test_windows.py tests/test_nothing_local.py tests/test_suite_shape.py tests/test_modules.py
$ uv run --quiet --group dev ruff check .sdlc/round-tests.py .sdlc/round-corpus.py tests/test_round_tests.py
$ uv run --quiet --group dev ruff format --check .sdlc/round-tests.py .sdlc/round-corpus.py tests/test_round_tests.py
$ doc=$(sed -n '/^"""/,/^"""$/p' .sdlc/round-tests.py | tr -s '[:space:]' ' ') && for word in 'module docstring' 'tracked path shares' 'across modules' 'cached'; do printf '%s' "$doc" | grep -qF "$word" || exit 1; done
$ uv run --quiet --script .sdlc/round-corpus.py > /tmp/373-corpus-again.json && cmp /tmp/373-corpus-again.json .sdlc/round-corpus.json
