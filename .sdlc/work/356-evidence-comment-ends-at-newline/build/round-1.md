A `#` comment now ends at the end of its line, so the commands on the lines after it count as separate parts of the call. The new and changed tests pass (212 tests across `tests/test_evidence_record.py` and `tests/test_modules.py`), and ruff check and format are clean. I didn't run the full suite. The work is uncommitted.

This is a Tier 1 change touching two files, so there is no `plan.md`.

**The fix:** in `command_parts()` (`plugins/factory/scripts/evidence.py`), a `#` used to cut off everything after it, to the end of the whole call. Now it only removes the comment's text, up to the newline:
- A comment after a command (`cd wt # go there\n…`) drops just that text. The newline then splits as usual, including when it opens a heredoc.
- A line holding only a comment adds no part. So `# probe\npython3 x` gives the single part `python3 x`.
- What counts as the start of a comment is unchanged (an unquoted `#` at the start of a part or after whitespace). The rule that a part counts only where the call's exit is its own is also unchanged.

I also updated the function's docstring and the module's *Parts of a call* paragraph.

**Tests** (red before the fix for the expected reason, a cited `python3 x.py` reading as never run; green after):
- `test_a_comment_ends_at_its_newline` covers:
  - a comment line before a command, and one at the end of the call
  - a comment after a command, followed by more lines
  - a comment line before a heredoc, and a comment on a heredoc's opening line
  - a `#` inside quotes, inside a word (`a#b`) and inside a heredoc body is not treated as a comment
  - calls that stay whole: a comment-only call, `a; # c\nb`, a `$( )` call and a background `&` call
- `test_a_command_after_a_comment_line_counts_as_run` runs a cited command after a comment line through `evidence_problems()`:
  - it reads as run, for the builder and for the behaviour check
  - when the call exits 1, the builder's exit rule still refuses an earlier part
  - the comment text itself, cited, reads as never run
- `test_a_call_splits_into_its_parts`: one existing assertion changed. `a | b # c | d` now gives `("|", "b")`, not `("|", "b # c | d")`, because a comment's text is no longer part of any command.

**Where this departs from the intent** (recorded in `notes.md`):
- The tests went in `tests/test_evidence_record.py`, not `tests/test_evidence.py` as the intent says. That file tests a different module (`.sdlc/evidence.py`); `command_parts()`'s tests are in `test_evidence_record.py`.
- The intent says a blank line "adds no part", but today a blank line makes the whole call one part. I left that alone. It's the open `- [ ]` follow-up in `notes.md`: agents often leave a blank line between steps, and those calls still read as one part.

- DECISION: [default] Should blank lines keep their current behaviour (a blank line or `a;\nb` keeps the whole call as one part) and go to a follow-up? Going ahead with keeping them unchanged unless told otherwise.
  - OPTION: keep blank lines as they are — matches the Outcome's "what still keeps a call whole stays whole"; a call with a blank line between steps still reads as one part
  - OPTION: a whitespace-only line adds no part, in this change — more calls split; widens the scope past the Approach
  - WHY: the Outcome says to keep whatever keeps a call whole, and the intent only assumed blank lines already split

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
$ uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
