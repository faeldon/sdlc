---
id: 611
slug: untold-pipes-never-pass
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 611 — An untold piped run never passes a red producer, and command-run's capture edges close · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-26-38, 2026-12-26-39, 2026-12-26-40, 2026-12-26-41

R1. The latest call that ran a citation judges it, whether or not that call tells the citation's exit (`_expected_run()`). Within that one call, a place whose exit is told still wins over one whose isn't, and a `! ` citation's two forms (`_named()`) are read as they are today. Two cases follow:
- `pytest -q` (exit 0) followed by `pytest -q 2>&1 | tail -5` (exit 0, no stage exits) is refused in the piped words (`CITED_PART_RUN` … "weren't recorded: run it unpiped").
- `X` (exit 0) followed by `cd wt; X || true` is refused in the part-run words.

`factory.mend_causes()` gives `part-run` for both. `test_a_later_untold_run_is_the_one_judged` (tests/test_evidence_record.py) fails on today's code, which passes both cases on the earlier green run. `test_the_latest_run_wins_whole_or_part` has three assertions that pinned the old rule: a green run then an untold pipe passing, and a red run then an untold pipe or a masked run refused as "exited 2". Each is replaced by the refusal the new rule gives. The red cases stay refused, in the new words.

R2. No citation whose latest run tells a green exit starts failing. Each of these still passes after an earlier red or untold run of the same command: a later whole run, a later told part (`fix && X`, exit 0), and a later pipe whose stage exits tell a green producer (`[0, 0]`). `test_a_later_told_green_still_clears_an_earlier_run` fails if the judge reads past the latest call.

R3. A citation that is part of its call and spans a `|` before the call's final pipeline (`_final_start()`) is untold when no `set -o pipefail` is on for that pipe (`_piped()`). Its run is marked piped, so it is refused in the piped words, never judged by its last stage's exit, whether or not the call has stage exits. Two examples are refused:
- `pytest -q | tail -5`, cited from `pytest -q | tail -5 && ruff check . | tail -1` (exit 0, with stage exits `0 0` or with none).
- `ruff check . | tail -3 && pytest -q`, cited from `cd x; ruff check . | tail -3 && pytest -q && ls`. Its assertion in `test_a_row_is_told_only_when_each_of_its_commands_is` flips from passing to refused.

Three readings stay as they are and still pass:
- the same rows after a leading `set -o pipefail;`;
- a citation that is the whole call (550 R7's rule);
- a row that ends in the final pipeline, judged by its stage exits where they apply (607 R7) and as 607 R8 reads it where none were recorded.

`test_a_pipe_before_the_final_one_is_never_judged_by_its_last_stage` fails on today's code.

R4. `cmd_command_run()` calls `tool_command()` only once `staged_script()` has added a capture. So a Bash call whose eval word `shlex` can't split runs exactly as handed, with its output and exit passing through and no stage line written. An example is an ANSI-C `$'…'` word holding `\'` that the shell itself runs fine. `test_a_word_shlex_cant_split_runs_as_handed` (tests/test_machine.py, in bash and zsh) fails on today's code, which raises `ValueError` before the command runs.

R5. Every Bash call `command-run` runs with a capture leaves exactly one line in the session's stage file. The line holds the call's stage exits when its capture ran. Otherwise it holds the key alone (`_note_unstaged()`), in these cases:
- errexit or an `exit` stopped the call before its capture;
- its shell can't parse it (as today);
- it never ran: `COMMAND_BUSY_EXIT` past `COMMAND_WAIT`, or an `OSError`.

The mechanism:
- The capture appends to a scratch file of the run's own beside the stage file, which `command-run` creates empty before the run.
- After the run, `command-run` appends the scratch file's line to the stage file when it is one readable line of the call's key, and the key alone otherwise.
- `command-run` removes the scratch file on every way out, and `_claude()` removes any scratch file left beside its stage file when it removes the stage file.

Three tests check it:
- `test_every_captured_run_leaves_one_stage_line` (tests/test_machine.py, bash and zsh) runs `set -e; echo a | false`, `echo a | cat; exit 3` and a run refused as busy. It fails on today's code, which writes no line for any of them.
- `test_no_stage_file_is_left_after_a_session` also finds no scratch file.
- `test_a_staged_command_behaves_as_it_would` passes unchanged.

R6. `staged_calls()` pairs each key's lines with its runs by position:
- A key's runs are its calls that reached `command-run`, in the stream's order. That excludes calls refused by the harness (`_refused()`) or by a hook (`_hook_refused()`).
- A key's lines are every line of the stage file led by that key, in the file's order: a readable line, a key alone, or a line cut short.
- When every run has an exit and there are as many lines as runs, the k-th run takes the k-th line's exits, but only when that line reads and agrees with the run's exit (`_agrees()`).
- Otherwise none of the key's calls take any line. A run never takes a line past its own.

`test_a_run_with_no_stage_line_never_takes_the_next` builds this case: a run that errexit stopped (exit 1, its key alone), then a run whose line is `1 0` (exit 0). Today the first run takes that line, and the later run's whole-pipe citation passes on a red producer, so the test fails on today's code. With the change, the first run takes no line, the second takes `[1, 0]`, and the second's citation is refused as exited 1. One existing case changes: in `test_stage_lines_go_to_the_calls_they_belong_to`, the case of two runs and one line (`later`) gives neither run stages. `command-run` no longer writes a file with fewer lines than runs.

R7. A call a `PreToolUse` hook refused is not counted among its key's runs, so the rerun after it takes its own line. Take a hook-refused `uv run pytest -q 2>&1 | tail -5`, then the same command with exit 0 and line `1 0`. The rerun gets `[1, 0]`, and a citation of `uv run pytest -q` is refused as exited 1. `test_a_hook_refused_call_leaves_its_reruns_line` fails on today's code, which gives the rerun no stages and refuses its citation as a part-run.

R8. `READING_RE` keeps the capture off in two cases:
- `set` with any option word, up to the end of its command, that turns `verbose` on or off: a `-` or `+` cluster holding `v`, or `-o verbose` / `+o verbose`;
- `shopt` naming `verbose`.

So `set -e -v`, `set -x -v`, `set -euo pipefail -o verbose`, `shopt -o -s verbose` and `shopt -so verbose` each get no capture. `set -euo pipefail; a | b`, `set -e -x; a | b`, `git reset -v | cat`, `grep -v x f | wc -l` and `pytest -k alias_x | tail -5` keep theirs. `test_alias_or_set_v_keeps_a_capture_off` gains both lists, and fails on today's code for the first.

R9. The docstrings say the new rules, and none still says the old ones. That covers `evidence.py`'s module docstring (reading 1 and *A pipe's stage exits*), `_expected_run()`, `staged_calls()` and `cmd_command_run()`. The `checks.md` section *The judge's docstrings say the new rules* runs `! grep -n "never outranks one that tells" plugins/factory/scripts/evidence.py && ! grep -n "first unused line" plugins/factory/scripts/evidence.py && ! grep -n "left for a later call" plugins/factory/scripts/evidence.py`.

## Design

The change has five pieces. All are in `plugins/factory/scripts/evidence.py`, except the writer, which is in `factory.py`'s `cmd_command_run()`. No new record field, constant or mend cause is added.

**Which run judges (R1, R2).** `_expected_run()` walks `calls` from the latest, as it does now. For each call it tries every form `_named()` gives. A form whose run is the whole call, or whose exit is told, returns at once, as today. What changes is the case where the call holds the citation only untold. Today the walk goes on to earlier calls and keeps that run as a fallback. With the change, the walk stops at that call and returns its untold run. `_run_in()` is unchanged, so within one call the latest told place still wins over an untold one.

`_wrong()` already says the right words for an untold run:
- the piped refusal (`CITED_PART_RUN` … "run it unpiped") when `_run_in()` marked the run piped;
- the part-run words ("run it on its own, or join it with `&&`") otherwise;
- `CITED_NO_EXIT` or `CITED_HOOK_REFUSED` when the latest call has no exit.

`_found()`'s three readings, `_inside_run()` and the harness-refused fallback (`refused`) are untouched. Each reading still calls `_expected_run()`, and each now gets the latest-call rule.

**A pipe before the final one (R3).** `_run_in()`'s row loop already leaves a row's piped earlier stages out of `row`, trusting either the stage exits (for the final pipeline) or the pipe's last stage. That trust stops at the final pipeline. For a row ending at `last` and starting at `start`, the loop computes whether any `j` in `range(start, last)` has a `|` after it, sits before `_final_start(parts)`, and is `_piped(parts, j)` (no pipefail). If so, the row's exit is untold and the run is marked piped: `(call, False, None, True, flip)`. The capture records only the final pipeline (607 R1), so stage exits never tell a pipe before it. In practice such a citation is always refused, with "weren't recorded" or "don't tell for it" chosen as today by whether the call has stages. A citation that is the whole call returns before the row loop and keeps the call's exit. Changing that is 550 R7's rule, outside this intent.

**One line per captured run (R4, R5).** `cmd_command_run()` decides as follows:
1. It builds `staged = staged_script(command, shell, scratch)`, where `scratch` is a fresh path beside `stages`: the stage file's name plus a run suffix from `uuid4().hex`, in the git common dir.
2. Only when `staged != command` does it read `told = tool_command(command)`. `staged_script()` has already parsed the script by then, so the call can't raise (R4).
3. If `_shell_parses(shell, told)` is false, it appends the key alone, as today.
4. Otherwise it creates `scratch` empty (zsh's `NO_CLOBBER` refuses `>>` to a missing file, the reason the stage file is made empty first) and runs `staged`.
5. A `finally` around the run, which covers the busy and `OSError` returns too, reads `scratch`. When the scratch holds exactly one `STAGE_LINE_RE` line of `told`'s key, `command-run` appends that line to `stages`; otherwise it appends `told`'s key alone. Then it unlinks `scratch`.
6. If creating `scratch` fails, the command runs as handed and its key alone is appended: the agent's command always runs.

`staged_script()`'s capture text is unchanged apart from the path it appends to, so 607 R2 ("behaves as it would") holds. The stage file is now written only by `command-run`'s own Python, with `newline="\n"` and `encoding="utf-8"`. When `_claude()` removes its stage file, it also removes any `<stage file name>.*` left beside it, since a `command-run` killed by a signal never reaches its `finally`.

**Pairing by position (R6, R7).** `staged_calls()` drops its "first unused line that agrees" search:
1. For each key it lists `runs`: the indexes of calls with that key that are neither `_refused()` nor `_hook_refused()`.
2. It lists `own`: every line of the text whose first word is the key, in order, each parsed as `STAGE_LINE_RE` or left as unreadable.
3. If every run has an exit and `len(own) == len(runs)`, run k gets `own[k]`'s exits when they are readable and agree with its exit. Otherwise every call of the key gets `stages: None`.

Calls left out of `runs` get `None`. This keeps every protection 607 F1 and F11 added: a sub-agent's extra line, a background run with no exit, and a key alone or a cut-short line all still give no stages. It also adds the one protection those lacked, since a run's slot can no longer be skipped.

The pairing assumes the stage file's order (the order runs ended) is the stream's order (the order calls started). That holds for calls made one after another. Two identical commands sent in parallel could end out of order. `_agrees()` refuses a pairing whose exits disagree, and any pairing left is still that command's own run. This residual is the same as today's.

**Verbose (R8).** `READING_RE` becomes `(?<![\w.-])(?:alias\b|set\b[^;&|\n]*?\s(?:[-+][a-zA-Z]*v|[-+][a-zA-Z]*o\s+verbose\b)|shopt\b[^;&|\n]*\bverbose\b)`, or its equivalent. The span stops at a separator, so a `-v` in a later command (`set -e && grep -v x f | wc -l`) is not read as `set`'s. A wrong match only skips a capture, which is the safe direction: the pipe is then judged with no stage exits.

**Edge cases the requirements name.** A hook-refused latest call holding the citation as a part is refused as `CITED_HOOK_REFUSED` "as part of" (R1). A latest call with no exit is `CITED_NO_EXIT` (R1). A `! ` citation whose latest run is an untold pipe is refused, never passed on an earlier non-zero (R1). A row under pipefail keeps today's reading (R3). A busy-refused run leaves its key alone (R5). A cut-short scratch line becomes the key alone (R5).

**Boundaries.** The change always lets the agent's command run, never refuses a citation whose latest run tells a green exit, and keeps every refusal in `evidence.py`'s existing constants. It changes neither the record's format nor the whole-call rule (550 R7, 607 R8). It never adds a capture for a pipeline other than the final one, and never edits a record already written. It asks first, in the questions below, before widening R1 beyond what the intent's Outcome names.

## Contracts touched

- **A record is a verdict only while the ledger vouches for it, and is never rewritten** (AGENTS.md, *The factory*). Records are written and vouched as before, and the `Stages:` line is unchanged. A record already judged keeps its verdict. When `verdicts` next reads a record of a change still in flight, it applies the new rules, which can only refuse more, never pass more.
- **The refusals' words live once in `evidence.py` and `mend_causes()` reads them back (290)** (intent constraint). Each new refusal is an existing `_wrong()` branch, so it carries `CITED_PART_RUN`, `CITED_NO_EXIT` or `CITED_HOOK_REFUSED`, and `MEND_MARKERS` maps it as before. R1 and R3 pin the `part-run` cause.
- **`command-run` never stops an agent's command** (intent constraint; `cmd_command_run()`'s docstring). R4 removes the one raise. A scratch file that can't be made, read or removed is suppressed (`OSError`), and the command runs as handed.
- **`evidence.py` runs no process and its readers stay pure** (its docstring, *The line with `factory.py`*). Every edit to it is to pure functions. The file work is in `factory.py`.
- **State written with no WAIT** (AGENTS.md, *Updates*). The scratch file is the same kind of state as the stage file and the command log: per session, in the git common dir, no artifact, never committed, and removed when the run or the session ends. It needs no entry beside the five listed writes, as the stage file has none.
- **The scripts run on Windows** (AGENTS.md invariants). Each new text write passes `encoding="utf-8"` and `newline="\n"`, and no platform module is imported. The new pure tests in `tests/test_evidence_record.py` are marked `portable`, like their neighbours. The shell tests in `tests/test_machine.py` are not.
- **A doc's claim the change made false** (REVIEW.md). `agents/builder.md` (line 347) and `agents/resolver.md` (line 75) still hold: pipe stage exits count only for the last pipeline, and elsewhere the check refuses saying they don't tell. The factory README's *Per-command slots* still holds. The docstrings that did change are R9.
- **A reader of what an agent writes, built for one shape** (REVIEW.md). R1 and R3 are tested on whole, `;`, `&&`, `||`, pipefail and `! ` shapes. R6 and R7 are tested on every kind of call the stream holds: harness-refused, hook-refused, background, no exit, key alone, cut short, a sub-agent's extra line, and errexit-stopped.

None of these needs to change.

## Alternatives rejected

- **Only a later piped untold run stops the walk** (the Outcome's narrow reading). This was rejected because `cd wt; X || true`, `X; echo done` and a red `X && Y` hide a red `X` exactly as a pipe does, so the narrow rule closes one door of the same room. The cost of the wider rule is a mend where a builder reran a green command in a masked shape. It is the first question below.
- **Fall back to an earlier told run when nothing changed in between** (the intent's open question 1). The record can't say. `session_calls()` reads shell calls alone, so an `Edit` or `Write` tool's change is in no record, and even a shell edit can't be told from a read.
- **A mend cause of its own for a pipe before the final one** (open question 2). A new cause needs `run_records.MEND_CAUSE_NAMES` and the retrospective's counts to learn it. The piped words already tell the agent what to do in one try, so `part-run` is accurate.
- **Capture every pipeline's stage exits, so a pipe before the final one could be told.** That would put capture text between the agent's commands, not after its last line, which risks 607 R2's "behaves as it would" for every chain. A pipe before the final one is rare, and running it unpiped is a one-line mend.
- **Give each run an id the stage line carries** (exact pairing). `command-run` is never told the call's `tool_use` id, so the reader would have nothing to match the id against. A scratch file per run gives one line per run without it.
- **Write a key-alone "begin" line before each run and the exits after.** Two lines per run make pairing ambiguous for identical commands that overlap, and the reader would need two line kinds. The scratch file keeps one line per run and one line kind.
- **Keep "first unused line that agrees" and only count key-alone lines** (the smallest edit to the reader). The errexit run writes no line at all, so the reader alone can't know its slot. The writer has to change, and once every run leaves a line, the search is the remaining hole: the subtraction is taken.
- **Remove the capture** (the subtraction the intent weighs). The capture is what lets a piped run count at all. Without it, every piped citation goes back to "run it unpiped".
- **Refuse a whole-pipe citation that has no stage exits** (607 R8), and **judge a whole-call citation by its pipes** (550 R7). Both rules close the same family of holes, but each overturns a decision those changes made on purpose and would refuse every whole-pipe citation in a fallback session. They are outside this intent and named in the questions.

## Verification

- `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_machine.py -n auto --dist worksteal`: every test passes. Following the bug-fix rule, the tests named in R1 and R3 to R8 are committed first and fail on the base branch: R1's and R3's pass a red producer, R4's raises `ValueError`, R5's finds no line, R6's and R7's show the wrong stages, and R8's gets a capture.
- `uv run --group dev pytest -q -m portable`: passes, the new pure evidence tests included.
- The `checks.md` section *The judge's docstrings say the new rules* exits 0, run by `/sdlc:ship` or the landing's `factory.py accept`.
- `./check.sh`: exits 0, with ruff and the format check clean, pytest all passed with none collected-zero, and `claude plugin validate --strict` ok.
- The person's, optional and unpaid beyond normal use: over the next few factory runs, compare `runs/mend-causes` for `part-run` against before. A rise would say whether a builder needs a sentence about the latest run deciding (second question below).

