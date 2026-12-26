---
id: 607
slug: piped-runs-count-as-evidence
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 607 — A builder's piped test runs count as evidence, so its report needs no mend · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

R1. **`command-run` records the stage exits of a piped Bash call.** A script goes through `command-run` only in a per-command session. For a script that `tool_command()` reads, whose agent command `evidence.command_parts()` splits with no reason and whose final pipeline (the parts after the last separator that isn't `|`) has two or more stages, the shell runs a script with one change: the eval's word is the agent's command followed, on a new line, by a capture of that pipeline's stage exits. A capture is skipped for a command that ends in an unescaped backslash or holds the word `trap`. Bash reads the exits from `PIPESTATUS` and zsh from `pipestatus`, chosen by the shell `_agent_shell()` picks. The capture appends one line, `KEY EXIT EXIT …`, to the session's stage file (R4). KEY is `evidence.stage_key()` of the agent's command (R5). Every other script runs exactly as now and writes no line: a script that is no Bash call, one `tool_command()` can't read, one the split keeps whole, a final pipeline of one stage, or a run with no stage file. Tests in `tests/test_machine.py` check this. `(exit 3) | cat`, run through `cmd_command_run()` in a Bash-tool-shaped script, writes `KEY 3 0`. A `cat` piped from a slot-free read writes its line too. Each of the excluded shapes (`a & b`, `a | b &&`, `a; b`, `a |& b`, `a \`, `trap … ; a | b`, a non-Bash script) writes none.

R2. **No command an agent runs behaves differently.** A test runs each of these commands through `cmd_command_run()` with a stage file:
- a plain command
- a green pipe
- a red producer behind a green last stage
- a producer killed by SIGPIPE behind `head -1`
- a pipe into `grep -q`
- `yes | head -1`
- a heredoc piped into `grep`
- a pipe after `set -u`, `set -e` or `set -x`
- a pipe after `set -o noclobber`
- a pipe ending in a `#` comment
- a pipe ending in `;`
- `exit 3` after a pipe

It then runs each through `_agent_shell()` with the script unchanged. For each command, the two runs must give the same bytes on stdout and stderr, the same exit and the same cwd file contents. The test runs under bash, and under zsh where zsh is installed (it skips otherwise). No shell option is set by `command-run`. The test fails if any of these differ.

R3. **What `command-run` decides from a script, it decides from the script it was handed.** `slot_free()`, `command_kind()`, the log line the audit counts and `BASH_TOOL_RE` all read the original script, never the rewritten one. A test checks that a slot-free piped read stays slot-free and is noted once in the log, and that a piped `pytest` is still sized `suite`.

R4. **The stage file lives and dies with the session.** With a per-command plan, `_claude()` creates the session's stage file, empty, before the session starts. It is named `sdlc-factory-command-stages-<key>.txt` in the git common dir, beside the log, with the same key. It is created empty so that zsh's `NO_CLOBBER` can't refuse the append. `command_prefix()` names it to `command-run` as `--stages`. `_claude()` reads the file once the session ends and removes it with the wrapper, the hook and the log on every way out: a failed session, a timeout and a `claude` that can't be run included. A fallback session (no plan) has no stage file, and its calls get no stage exits. Tests check that `command_prefix()` names `--stages`, and that no stage file is left after a stand-in session that succeeds, one that fails and one that times out.

R5. **Stage exits are attached to the calls they belong to.** `evidence.py` gets two new pure functions:
- `stage_key()`: the first 16 hex characters of the sha256 of the command's UTF-8. It is the one implementation, used by both `command-run` and the matcher.
- A reader that gives each of the session's calls (`session_calls()`) the stage exits of the first unused stage line whose key is the call's command's key, in the file's order. Each line is used once.

Stage exits are attached only to a call that has an exit, and only when they agree with it. They agree when the call's exit is the last stage's exit, or the rightmost non-zero one (as under `set -o pipefail`). A call with no matching line, or with a line that doesn't agree, gets none. Lines no call claims (a sub-agent's) are ignored, and so is a malformed line. Unit tests cover:
- a match
- two runs of one command taking their lines in order
- a disagreeing line dropped
- an unclaimed line ignored
- a malformed line ignored
- a call with no exit given none

R6. **The record keeps what the judge reads.** For a call with stage exits, `evidence_run_text()` writes `Stages: EXIT EXIT …` on the line after its `Exit:` line, and `read_evidence_record()` reads that line back as `stages`. A call without stage exits is written byte for byte as today and read back with `stages` None. So is every record written before this change. Tests check the round trip, that a call with no stages writes today's text, and that every `tests/fixtures/*.evidence.md` record reads back with no stages. An output line that reads `Stages: …` is indented, so it can't be taken for the field.

R7. **The judge reads a stage's own exit where the record holds it.** A call's stage exits apply to its final pipeline only when all three of these hold:
- The call holds no compound command: no part whose first word is `if`, `then`, `elif`, `else`, `fi`, `case`, `esac`, `for`, `select`, `while`, `until`, `do`, `done`, `function`, `{` or `}`.
- The number of stage exits equals the pipeline's number of stages.
- The pipeline is known to have run last. That means it is the call's first command or follows `;` or a newline, or the call exited 0 and it follows `&&`.

Where they apply, the judgement is:
- A citation that names one stage is judged by that stage's exit.
- A citation that names several stages of the final pipeline in a row, the whole pipe included, is judged by the first of them. This is the producer's exit: `pytest -q | tail -5` is judged by `pytest -q`'s.
- Earlier commands in a cited row are told as now.
- A `! ` citation flips the exit as now.

Tests in `tests/test_evidence_record.py` check:
- A green pipe passes: `pytest -q` cited, stages `0 0`.
- A red producer behind a green `tail` (stages `1 0`, call exit 0) is `its last run exited 1`, whether the citation is `pytest -q`, the whole pipe, or `cd x && pytest -q | tail -5`.
- A producer killed by SIGPIPE is `its last run exited 141`.
- `! grep x f | wc -l` with stages `1 0` passes.

Each of these still gets today's refusal even when stages are recorded:
- `a | b && c | d` that exited non-zero
- a final pipeline after `||`
- a compound command
- a count mismatch
- a cited command before a `;`

R8. **With no stage exits, every judgement is as it was.** This covers a record written before this change, a fallback session, a skipped capture and a dropped line. Every existing test in `tests/test_evidence_record.py` holds unchanged, apart from the refusal words in R9. A test drives a fallback-shaped call of `pytest -q | tail -3` with no stages, citing `pytest -q`, and gets the `part-run` refusal. A whole-pipe citation with no stages is judged by the call's exit, as now. A background run and a call the split keeps whole are refused as now.

R9. **The pipe refusal says what's true now.** `_wrong()`'s piped refusal still starts `CITED_PART_RUN`, and `mend_causes()` still reads it as `part-run`. It now says the pipe's stage exits weren't recorded, and to run the command unpiped. It no longer offers `set -o pipefail`, which the prompts dropped in 582 and which reads a later stage's failure (a `grep` that matched nothing) as the producer's. The judge still reads a call that sets `set -o pipefail` as `_pipefail()` does today, so an older record judges as it did. Checked by `test_a_piped_part_says_how_to_cite_it` with its expected words updated, and by the `mend_causes()` test still giving `part-run`.

R10. **The prompts say a piped run counts.** In `plugins/factory/agents/builder.md` and `resolver.md`, 582's rule is replaced. It said to cite a command only when its last run was unpiped, and to run it again unpiped before citing a piped run. The new words say:
- A piped run counts for its command when the session's record holds the pipe's stage exits, which the factory records for each call it runs through its command wrapper.
- Where it didn't record them, the check refuses the citation and says so; run that command again unpiped.
- A command before a `;`, or run in the background, still can't be read.

Check: the `checks.md` section `piped runs counted in the prompts`. It greps both files for the new sentence and for the absence of `run it again unpiped and cite that run`.

R11. **The docs say what changed:**
- `evidence.py`'s docstring, under *A part's exit*: the stage exits, when they apply, the `Stages:` line, and that the module still reads `set -o pipefail`.
- The factory README's *Shown, not said* bullet: a pipe stage's recorded exit is among the rules.
- The README's *Per-command slots* bullet and `docs/FEATURES.md`'s `command-run` entry: `command-run` records a piped call's stage exits and changes nothing the command does.

Check: the `checks.md` section `stage exits documented` greps each file. `test_the_evidence_docstring_holds_the_rules` and `test_the_docs_point_to_the_evidence_module` still pass.

R12. **One test runs the whole path.** In `tests/test_evidence_record.py`, a test runs a real red producer behind a green last stage through `cmd_command_run()` with a stage file. It gives the session's calls as `session_calls()` would read them from a stream holding that call, and attaches the stage exits (R5). It writes the record with `write_evidence_record()` and judges a reply citing the producer: the producer is refused as `its last run exited 1`. The same path with a green producer passes. It fails if any link drops the stage exits.

R13. `./check.sh` passes.

## Design

**Where the stage exits come from.** This answers the intent's first open question from the code. The session's `stream-json` gives each Bash call one exit (`_read_result()`: `is_error`, `Exit code <n>`), so the stream alone can't tell a stage's exit. In a per-command session, the default since 374 (`command_slots()`), Claude Code hands every Bash call's whole script to `factory.py command-run` through `CLAUDE_CODE_SHELL_PREFIX` (`command_prefix()`). That script is the snapshot, then `eval '<agent command>' [< /dev/null] && pwd -P >| <cwd file>` (`BASH_TOOL_RE`, `tool_command()`). The recorded capture shows the eval's word is the agent's command exactly as the stream's `tool_use` gives it (`tests/fixtures/shell-prefix/captured.json`: `plain.txt`, `heredoc.txt`, `redirect.txt`). So `command-run` is the one place that sees the agent's command, runs it in the agent's own shell (`_agent_shell()`) and can read its stages.

**The capture (R1, R2).** `command-run` rebuilds the script with only the eval's word changed. The new word is the agent's command, a newline, then one brace group whose stderr goes to `/dev/null`. The group:
1. Reads the stage exits and `$?` in one assignment, before anything can reset them.
2. Appends `KEY EXIT …` to the stage file with `\builtin printf … >>`, guarded by `|| :` so errexit can't fire on a failed write.
3. Restores the command's exit with `(exit "$rc")`.

The capture sits inside the eval's word, the very next statement after the agent's command. That makes it read the agent's own last pipeline. If it ran after `eval` returns, it would depend on whether `eval` resets `PIPESTATUS`, and the `&& pwd` after it would overwrite it. The text before `eval` and the ending after it are rebuilt from `tool_command()`'s own parse (`< /dev/null` kept when present), so nothing else in the script moves.

The rest of the capture's design:
- **What runs it.** It is used only where it can't change the command: a command the evidence split reads whole, with no trailing backslash (which would join the capture to the command) and no `trap` (whose ERR handler would see the restore).
- **When it doesn't run.** A command that calls `exit`, or that errexit stops, never reaches the capture. That leaves no line, so the citation is refused as today: safe.
- **Tracing.** The group's `2>/dev/null` keeps `set -x` tracing of the capture out of the output. R2's equivalence test is the check that all of this holds in bash and zsh, and it is the guard against a shell detail this design got wrong.
- **What reads the original script.** `slot_free()`, `command_kind()`, the log line and the unheld path's choice all still read the script as handed (R3). Only the argv given to `_agent_shell()` carries the rewrite, on the held and the slot-free path alike, since both are Bash calls.

**The stage file (R4).** The file is per-session state, like the command log, created and removed by `_claude()`. Its key is the one the wrapper, hook and log share, under `plan["where"]`. `command_prefix()` adds `--stages <path>`, and `cli_command_run()` takes it. `_claude()` reads the file in its `finally` block before unlinking it. After `evidence.session_calls()` it calls the new pure reader (R5), so `calls` carry `stages`. `redacted_calls()` spreads each call, so `stages` survives redaction. The reader lives in `evidence.py` and is pure: the module still runs no process and reaches only `EVIDENCE_REACHES`. The new names are added to `EVIDENCE_NAMES` in `tests/test_modules.py`.

**Matching a line to its call (R5).** A line is matched by the key of the command text, the stream's `input.command` against the eval's word, which the capture fixture shows are the same. If a later `claude` rewrote the command before the eval, no key would match: no stages, refused as today. Lines are taken in file order. The file is in finish order, not start order, so two identical commands run in parallel could swap lines. The agreement check (the last stage's exit, or the rightmost non-zero one, against the call's exit from the stream) drops a swap that disagrees. What remains is two runs of the same command, in the same session, both ending with the same exit: a residual this design accepts. A sub-agent's calls also go through the wrapper. `session_calls()` leaves them out, so their lines go unclaimed, and the same agreement check guards a sub-agent line that happens to share a key.

**The record (R6).** `Stages:` is a top-level line after `Exit:`, written only when there are stages. Output lines are indented (`EVIDENCE_INDENT`), so none can pose as the field. `read_evidence_record()` is the record's only reader (`grep` across `scripts/` and `plugins/factory/scripts/` finds no other), so the format change reaches the judge alone. A record is appended a run at a time and vouched for each time (`write_evidence_record()`), so no old run is rewritten.

**The judge (R7, R8, R9).** `_run_in()` and `_part_exit()` take the call's `stages`:
- **When they apply.** The final pipeline gets stage exits only when R7's three conditions hold. The "ran last" condition is the same one `_part_exit()` uses today to tell the last command's exit: first or after `;`, or after `&&` with the call at 0. It is what makes `PIPESTATUS` that pipeline's. Since the capture reads the last pipeline the shell ran, an earlier pipeline's stages can't be taken for the final one's. The compound-word list stops `do … done | tail`-shaped calls from giving a stage to a keyword part.
- **Where they apply.** A citation's own stage is judged by `stages[k]`, and a row that spans stages by its first. The whole-pipe early return in `_run_in()` takes the first stage's exit when stages apply. Nothing changes for an earlier pipeline, a part before `;`, `||`, a background run, a call kept whole, or `_inside_run()`.
- **When they don't.** The code path is today's, so `_pipefail()` and `_piped()` still decide and an older record judges as it did. That keeps the module docstring's `pipefail` rule, which `test_the_evidence_docstring_holds_the_rules` pins.

The refusal's new words (R9) keep the `CITED_PART_RUN` prefix that `mend_causes()` reads.

A producer killed by SIGPIPE (`pytest | head -1`) reads 141, so its citation is red. That is correct for evidence: the run didn't finish. The red-run refusal names the 141, so the mend can see why.

**Hosts.** Every host's builder and resolver reports go through the same `command-run` and judge, so a host's `npm test | tail` or `cargo test 2>&1 | grep` counts once recorded. Nothing a host configures changes. On Windows, `command_slots()` returns None, so PowerShell calls (`SHELL_TOOLS`) get no wrapper and no stage exits, and are judged as today. The shell tests are not marked `portable`.

**The prompts and docs (R10, R11).** 582's line stays, reworded, so a builder on a fallback session (an older `claude`, a host's own prefix, a mode outside `COMMAND_SLOTS_MODES`) still learns why a piped citation can be refused. `builder.md` and `resolver.md` carry the same sentence today and change together.

**Boundaries.** The change always leaves an agent's command, its output, its exit and its cwd as they were (R2), and records stage exits only for a call's final pipeline. It would ask first before turning any shell option on, reading a stage exit for anything but the final pipeline, or changing what a host configures. It never rewrites or re-judges a record already written, and never makes a `;`-chained or background command, or a call it can't split, count as evidence.

## Contracts touched

- **The evidence record is committed, vouched for and never edited** (`evidence.py` docstring, *The record*; `write_evidence_record()`). New runs gain a `Stages:` line. Old runs are never rewritten, and a run with no stages is written byte for byte as today (R6). The judgement still reads the committed record alone: the stage exits are in it, not in the transient stage file.
- **The judge is the one reader of the record's format** (`read_evidence_record()`). It stays the only one.
- **`evidence.py` runs no process and reaches only its named `factory` names** (`test_evidence_reaches_only_its_named_factory_names`). The new key and matcher are pure, and the stage file is read in `factory.py`.
- **An agent's commands run as written, in its own bash or zsh** (`_agent_shell()`; the README's *Per-command slots*: "its output and exit pass through unchanged"). The script `command-run` hands the shell differs by a capture after the agent's command, and R2's equivalence test pins that the output, exit and cwd are the same. No shell option is set, which keeps the intent's first constraint. This is a change to how `command-run` runs a script, not to what the command does. The README sentence stays true and gains a clause (R11).
- **Writes with no WAIT are state, never artifacts** (AGENTS.md, *Updates*). The stage file is like the command log, which that list doesn't name either: per-session, in the git common dir, removed when the session ends, and it dirties no checkout. No new artifact is written.
- **The factory's code paths on Windows** (`tests/test_windows.py`). The empty stage file is created with `write_text(..., newline="\n")` and read with `encoding="utf-8"`. No new top-level platform import. No per-command path runs on Windows.
- **How far the record can be trusted.** The stage file is writable by the agent's own commands, as the command log and the slot files are: they run as the same user. A session that deliberately wrote a false stage line could turn a red producer green. The agreement check (R5) bounds that to the earlier stages, and the act is a deliberate write into the factory's state in the git common dir, not a slip. The review guide (REVIEW.md, *A reader of what an agent writes, built for one shape*) is answered by R7's shapes: a row, a whole pipe, `! `, `;`, `&&`, `||`, compound commands, pipefail and a count mismatch. *A new rule blind to a kind already there* is answered by R8: every existing reading holds without stages. No invariant needs to change.

## Alternatives rejected

- **`pipefail` on in every agent shell** (the notes' candidate 1). It changes what every piped command reports, host commands included, and ordinary pipes then fail falsely: `cmd | head -1` (SIGPIPE, 141), a pipe cut short by `grep -q`, `yes | installer`. The intent's constraints rule it out. It also wasn't known whether the Bash tool keeps an option across calls in bash and zsh alike. Recording stage exits changes no command's report.
- **More prompt prose.** 582 put the rule in `builder.md`, and four of the six builds on 2026-12-26 still needed the mend, 588 on a base holding 582. The fix has to be mechanical.
- **The subtraction: dropping the `part-run` refusal and trusting a pipe's last stage.** That passes `pytest` red behind `tail` green, which is exactly what the refusal exists to stop. Removing nothing fixes this: the refusal is right wherever the stage's exit isn't known.
- **Capturing after `eval` returns, in the outer script.** Whether `eval` leaves the inner pipeline's `PIPESTATUS` in place isn't something this design can rely on, and `&& pwd -P` comes before any later read. Inside the eval's word, the capture is the next statement whatever the shell does.
- **A `DEBUG` trap, or recording every pipeline's exits.** A trap the shell runs before every command is far more invasive, collides with an agent's own traps, and isn't needed: only the final pipeline's stages can be attributed to a call without guessing.
- **Writing the line from Python, after the child exits, through a temporary file.** Same trust, more moving parts, and the shell still has to write the exits somewhere.
- **Judging a whole-pipe citation by every stage, pipefail-style.** `pytest | grep FAILED` with no failures would read red. The intent's recommendation (the cited row's first stage, its producer) reads what the claim rests on.
- **Reading the stage exits from the stream.** The stream has one exit per call (`_read_result()`), so it can't.

## Verification

Run by the gate, with no person present:
- `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py`: all pass. R2's zsh cases show as skipped only where zsh isn't installed.
- `uv run --group dev pytest -q -m portable`: passes. Nothing here is marked portable, and nothing that is portable breaks.
- `./check.sh`: ends green (ruff, format check, pytest, `claude plugin validate --strict`).
- The change's `checks.md` sections (`piped runs counted in the prompts`, `stage exits documented`), run through `factory.py accept` at landing: each exits 0.

The person's, since each is a paid factory session:
- Build a change through `/sdlc-factory:build` where the builder pipes its tests (`pytest … | tail`). Healthy: its `build/round-<N>.evidence.md` shows `Stages: 0 0` under the piped calls, and the round's report goes to review with no `part-run` mend.
- If a piped run fails while the builder still cites it, the refusal reads `its last run exited <n>`, not `it ran only as part of`.
- Optionally, on a host listed in `.sdlc/hosts.local`, watch that host's next factory build the same way. This repo's own counts (581, 585, 586, 587 and 588 on 2026-12-26) are the only measured baseline; no host's has been counted.

