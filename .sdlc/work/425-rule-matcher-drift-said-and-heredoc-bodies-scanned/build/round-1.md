I've built the change and left it uncommitted. The tests I ran by name pass, and so do the guard, machine, gate-queue, modules, board, skills and Windows test files in full; I left the full gate to the factory.

**Before you land it:** one call goes against a literal reading of the intent's constraint (decision D below). Read it before you approve.

**Plan.** Tier 1, but it touches more than a couple of files, so I wrote `plan.md`. After the build I changed one function name in it (`_shell_heredoc()`) and added a line saying the build skill now shows `start`'s warnings.

**Slice 1, the guard (`scripts/guard.py`).**
- Each heredoc or here-string body the scanner records now says whether it is a heredoc.
- `_shell_heredoc()` (new) handles a quoted heredoc (`<<'EOF'`, `<<"EOF"`, `<<-'EOF'`) fed to a shell. It scans the body whole, as before. If the whole body won't parse (an apostrophe in prose), it joins backslash-newlines and scans each line as commands. A line that still won't parse is matched on its text, which can only refuse more.
- The rest of the call is still scanned properly instead of falling back to the coarse `RUN_RE` match.
- Unquoted heredocs, heredocs fed to a program that isn't a shell, and bodies that parse whole are read as before. The module docstring says so.

**Slice 2, the factory (`plugins/factory/scripts/factory.py`).**
- `RULES_MATCH_CONFIRMED = (2, 1, 346)` records the newest `claude` a person rechecked.
- `rules_note()` and `seen_note()` are pure. `rules_note()` gives one line when a version is newer than that.
- When `command_slots()` turns per-command holds on, it records the version it already read in `sdlc-factory-claude-seen.json` in the git common dir. That makes no extra `claude` call.
- `_claude()` puts the line in `agent`'s `note`, joined in one line with the audit's note when both apply. `start` adds it to `warnings` from the recorded version.
- `rules_fall_back()` and `RULES_MATCH_FROM` are untouched, so the holds behave as before and nothing new is refused.

**Slice 3, status.**
- `scripts/factory_records.py` gets copies of the two constants and the two functions. They are pinned in `tests/test_modules.py`, the functions source-for-source.
- `machine_use()` gains `rules`. `status` prints it as a `⚠` line under `■ Machine`, with a bare `■ Machine` heading when nothing is held.

**Docs.** The factory README's *Per-command slots* now says what the note means and gives the recheck recipe as a person's step. The build skill now passes `agent`'s `note` on once and shows each of `start`'s `warnings`.

**Tests added:**
- `tests/test_guard.py`:
  - `test_a_quoted_shell_heredoc_is_read_line_by_line` (8 cases: `sudo`, `env`, a path, `<<"EOF"`, `<<-'EOF'`, backslash-newline, run on the unparsed line) shows a wrapped run in such a body is refused.
  - `test_an_apostrophe_in_a_shell_heredoc_no_longer_reads_the_call_coarsely` shows the rest of the call is scanned properly.
  - `test_other_heredocs_are_read_as_before` (4 cases) shows the other heredoc forms are unchanged.
- `tests/test_machine.py`:
  - `test_a_claude_newer_than_the_confirmed_one_is_said` covers older, equal and newer versions, plus versions that won't read.
  - `test_the_confirmed_version_is_the_captures` pins the confirmed version to the recorded capture.
  - `test_per_command_holds_record_the_claude_they_ran_under` shows the version is recorded only when holds go per command.
  - `test_start_says_a_newer_claude_once` covers `start`.
  - `test_agent_says_a_newer_claude_in_its_note` covers `agent`'s note, with and without the audit's.
- `tests/test_gate_queue.py::test_status_names_a_newer_claude_beside_the_machine` covers `status`, with and without holds.
- `tests/test_modules.py::test_the_machine_records_names_stay_pinned` now pins the new copies.

**Runs:**
- The guard tests failed first, 9 of 13, because the call fell to `RUN_RE`, which doesn't see past `sudo`. The machine tests failed first because `RULES_MATCH_CONFIRMED` didn't exist, and the status and pin tests failed on the missing `rules` field and `rules_note` copy.
- Then 138 passed for the guard file plus the new tests by name.
- 1983 passed and 68 skipped across the seven test files above.
- `ruff check` and `ruff format --check` are clean.

Nothing is left in `notes.md`.

- DECISION: [default] A call that falls back for a quoted shell heredoc is no longer also matched with `RUN_RE` across the whole call. Going ahead unless told otherwise.
  - OPTION: scan the rest of the call properly — this is what "an apostrophe no longer forces the coarse fallback" asks for. The only thing that stops being refused is a run-shaped mention inside quotes or a comment, such as `-m "a; sdlc.py new x"`, which the guard already treats as no run.
  - OPTION: also add `RUN_RE`'s matches over the whole call — never allows anything refused today, matching the constraint literally, but keeps refusing those mentions, so the apostrophe still makes the call read coarsely.
  - WHY: the intent's Outcome asks for the coarse fallback to end. The constraint's "never allows what it refuses today" reads as being about runs, and every run is still refused.
- DECISION: [default] Say the newer-`claude` line on every `start` and `agent` output while it holds, rather than once per version ever. Going ahead unless told otherwise.
  - OPTION: every output — one line, nothing to store, and you can't miss it; it repeats once per session in a run.
  - OPTION: once per version — quieter, but needs a "said" record, and a missed line is never repeated.
  - WHY: the intent's "once, in one line" reads as once per output, and `status` already repeats it.
- PERSON: Recheck Bash rule matching on a `claude` newer than 2.1.346 when the note appears, using the recipe in the factory README's *Per-command slots*; the maintainer.

## Evidence

```
$ uv run --group dev pytest -q tests/test_guard.py tests/test_machine.py::test_the_confirmed_version_is_the_captures tests/test_machine.py::test_a_claude_newer_than_the_confirmed_one_is_said tests/test_machine.py::test_per_command_holds_record_the_claude_they_ran_under tests/test_machine.py::test_start_says_a_newer_claude_once tests/test_machine.py::test_agent_says_a_newer_claude_in_its_note tests/test_gate_queue.py::test_status_names_a_newer_claude_beside_the_machine tests/test_modules.py::test_the_machine_records_names_stay_pinned
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_guard.py tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py tests/test_board.py tests/test_skills.py tests/test_windows.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
