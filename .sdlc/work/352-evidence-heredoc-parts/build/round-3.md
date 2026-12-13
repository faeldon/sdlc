Round 3 fixes the backslash case: a heredoc call like the one the approver found no longer counts `echo BODY-LINE` as a command that ran. The call now stays whole. The two heredoc tests pass, and so do the evidence and module tests (207 passed). Tier 1, so there's no `plan.md`, and the approach didn't change.

**What changed**
- In `plugins/factory/scripts/evidence.py`, `pending` now carries `(delimiter, tabs stripped, quoted)`, with quoted read from the pattern's quote group.
- `_heredoc_end()` returns `None` when the delimiter is unquoted and a body line (any line but the closing one) ends in an odd number of backslashes. `command_parts()` then keeps the call whole, as the decision asked: keep it whole rather than teach the reader more of bash. The docstrings of both functions say so.
- Before writing the test I checked the shapes in real bash:
  - the unquoted `foo \` line joins its `EOF` line, and bash prints `echo BODY-LINE` as text;
  - a quoted `<<'EOF'` heredoc closes and runs the next line;
  - an even run of backslashes (`foo \\`) closes and runs the next line.

**Tests added** (in `test_a_call_splits_around_a_heredoc`)
- Three new stays-whole cases:
  - `cat <<EOF` / `foo \` / `EOF` / `echo BODY-LINE` / `EOF`
  - the same without the second `EOF`
  - the same join in the second of two heredocs on one line (`cat <<A <<B`)
- Two cases that must still split:
  - a quoted `<<'EOF'` heredoc whose body line ends in `\`, since its backslashes are text;
  - an unquoted heredoc whose body line ends in `\\`, since an escaped backslash joins nothing.
- Before the fix the test failed for the expected reason: `echo BODY-LINE` came out as a part of its own.

**Rework items**
- The backslash-continuation item is fixed, and its line in `notes.md` is ticked. The seed it would have become can be dropped.
- The `#`-comment bug is pre-existing and out of this change's scope. It stays as the bug the decision filed, and its line in `notes.md` is still open.

**Full gate:** I ran `factory.py check 352`, which runs `./check.sh`. It outlived the tool's 600s timeout and was moved to the background. It finished with exit 0, but a background run has no exit the evidence check can read, so it isn't cited below. The script's own gate for this round has the result.

**Requirements a person must check:** none.

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
$ uv run --group dev pytest -q tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run
