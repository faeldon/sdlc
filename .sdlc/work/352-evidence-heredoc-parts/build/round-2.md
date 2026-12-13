I've addressed all four kept changes. They come down to two fixes in `command_parts()`, and the tests in four files pass; the full gate hasn't run yet.

**A separator on the heredoc's own line now splits.** When a later command on that line has its own `&&`, `;` or `|`, I note which part opened the heredoc. At the end of the line, the body is joined to that part, and the next part starts after the closing line with `;`. For example, `cd wt` / `cat > x.py <<'EOF' && python3 x.py` / body / `EOF` / `git status` now gives four parts: `cd wt`, the `cat` command with its body, `python3 x.py` (after `&&`), and `git status`. The same goes for `cd wt && python3 - <<'EOF' 2>&1 | tail -5`.

Three shapes stay whole on purpose:
- heredocs opened in two different parts of one line (`cat <<A | cat <<B`);
- an opening line that ends in a separator with nothing after it (`cat <<EOF &&`);
- a comment on the opening line after a split.

**A delimiter that runs past the word the pattern reads keeps the call whole.** After the `<<WORD` match, the next character must be whitespace, one of `;&|<>`, or the end of the command. This covers `<<END+1`, `<<EOF+`, `<<EOF''` and `<<E"O"F`.

What I did about each kept line:
- **code, `evidence.py:642`:** fixed as asked; the opening part gets the body, and later parts on that line keep their separators. Both docstrings are updated. The test expecting `cat <<EOF && ls` to stay whole now expects it to split. New tests cover `&&`, `;` and `|` on the opening line, with `_part_exit()` checked for each at exit 0 and exit 1.
- **code, `evidence.py:658`:** the next-character check is added, and the prefix cases (`END+1` with `rm -rf build` inside the body, `EOF''`, `E"O"F`) are in the test's list of calls that stay whole.
- **behaviour, `evidence.py:535`:** fixed by the same check; `cat <<EOF+` … `echo x` … `EOF+` is tested as staying whole.
- **behaviour, `evidence.py:683`:** fixed by the first change. A test shows both shapes from the review splitting into `cd wt`, the opener, the opening line's chain and `git status`. Citing `cd wt`, `python3 …` and `git status` reads as run for a behaviour check, and `git status` does for the builder too.

One test expectation I wrote was wrong and I corrected it. With `heredoc && python3 x` and exit 1, `python3`'s exit isn't told, because it may never have run. That is the existing rule, so the expected value is None, not 1.

**Runs:**
- Before the fix, both heredoc tests failed for the expected reason: the call stayed whole.
- `tests/test_evidence_record.py`: 64 passed.
- `test_modules.py`, `test_factory_agent.py`, `test_land.py` and `test_round_tests.py`: 564 passed.
- `ruff check` and `ruff format --check` are clean on both changed files.

Nothing is left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
$ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory_agent.py tests/test_land.py tests/test_round_tests.py
