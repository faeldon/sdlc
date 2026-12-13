I built change 352. A citation that is one command of a call holding a heredoc now counts as run. Tests in four files pass (see below), but I didn't run the full gate; the round's gate will.

**What changed** (Tier 1; it touches `evidence.py`, its tests and the module pin list, so there's no `plan.md`):
- **`plugins/factory/scripts/evidence.py`:** `command_parts()` now splits around a heredoc instead of keeping the whole call. At an unquoted `<<WORD` or `<<-WORD` (word quoted or not), it carries the body through to the closing line and keeps it in the part that opened it. The next part starts after that line. A new helper, `_heredoc_end()`, finds that closing line: exactly the delimiter, with leading tabs stripped for `<<-`. Several heredocs on one line close in order.
- **What still keeps a call whole:**
  - a heredoc that never closes, including a delimiter line with more text on it (the shell wouldn't close on it either);
  - a split later on the heredoc's own line, such as `cat <<EOF && ls`;
  - a `<<<` here-string, a `<<\EOF` the pattern doesn't read, and a newline between `<<` and its word;
  - everything that kept a call whole before.

  The docstring's *Parts of a call* and `command_parts()`'s own docstring now say this.
- **The exit rule is unchanged.** In 344's and 348's shape, `cat > x <<'EOF' … EOF` then `python3 x`, a behaviour check now reads both citations as run. For the builder and resolver, `python3 x` still counts only on its own exit, and the heredoc part before it is still refused with "doesn't tell". So the call's exit never vouches for the heredoc.
- **Open question in the intent:** I built the proposed answer. A body line never matches a citation on its own; only the whole heredoc command, body included, does.

**Tests added** in `tests/test_evidence_record.py`:
- **`test_a_call_splits_around_a_heredoc`** checks the splitting itself:
  - a heredoc followed by a line that runs it;
  - a heredoc inside an `&&` chain;
  - a `<<-` with a quoted delimiter, and two heredocs on one line;
  - unclosed and indented-delimiter heredocs, a split after the heredoc, `<<<` and `<<\EOF`, which all stay whole.
- **`test_a_cited_heredoc_and_the_line_after_it_count_as_run`** checks judging:
  - the 344/348 reply reads clean for a behaviour check;
  - the builder's exit rule holds, both when the call exits 0 and 1;
  - a delimiter line with more text on it keeps the call whole;
  - a heredoc after `cd wt` followed by an `&&` run: both commands of that run count as run;
  - a body line, or a command never run, is still refused as never ran.

Both failed before the fix, for the expected reason: each citation was refused as never ran. I also added `_heredoc_end` to `EVIDENCE_NAMES` in `tests/test_modules.py`.

**Runs:**
- `tests/test_evidence_record.py`: 64 passed.
- The module pin and evidence selection (`-k "evidence or heredoc or named_code"` over `test_modules.py` and `test_evidence_record.py`): 83 passed.
- `test_factory_agent.py`, `test_land.py` and `test_round_tests.py`: 421 passed.
- `ruff check` and `ruff format --check` are clean on the three changed files.

Nothing is left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -15
$ uv run --group dev pytest -q tests/test_modules.py tests/test_evidence_record.py -k "evidence or heredoc or named_code"
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
$ uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_land.py tests/test_round_tests.py
