---
id: 330
slug: agents-shell-on-windows
kind: spec
created: 2026-12-10
updated: 2026-12-10
---

# 330 — Factory agents get a shell on Windows when PowerShell is the primary shell · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, each checked in the code unless marked otherwise:

- Eight factory agents run commands, and each lists `Bash` and no other shell in `tools:`: `builder`, `resolver`, `arbiter`, `reviewer-code`, `reviewer-security`, `reviewer-test`, `reviewer-docs` and `reviewer-behaviour` (`plugins/factory/agents/*.md`). `tests/test_skills.py`'s `AGENT_TOOLS` and `tests/test_factory_docs.py:65` pin those lines.
- `evidence.session_calls()` (`plugins/factory/scripts/evidence.py`, around line 905) is the only reader of a session's `tool_use` and `tool_result` entries. Core has no copy of it: `scripts/factory_records.py` holds no evidence parsing.
- `scripts/metrics.py` reads `Bash` alone in three places: `_behaviour()` (line 583), `_prompt_name()` (line 715) and the gate's detection in `read_events()` (line 1058). `scripts/retro.py`'s `TOOL_CALL_RE` reads a plugin command only as `Bash:<script>:<cmd>`.
- *Not checked; only a person can check it:* Claude Code's `PowerShell` tool takes a `command` input as `Bash` does, reports a failing command's result as `is_error: true` whose first line is `Exit code <n>`, and accepts `run_in_background`. If the real stream differs, the design still holds every rule of the evidence check, because an exit it can't read is "no exit", which is refused. Only how well it works would suffer, and Verification names the check.
- *Not checked:* naming a tool in an agent's `tools:` that the session doesn't offer (`PowerShell` on macOS or Linux, for example) changes nothing for that session. `claude plugin validate --strict` in `./check.sh` is the unattended half of this check (R2). The paid half is in Verification.

1. **R1.** Each of the eight shell agents lists `PowerShell` beside `Bash` in its `tools:`, and no agent gains any other tool. The four with no shell today (`spec-writer`, `approver`, `reviewer-ui`, `reviewer-ux`) and autopilot's two judges gain nothing. Checks:
   - `tests/test_skills.py::test_agents_have_their_tools_and_nothing_more`, with `AGENT_TOOLS` updated.
   - A new test, `test_an_agent_with_a_shell_has_both`, asserts that every agent holding `Bash` or `PowerShell` holds both. It fails if either is missing from any of the eight.
   - The exact `tools:` line in `tests/test_factory_docs.py:65`, updated.
2. **R2.** The plugin still validates with the new `tools:` lines: `./check.sh`'s `claude plugin validate --strict` exits 0.
3. **R3.** `evidence.session_calls()` reads a `PowerShell` `tool_use` exactly as it reads a `Bash` one: the same `command` input, the same result reading, the same background rule, and a sub-agent's calls (`parent_tool_use_id`) left out. Calls stay in stream order when the two tools interleave. Every other tool is still left out.
   - Fixture: a new file, `tests/fixtures/stream-powershell-calls.jsonl`, holding a green call, a red call (`Exit code 1`), a background call, a call from a sub-agent and one `Bash` call between them.
   - Test: `test_session_calls_read_powershell_as_bash` in `tests/test_evidence_record.py`. It asserts four calls in order, with exits `0`, `1`, `None` ("it ran in the background") and `0`, and no sub-agent's call. It fails while line 905 reads `Bash` alone.
4. **R4.** The evidence check judges a `PowerShell` run by exactly the rules it uses for a `Bash` run. A test in `tests/test_evidence_record.py` writes a record from R3's fixture with `write_evidence_record()`, vouches for it as `agent` does, and runs `evidence_problems()` for the `builder` role on four replies:
   - Citing the green call gives no problem.
   - Citing a command never run gives `CITED_NEVER_RAN`.
   - Citing the red call gives `CITED_RED_RUN`.
   - Citing the background call gives `CITED_NO_EXIT`.

   The first case fails without R3. The other three pin that the check stays as strict.
5. **R5.** A session that only uses `Bash` records exactly what it records today. Only the record's note line changes (R9), and it changes only for records started after the change. Check: every existing test built from `tests/fixtures/stream-bash-calls.jsonl` and `stream-two-replies.jsonl` passes unedited, apart from any assertion of the note's own text.
6. **R6.** Close's metrics count a `PowerShell` call beside a `Bash` one, by the same rules, in a name of the same shape:
   - `_prompt_name()` names it `PowerShell:<program>[:<subcommand>]`, for example `PowerShell:git:push` and `PowerShell:factory.py:check`.
   - `_behaviour()` puts it through `_shell()` for `shell_edits=`, `bg=` and `test_runs=`.
   - `read_events()` counts the host's check run through it as it counts a `Bash` one.

   Test: a new test in `tests/test_metrics.py` builds a builder's run from entries in the shape of R3's fixture. It asserts `Sdlc-Calls: builder PowerShell:git:push=1 …`, and `test_runs=1` for a `PowerShell` run of the check. It fails without the change. The existing `Bash:` assertions in `tests/test_metrics.py` pass unedited.
7. **R7.** The retrospective's surface reads a `PowerShell:sdlc.py:<cmd>` or `PowerShell:factory.py:<cmd>` `Sdlc-Tool` name as the same command as its `Bash:` form (`retro.TOOL_CALL_RE`). Test: a test in `tests/test_surface.py` closes a change whose trailers name only `PowerShell:sdlc.py:vet`, and asserts `vet` is not `unmeasured`. It fails without the change.
8. **R8.** `factory.py start --for build` never runs `claude` to learn the shell, and says plainly where it can't tell which shell a session will get:
   - On Windows (`sys.platform == "win32"`), its `warnings` holds one fixed line, `SHELL_UNKNOWN`. It says three things: a headless agent session gets the `Bash` or the `PowerShell` tool by Claude Code's own settings, which the script can't read without a paid run; every factory agent that runs commands lists both; and a session given neither stops at its first evidence check.
   - On Windows, the build's `preview` ends with that line.
   - On any other platform, the line appears in neither, and the `refusals` are unchanged.

   Test: `test_start_says_it_cannot_tell_the_shell_on_windows` in `tests/test_factory_agent.py`. It patches the platform both ways with a `claude` on `PATH` that fails the test if run. It fails without the change.
9. **R9.** Each agent prompt and doc that tells an agent to run a command still reads true when the agent's shell is `PowerShell`:
   - Each of the eight shell agents holds a paragraph led `**Your shell.**`, in the same words in each. It says the commands the prompt shows are POSIX. It says that under `PowerShell` the agent runs each command it will cite as its own call, because Windows PowerShell 5.1 has no `&&` and a `;` chain's exit is its last command's alone. It also says to wait with a bounded loop in PowerShell's own form, and never to echo `$?`.
   - No agent says "the Bash tool". Where they do today (builder lines 66 and 70, resolver line 46, reviewer-behaviour line 42), the text says "your shell tool".
   - `evidence.py`'s docstring and `EVIDENCE_NOTE` say "shell call (`Bash` or `PowerShell`)".
   - The factory README (lines 429 and 601) and `docs/REFERENCE.md` (lines 1493 and 1926) name both tools and the `PowerShell:` form of a name.

   Test: `test_agents_with_a_shell_say_which_it_assumes` in `tests/test_skills.py` asserts the paragraph is in each of the eight agents, "the Bash tool" is in none, and `PowerShell:` is in both docs. It fails without the change.

## Design

**The tools (R1, R2).** One edit per agent's frontmatter: add `PowerShell` after `Bash`. The script doesn't pass `--tools` or `--allowedTools` to a session (`factory.py` line 8015 and its kin pass `--agent`, `--model` and `--permission-mode` alone), so the frontmatter is the only place to change. A session gets whichever shell the harness offers it, and on a machine that offers both, the agent may use either. The evidence check and the metrics read both the same way, so it doesn't matter which one it uses.

**The evidence reader (R3–R5).** In `evidence.py`, a module constant `SHELL_TOOLS = ("Bash", "PowerShell")`, and line 905 tests `block.get("name") not in SHELL_TOOLS`. Nothing else in `session_calls()` or `_read_result()` changes:
- the `command` input, `run_in_background`, the `Exit code <n>` first line, `is_error`, the echoed-exit rule;
- `_refused()`'s words and the `cd` home rule.

The record's format is unchanged: a call's tool isn't written, so `read_evidence_record()`, `_vouch()` and every judge read a record as before.

How it degrades if the assumption is wrong:
- A `PowerShell` result that doesn't lead its error with `Exit code <n>` reads as `exit: None`, so a red run is still refused (as "no exit").
- A `PowerShell` `; echo "exit: $?"` prints `exit: True` or `exit: False`. `EXIT_RE` doesn't match that, so the call reads "its echoed exit isn't in its output" and is refused. R9's paragraph tells the agent never to echo `$?`.
- `command_parts()` splits a citation by POSIX rules. A `PowerShell` citation that matches a whole call never needs splitting, so the paragraph's "one call each" rule keeps PowerShell citations on that path.

Only `EVIDENCE_NOTE`'s wording changes. A record already written keeps its own note, because a record is appended to and never rewritten.

**Metrics (R6, R7).** In `scripts/metrics.py`, `SHELL_TOOLS = ("Bash", "PowerShell")`, used at lines 583, 715 and 1058:
- `_prompt_name()` puts the tool's own name in front (`f"{tool}:" + …`, and `f"{tool}:unknown"`), so a `Bash` name is byte-identical to today's.
- `_shell()` is reused as it is. A PowerShell `>` redirect or `| Tee-Object` written as `tee` is caught. `Set-Content` and `Out-File` are not, so the count stays a lower bound, as the module's docstring already says. The docstring gains the `PowerShell:` form beside `Bash:git:push`.

`retro.TOOL_CALL_RE` becomes `^(?:Bash|PowerShell):(sdlc\.py|factory\.py):…`, and `_inventory()`'s docstring says a name is read "without its shell's prefix". The trailer's keys, its line formats and `parse_trailers()` are untouched: a new value of the name field extends the format and doesn't redefine it.

**`start` (R8).** A pure function in `factory.py`, `shell_note(platform: str) -> str | None`, returns `SHELL_UNKNOWN` for `win32` and None otherwise. `_start_out()` appends it to `out["warnings"]` when `purpose == "build"`, and `build_preview()` puts it on its last line. It runs nothing: no `claude`, no settings read. Claude Code's choice of shell is its own, and the code has no reader of it to copy. It is a warning, never a refusal: with R1, a Windows session gets one of the two shells, so refusing would block every Windows host to guard against a case R1 removes. `run_digest()` hashes only `RUN_KEYS`, so the extra preview line changes no approved hold's digest. `config`'s output is unchanged.

**The prompts (R9).** One paragraph, the same words in each of the eight agents, placed beside each agent's existing note on how to run commands. It covers:
- the commands shown are POSIX;
- under `PowerShell`, run each command you'll cite as its own call;
- a bounded wait loop in PowerShell, `for ($i = 0; $i -lt 30 -and -not (Test-Path out.log); $i++) { Start-Sleep 2 }`;
- never echo `$?`;
- cite each command exactly as it ran.

The builder's and resolver's "join them with `&&`" line gains "under `Bash`". The factory skills' "the Bash tool's `run_in_background`" lines (`land/SKILL.md`) brief the supervisor, the person's interactive session, which the intent says has both tools. They stay as they are.

**Always, ask first, never.**
- Always: both shells listed together, and both read by the same rules wherever a shell call is read.
- Ask first: any change to the record's format, to a trailer's key, or to which state files `verdicts` reads.
- Never: a tool beyond a shell for any agent, a paid probe from `start`, or a change to a skill's `allowed-tools`.

## Contracts touched

- **"Agents that judge have no Write; only the builder and the resolver edit."** `PowerShell` can write a file, just as `Bash` can today. A judge gets a second shell, not `Write` or `Edit`, and `test_agents_have_their_tools_and_nothing_more` still pins each set exactly. Nothing changes in what the rule forbids. *If the person reads `PowerShell` as more than "a shell" (for example, that a judge with `Set-Content` breaks the rule in a way a judge with `echo >` doesn't), that is a policy question to raise before the build.*
- **`evidence_problems()` alone judges a citation against the record `agent` writes from the session's own stream.** It still does. Only the reader that builds the record learns a second tool name, and the judge is untouched (R4 pins it).
- **The metrics trailer format is extended, never redefined** (`scripts/metrics.py`'s docstring). A new prefix in a name's value; no key, line or parser changes, and every `Bash:` name stays byte-identical (R5, R6).
- **The scripts run on Windows** (`tests/test_windows.py`). R8 reads `sys.platform`, which is a string, and imports nothing that exists on one platform only. No new `subprocess` call and no new `write_text`.
- **Copies of `factory.py`'s parsing in core, pinned by `tests/test_modules.py`.** None is touched: core holds no copy of `session_calls()`.
- **Narrow `allowed-tools`** for skills. Untouched: no skill gains a `PowerShell(...)` rule.
- **A transcript's shape assumed, not read** (`.sdlc/REVIEW.md`). This is where the change is exposed: R3's fixture is the assumed shape unless the person gives a real capture (open question 4). The test's docstring says which it is.

## Alternatives rejected

- **Forcing `Bash` for every agent session**, through a setting or a flag on `factory.py agent`'s `claude` call. The code passes no such flag, and the script has no reader of Claude Code's shell choice to base one on. A Windows host with no Git Bash has no `Bash` to force. Listing both works whichever the harness picks.
- **Swapping `Bash` for a neutral "Shell" name, or replacing it on Windows.** The frontmatter isn't per-platform, and a single list of both tools is the only form that holds on every platform.
- **A paid probe in `start`** (`claude -p "list your tools"`). That is a model call before the person's yes, which the intent rules out.
- **Refusing `start` on Windows.** With R1, a Windows session gets a shell, so a refusal would block every Windows host for nothing.
- **Recording each call's tool in the evidence record.** That changes a vouched format every judge reads, to tell apart two shells the check judges alike.
- **Teaching `_shell()` PowerShell's cmdlets** (`Set-Content`, `Out-File`, `New-Item`). That's left to a later change if the retrospective shows `shell_edits=` missing writes on Windows hosts. The counts are lower bounds by contract.
- **Reading the session's `system/init` `tools` list in `agent` and stopping a shell role's session that has neither shell.** It would save the mend after a first wasted run. But it adds a state `verdicts` reads, which AGENTS.md lists by name. After R1 the case shouldn't arise, so it is left to the person (open question 5).

## Verification

Unattended, in the change's worktree:

- `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_metrics.py tests/test_surface.py tests/test_skills.py tests/test_factory_agent.py tests/test_factory_docs.py -n auto`: all pass, including the new tests named in R1, R3, R4, R6, R7, R8 and R9.
- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all pass, with no warning about an agent's `tools:` (R2).
- `uv run --group dev pytest -q -m portable`: passes. Nothing new is unmarked that the Windows job needs.

The person's checks (paid or needing a Windows machine; never a requirement's check):

- On macOS or Linux, `claude -p --agent sdlc-factory:builder "Reply with only the exact names of the tools available to you"` lists `Bash` and gives no error about `PowerShell`. This confirms the constraint that a machine whose sessions get `Bash` behaves exactly as today.
- On Windows with PowerShell as the primary shell, the same command lists `PowerShell`. A factory build of a small Tier 1 change runs to the landing with no evidence stop: the builder's record (`build/round-1.evidence.md`) lists its `PowerShell` calls with real exits, and the `Close` commit's `Sdlc-Calls: builder` line holds `PowerShell:` names.
- From that Windows session's stream, compare one green, one red and one background `PowerShell` call against R3's fixture. Where they differ, the fixture is corrected to the real shape, and any reading the difference breaks is raised as a new bug.

