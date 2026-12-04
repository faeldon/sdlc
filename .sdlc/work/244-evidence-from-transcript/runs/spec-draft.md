---
id: 244
slug: evidence-from-transcript
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 244 — Evidence comes from the agent session's transcript, not the agent's own copy of it · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, each checked in the code:
- `cmd_agent()` already runs every factory agent as `claude -p … --output-format stream-json --verbose` (`factory.py`, `argv` in `cmd_agent()`). `_claude()` already reads that stream with `_stream()`. The stream carries the session's own `assistant` `tool_use` blocks (`name: "Bash"`, `input.command`, `input.run_in_background`) and `user` `tool_result` blocks (`tool_use_id`, `content`, `is_error`). Two kept real streams show this: `tests/fixtures/stream-two-replies.jsonl` has a background call and `tests/fixtures/eval-trace-no-git.jsonl` has a failure whose `content` begins `Exit code 72`.
- A failed session files no reply (`_claude()` returns a problem when the stream has no `result` event), so a reply never exists without a readable stream behind it.
- Evidence is read in four places: `run_state.loop_state()` (the builder's report and each `RUNS_THE_CHANGE` reply), `landing.py`'s landing-review loop (`reviews/land-<n>/<role>.md`) and `landing._not_already_made()` (`build/land-<n>.md`). All of them call `factory.read_evidence()`.
- `raised_decisions()` reads every `*.md` under `reviews/round-<R>/`. A record placed there could have a line of its output read as a raised decision. So every new record lives under `build/`, where the round readers already skip `round-<N>.gate.md` by its non-digit stem.

R1. **The evidence mend names its problems.** `prompts/mend.md`'s `evidence` part takes `${problems}`, and `PROMPT_PARTS["mend"]["evidence"]` is `"problems"`. The prompt `_task()` builds for a builder `mend`, a behaviour `mend` and a behaviour `land-mend` holds every problem `verdicts`/`land-verdicts` gives for that role's reply (those starting with the reply's path), joined by `; `, and no other role's problems. `tests/test_evidence_record.py::test_the_evidence_mend_names_each_problem` fails if a problem's text is missing from any of the three prompts. The existing prompt-file check (`_prompt_file()`) fails if the file and the table disagree.

R2. **One reader of a session's Bash calls.** `session_calls(stdout)` in `factory.py` sits beside `_stream()`. It is the only code that reads `tool_use`/`tool_result` entries. It returns each top-level Bash call in order, as `{"command", "exit", "why", "output"}`, or None when no line of the stream parses as an event:
- `is_error: false` gives exit 0.
- `is_error: true` with a first line `Exit code <n>` gives exit `<n>`, and that line is dropped from `output`.
- `is_error: true` with any other content (a refusal, a hook's block, a timeout) gives exit None, with `why` set to its first line.
- `input.run_in_background: true` gives exit None, with `why` saying it ran in the background.
- A call with no result gives exit None, with `why` saying no result came.
- `content` is read both as a string and as a list of text blocks.
- Calls with a non-null `parent_tool_use_id` (a sub-agent's) and every tool but `Bash` are left out.

`tests/test_evidence_record.py::test_session_calls_reads_a_real_stream` (marked `portable`) checks each case against a new fixture, `tests/fixtures/stream-bash-calls.jsonl`. The fixture's entries are copied from real Claude Code transcripts, not written from this spec. Each entry's `message` is kept as recorded, with paths written as the factory's marks.

R3. **The `echo` habit reads true.** Some calls end in `; echo "exit: $?"` (either quote, any spacing, matched by one named regex). Such a call takes its exit from the last `exit: <n>` line of its own output, not from the whole command's 0. It also matches a citation written with or without that suffix. `test_an_echoed_exit_is_the_command_s_own` fails if `false; echo "exit: $?"` reads as exit 0.

R4. **The script writes the evidence record.** After every `agent` run that files a reply for the builder, the resolver or a `RUNS_THE_CHANGE` role, `cmd_agent()` appends one `## Run <k>` section to that reply's record. The section holds the session's id, the task, and each call from `session_calls()`: its command (every line, indented), `Exit: <n>` or `Exit: none (<why>)`, and its output's last `EVIDENCE_TAIL` (20) lines, each cut at `EVIDENCE_WIDTH` (240) characters.

`evidence_record(folder, target)` gives the record's path:
- `build/round-<N>.md` → `build/round-<N>.evidence.md`
- `build/land-<n>.md` → `build/land-<n>.evidence.md`
- `reviews/round-<R>/<role>.md` → `build/round-<R>.<role>.evidence.md`
- `reviews/land-<n>/<role>.md` → `build/land-<n>.<role>.evidence.md`

The text passes through `_own_folder()` and `_placeholders()`, so `forbidden_lines()` names none of its lines. It is vouched with `_vouch()` before it is written, and written with `newline="\n"`. `read_evidence_record(text)` reads back the same calls, including a multi-line command, a backtick, and output holding `## ` and `$ ` lines. These tests fail on any departure: `test_each_run_appends_a_vouched_record`, `test_the_record_round_trips` (portable) and `test_the_record_holds_no_refused_line`.

R5. **A record the script didn't write is never read.** `RECORD_GLOBS` gains `build/*.evidence.md`, so `land` refuses an edited record (`forged_records()`). `evidence_problems()` (R7) treats an unvouched record as missing. `test_an_edited_record_is_not_read` fails if an edited record's exits are believed, or if `forged_records()` doesn't name it.

R6. **A record that can't be written never stops the run.** When `_vouch()` raises or `session_calls()` returns None, the reply is still filed and `agent` exits 0, with an `evidence` field in its output naming why. The reply is then judged by today's rules (R9). `test_a_failed_record_files_the_reply_and_falls_back` fails otherwise.

R7. **One judge of evidence.** `evidence_problems(root, folder, reply, role)` is the only caller of `read_evidence()`. `run_state.loop_state()`, `landing.py`'s landing-review loop and `landing._not_already_made()` call it and nothing else. `test_read_evidence_has_one_caller` checks this from the source and fails if any of the four call sites calls `read_evidence()` directly. When the reply's record exists and is vouched, it judges citations: each `$ <command>` line between the reply's `## Evidence` and the next `## ` heading outside a fence (or the reply's end), deduplicated. Every `exit:` line and every line of copied output in the reply is ignored. It returns one problem per fault, each starting with the reply's path and naming the command:
- no `## Evidence` section;
- a section that cites no command;
- `` `<cmd>`: the session never ran it ``, followed by up to three commands it did run with the same first word;
- `` `<cmd>`: its last run has no exit (<why>) ``;
- for the builder and the resolver only, `` `<cmd>`: its last run exited <n> `` when `<n>` isn't 0.

A behaviour check's non-zero exit is its finding, never a problem. `test_a_typed_exit_never_passes` fails if a builder reply citing `./check.sh` with a typed `exit: 0` passes when the record's last run of `./check.sh` exited 1. `test_a_command_never_run_is_named` and `test_a_behaviour_check_s_red_is_not_a_stop` fail on their cases.

R8. **What counts as a citation.** A citation matches a call only when the two are equal once runs of whitespace are collapsed. Both sides have been through `_own_folder()` and `_placeholders()` already. A prefix never matches, and `./check.sh` doesn't match a run of `./check.sh --fast`. A command's last run is its last matching call across every run section of the record. A green run after a red one passes, and a red run after a green one is a problem. `test_a_citation_matches_whole_commands_and_the_last_run_wins` fails on each case.

R9. **Today's parser is the fallback.** With no record, or an unvouched one, `evidence_problems()` returns exactly `read_evidence(text, where)`, so a reply filed before this change, or one whose record failed, is judged as before. `tests/test_evidence_headings.py` and `tests/test_factory_depth.py`'s evidence tests pass unchanged, and `test_without_a_record_the_old_rules_apply` fails if the two results differ.

R10. **The records confuse no reader.** With every R4 record in a change's `build/`, these all return what they return without the records: `build_round()`, `land_round()`, `raised_decisions()`, the `round-*` readers in `scripts/factory_records.py` (the built round, the board's and status's columns) and `holds()`. `test_evidence_records_are_no_round_report_or_review` fails otherwise.

R11. **One exit rule.** `factory.py`'s `EXIT_RE` and `sdlc.py`'s `EVIDENCE_EXIT_RE` are both `^\s*exit:\s*(-?\d+)(?:\s.*)?$`, and a test in `tests/test_modules.py` pins the two patterns equal. Ship's `findings_evidence()` therefore takes `exit: 2 (hook refusal)` and `  exit: 0`. `test_the_exit_rule_is_one_rule` fails if either copy drifts, and a case in `tests/test_findings.py` fails if the note form is refused.

R12. **The agents cite; they don't transcribe.** `agents/builder.md`, `agents/resolver.md` and `agents/reviewer-behaviour.md` ask for `## Evidence` as one `$ <command>` line per command a claim rests on, written exactly as it was run, with no `exit:` line and no copied output. Each says the script reads the exit and output from the session itself. Each also says to run a cited command unpiped, because the script keeps its tail and a pipe's exit is its last stage's. None tells an agent to append `echo "exit: $?"`. `test_the_evidence_prompts_ask_for_citations` fails if any of the three still holds `echo "exit: $?"` or asks for an `exit: <n>` line.

## Design

**Where the calls come from.** The stream `_claude()` already captures is the session's transcript as it ran: the same `tool_use` and `tool_result` entries Claude Code writes to disk, for exactly this run. A `--resume` streams only its own turns. `session_calls()` reads it from the stdout `_claude()` holds, and `_claude()` passes the calls to `cmd_agent()` beside the replies. The run's session id, already in `runs/<agent>.sessions`, heads its section of the record, so the record and the on-disk transcript can be matched by hand. Neither the reply nor the on-disk file is the source. This is the one way the design departs from the intent's wording ("reads that session's transcript"), and *Alternatives rejected* gives the reasons.

**The record.** One file per reply, under `build/` (R4), shaped like the gate's: a section per run, appended and never rewritten, each version vouched before it is written (`_vouch()`, as `write_gate()` does). One round's builder report can be filed or changed by several runs: `build`, a gate `fix`, `decided`, `mend`. Each adds its own `## Run <k>`, and a citation is checked against the last matching call across all of them. A behaviour mend runs afresh and adds its own run in the same way. The output tail is kept so a person reading the record sees what a command printed. The gate's record still holds the suite's full 80-line tail, so 20 lines is enough here. Committed history stays small, and both numbers are named constants.

**Reading the stream (R2, R3).** Every rule is read from the kept fixtures, never from this spec. The REVIEW.md failure class *A transcript's shape assumed, not read* applies, so the new fixture is built from recorded entries:
- a foreground success;
- a non-zero exit;
- a refusal;
- a background call;
- a sub-agent's call;
- a non-Bash tool;
- a result given as text blocks.

Exit 0 is read only from `is_error: false`. A non-zero exit is read only from the leading `Exit code <n>` line. Anything else gives no exit, never a guessed one.

**Judging (R7, R8).** `evidence_problems()` takes the reply's path and role. It finds the record with `evidence_record()`, checks it with `vouched()`, and then either checks citations or calls `read_evidence()`. The builder and the resolver claim their commands passed, so a cited non-zero last run is a problem for them. That is the Outcome's "a command that really failed". A behaviour check's failing command is its evidence for a CHANGE, so for it only an un-run or exit-less citation is a problem. Problems keep today's shape (path first), so `run_state`'s `mendable` lists, `runs/stopped.md`, the board and `status` show them unchanged. Only the words are new.

**The mend (R1).** For the builder and the behaviour reviewer, the problems are filtered by the reply's path, as the arbiter's already are (`p.startswith(where)`). The new `evidence` part reads roughly: "The script can't accept your evidence: ${problems}. Run each command named again, unpiped, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$ <command>`, exactly as you ran it." A mend still runs once a round per role (`runs/mended`), so a command that is still red after its mend is a stop, which is the intended result.

**The change-over.** A run in flight across the update has replies with no record. `read_evidence()` judges those exactly as today (R9). A new reply that still carries `exit:` lines and output is accepted: those lines are ignored, and its `$ ` lines are citations. `is_read()`, `EXIT_RE` and `read_evidence()` stay, used only on the fallback path. Retiring them is a later change, once no run in flight predates this one.

**Docs.** The factory README's *Shown, not said* paragraph and its folder layout name the record. AGENTS.md's sentence on `read_evidence()` and `is_read()` (the factory paragraph) is reworded to say evidence is checked against the session's record, with today's parser kept as the fallback. `skills/build/SKILL.md`'s three mentions of `## Evidence` say the same.

### Boundaries

- **Always:** the script writes the record. Every evidence problem names the reply, the command and the rule. A missing or unreadable record falls back and never stops a run by itself.
- **Ask first:** dropping `read_evidence()`, or making every Bash call (not just the cited ones) count. Both are out of this change.
- **Never:** an agent writes or edits a record that is read as a verdict. `factory.py` imports `sdlc.py`. The on-disk transcript is read for a verdict. A behaviour check's red is turned into a stop.

## Contracts touched

- **No agent writes a record the script vouches for** (intent's Constraints; AGENTS.md's factory paragraph on the records ledger). The record is written by `cmd_agent()` from the stream it captured, vouched before it is written, and listed in `RECORD_GLOBS`, so an edit makes it unvouched (R5) and `land` refuses it.
- **`factory.py` never imports `sdlc.py`; copies of shared rules are pinned by tests.** The exit rule stays two copies, pinned equal (R11). Core reads no new factory file: the board and `status` see only problem strings, which keep their shape.
- **The scripts run on Windows** (`tests/test_windows.py`). The record is written with `encoding="utf-8"` and `newline="\n"`, no subprocess is added, and the stream and record parsers are pure and carry `portable` tests (R2, R4). Paths in the record go through `_placeholders()`, as the gate's do.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). The new fixture's paths are the factory's marks (`<home>`, `<path-to-clone>`) and its commands are neutral. The record's text goes through `_placeholders()`, which applies `_defused()` and the local terms.
- **Prompt files** (`PROMPT_PARTS`, `_prompt_file()`). The `mend` table entry and `prompts/mend.md` change together (R1).
- **No agent but the builder runs `checks.md`.** Unchanged: the record lists what ran and permits nothing.
- **AGENTS.md's factory paragraph** says evidence is "every command with its `exit:` but a read that shows its output". That stops being true and is reworded in this change (Design, *Docs*). It is the architecture map, not one of the *Invariants the tests enforce*, so no invariant moves.

## Alternatives rejected

- **Reading the transcript file Claude Code writes on disk** (`~/.claude/projects/<slug>/<session>.jsonl`, as `metrics.py`'s `_project_dirs()` finds it). Its folder is derived from the checkout's path by a naming rule that isn't Claude Code's published contract, and it moves with `CLAUDE_CONFIG_DIR`. It may not be flushed when `claude` exits. Above all, it is a file in the user's home that the agent being checked can write with its own Bash tool. The stream reaches the script through a pipe the agent can't touch. A command's output sits JSON-escaped inside one line, so no output can forge an entry.
- **Citing by prefix.** `./check.sh` would vouch for `./check.sh --only fast`. That is the same false confidence this change removes.
- **Citing by tool-use id.** The agent never sees its calls' ids, so it couldn't cite them.
- **Judging every call, with no citations.** A builder legitimately runs red commands: a test shown failing before the fix, a probe. Stopping on those would trade one class of false stop for another.
- **A non-zero exit as a stop for the behaviour check.** Its failing command is the evidence for its CHANGE.
- **Whole output capped in bytes.** That puts every call's full output into committed history. The gate's record already keeps the suite's tail, and the session id leads to the full transcript when a person wants it.
- **Judging a pipeline's real exit** (`cmd | tail`). The script can't tell from the text which stage's exit matters. The prompts ask for cited commands to run unpiped (R12), and the record keeps the tail the pipe was for.
- **Removing `read_evidence()`, `EXIT_RE` and `sdlc.py`'s `EVIDENCE_EXIT_RE` now**, as the seed proposed. Runs in flight, and any reply whose record failed, still need the old rules. Ship's own behaviour check writes `findings.md` in ship's session, whose stream no script captures, so core's rule stays and is pinned to the factory's instead.
- **Making the mend fix (R1) its own change.** It is small, but the full design rewrites the same `evidence` part again. Building it first inside this change gives the same early value without a second run (see the questions below).

## Verification

Run by the factory:
- `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence_headings.py tests/test_factory_depth.py tests/test_modules.py tests/test_findings.py tests/test_land.py -n auto` shows all passed.
- `uv run --group dev pytest -q -m portable` shows all passed, the new `portable` tests included.
- `./check.sh` exits 0: ruff, the format check, the whole suite and `claude plugin validate --strict`. `sdlc.py drift` reports nothing, since `defaults/` and `guide/` are untouched.

Only a person runs these:
- **One real factory run** on a small Tier 1 change (a paid run). Afterwards `build/round-1.evidence.md` exists, lists the builder's Bash calls with their real exits, and contains no machine path. `factory.py verdicts <id>` shows no evidence problem for a report that cites only commands it ran green. Editing one `Exit:` line in the record makes `land` refuse it as forged.
- **A check of the new fixture against the Claude Code version in use.** In a fresh `claude -p --output-format stream-json --verbose` session, run `true`, `false` and `sh -c 'exit 3'`. Their results should have the same `is_error` and `Exit code <n>` shape the fixture holds. If Claude Code changes that shape, R2's test still passes on the old fixture, but real runs fall back to "no exit" problems, and this check is how a person notices.
- **Before ship, decide whether the skills' cases are due:** run `uv run --quiet --script scripts/sdlc.py preflight` and see whether it asks for them for `plugins/factory/skills/build/SKILL.md`. Running them is a paid call and the person's.

