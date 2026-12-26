---
id: 607
slug: piped-runs-count-as-evidence
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 607 — A builder's piped test runs count as evidence, so its report needs no mend · plan

> Written by the builder after reading `evidence.py`, `factory.py`'s `command-run` path
> (`_claude()`, `command_prefix()`, `tool_command()`, `cmd_command_run()`, `_agent_shell()`) and
> their tests, and after trying the capture by hand in `/bin/bash` (3.2) and `/bin/zsh`.

## Files to change

- `plugins/factory/scripts/evidence.py`: `stage_key()` and `staged_calls()` (new, pure, R5);
  the shell text of the capture stays in `factory.py`, which runs it. `evidence_run_text()` writes
  `Stages:`, `read_evidence_record()` reads it (R6). `_final_stages()` (new) decides when a
  call's stages apply (R7); `_run_in()` uses them for a whole call, a whole pipe and a row ending
  in the final pipeline. `_wrong()`'s piped words (R9). The docstring's *A part's exit* (R11).
- `plugins/factory/scripts/factory.py`: `COMMAND_STAGES` (new name, beside `COMMAND_LOG`);
  `_tool_parts()` (new) parses the Bash tool's script once, and `tool_command()` reads it;
  `staged_script()` (new) rebuilds the script with the capture in the eval's word (R1);
  `cmd_command_run()` takes `stages`, decides everything from the script as handed (R3) and hands
  `_agent_shell()` the rebuilt one on the held and slot-free paths; `cli_command_run()` takes
  `--stages`; `command_prefix()` names it; `_claude()` creates, reads and removes the stage file
  (R4) and attaches the stages to `calls`.
- `plugins/factory/agents/builder.md`, `plugins/factory/agents/resolver.md`: 582's line reworded
  (R10).
- `plugins/factory/README.md` (*Shown, not said*, *Per-command slots*) and `docs/FEATURES.md`
  (`command-run`) (R11).
- `tests/test_machine.py`: R1, R2, R3, R4 tests.
- `tests/test_evidence_record.py`: R5, R6, R7, R8, R9, R12 tests; 263's refusal words updated.
- `tests/test_modules.py`: `EVIDENCE_NAMES` gains the new names.
- `.sdlc/work/607-piped-runs-count-as-evidence/checks.md` (new): R10's and R11's sections.

Reused, not re-derived: `evidence.command_parts()`/`_split()` for what the capture may follow and
for the judge; `_part_exit()` for a row's earlier commands; `tool_command()`'s parse for the
rebuild; `_agent_shell()` for which shell runs it; `redacted_calls()` already spreads a call, so
`stages` survives redaction.

## The capture, as tried

The eval's word becomes `<command>;{ __sdlc_stages=("$?" "${PIPESTATUS[@]}"); { \builtin printf
%s KEY; \builtin printf ' %s' "${__sdlc_stages[@]:1}"; \builtin printf '\n'; } >> FILE || :;
(\builtin exit "${__sdlc_stages[@]:0:1}"); } 2>/dev/null` (`pipestatus` under zsh; ` {` after a
command that already ends in `;`). `$?` and the stage exits are read in one array assignment;
`${…[@]:1}` slices the same way in bash and zsh, whatever `KSH_ARRAYS` or `IFS` say.

**Departure from the spec's "on a new line".** Tried by hand, a newline added inside the `eval`
moves the outer script's line number in both shells: zsh's `set -x` trace of the `pwd -P` after
the eval reads `+zsh:2>` instead of `+zsh:1>`, and bash's `$LINENO` in a `PS4` shifts the same
way. That is a byte of stderr R2 forbids. So the capture is joined with `;` on the command's last
line, and is written only where the evidence split reads the joined text as the command's own
parts plus one more after `;` (`_split(command + ";:")`): a command ending in a comment, a
heredoc's closing line or a backslash gets no capture, and its citation is refused as today. Also
skipped: a command holding a compound word (R7's list, which the judge would never use stages
for, and whose incomplete forms would change a syntax error's words) or `trap` in any case (zsh's
`TRAPZERR` too). Raised as a `[default]` decision in the report.

**A line that disagrees.** `staged_calls()` gives a call the first unused line of its key; a
line whose exits don't agree with that call's exit gives it none and stays unused, so the next
run of the same command can still take it (a run whose capture `set -e` stopped leaves no line,
and the next run's line would otherwise be lost to it). Only an agreeing line is ever used.

**Where the shell is named.** `_agent_shell_path()` (new) holds what `_agent_shell()` chose
inline, so `command-run` can tell bash from zsh for the capture without building an argv.

## Work order

1. **Key and matcher (R5).** `stage_key()`, `staged_calls()`; unit tests first. Stands alone.
2. **The record (R6).** `Stages:` written and read; round trip, today's bytes without stages,
   fixtures read with none.
3. **The judge (R7, R8, R9).** `_final_stages()` and `_run_in()`'s use of it; the refusal's words.
   Tests drive calls with `stages` straight through `_judged()`.
4. **The capture (R1, R2, R3).** `_tool_parts()`, `staged_script()`, `cmd_command_run(…, stages)`,
   `--stages`. Tests through `cmd_command_run()` in bash and zsh.
5. **The session (R4).** `_claude()` makes, reads and removes the stage file; `command_prefix()`
   names it; stand-in sessions that succeed, fail and time out leave none.
6. **The whole path (R12).** One test from a real red producer through the record to the judge.
7. **Prompts and docs (R10, R11)** and `checks.md`; the docs' lists checked (`git grep`).

## Tests

- R1: `tests/test_machine.py::test_a_piped_call_records_its_stage_exits` (`sh -c 'exit 3' | cat`
  writes `KEY 3 0`, since `(exit 3)` is a subshell the split keeps whole; a slot-free piped read
  writes its line) and `::test_no_stage_line_for_a_shape_it_cant_read` (each excluded shape).
- R2: `tests/test_machine.py::test_a_staged_command_behaves_as_it_would` over the spec's list,
  bash and zsh.
- R3: `tests/test_machine.py::test_what_command_run_decides_reads_the_script_as_handed`.
- R4: `tests/test_machine.py::test_a_session_is_given_its_command_wrapper_as_its_shell_prefix`
  (extended: `--stages` named, in the common dir) and
  `::test_no_stage_file_is_left_after_a_session` (succeeds, fails, times out); the existing
  `test_a_failed_session_still_removes_its_log_and_wrapper` globs `sdlc-factory-command-*`.
- R5: `tests/test_evidence_record.py::test_stage_lines_go_to_the_calls_they_belong_to`.
- R6: `::test_a_calls_stages_round_trip_through_the_record`.
- R7: `::test_a_recorded_stage_exit_judges_its_citation`,
  `::test_stage_exits_dont_apply_where_the_pipe_may_not_have_run_last`.
- R8: `::test_with_no_stages_a_pipe_judges_as_before` and every existing test unchanged.
- R9: `::test_a_piped_part_says_how_to_cite_it` (words updated), `mend_causes()` still `part-run`.
- R10, R11: `checks.md` sections; `test_the_evidence_docstring_holds_the_rules`,
  `test_the_docs_point_to_the_evidence_module`.
- R12: `::test_a_red_producer_behind_a_green_tail_is_refused_end_to_end`.
- R13: the gate.

## Rollback

`git revert` undoes all of it. Not covered: records written while it was in, which hold
`Stages:` lines; a reverted reader skips an unknown top-level line (`field = None`), so they judge
as records with no stages did. A stage file left by a killed `factory.py`
(`sdlc-factory-command-stages-*.txt` in the git common dir) is inert; remove it by hand.
