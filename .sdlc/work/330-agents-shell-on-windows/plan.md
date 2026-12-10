---
id: 330
slug: agents-shell-on-windows
kind: plan
created: 2026-12-10
updated: 2026-12-10
---

# 330 — Factory agents get a shell on Windows when PowerShell is the primary shell · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/agents/{builder,resolver,arbiter,reviewer-code,reviewer-security,reviewer-test,reviewer-docs,reviewer-behaviour}.md`:
  `PowerShell` after `Bash` in `tools:` (R1); one `**Your shell.**` paragraph, the same words in
  each (R9); "the Bash tool" → "your shell tool" (builder ×2, resolver, reviewer-behaviour); the
  builder's and resolver's "join them with `&&`" gains "under `Bash`".
- `plugins/factory/scripts/evidence.py`: `SHELL_TOOLS = ("Bash", "PowerShell")`, read in
  `session_calls()` where it tested `!= "Bash"` (R3); its docstring and `EVIDENCE_NOTE` say "shell
  call (`Bash` or `PowerShell`)" (R9). `_read_result()` reused unchanged.
- `scripts/metrics.py`: `SHELL_TOOLS`, used by `_behaviour()`, `_prompt_name()` (prefix is the
  tool's own name, so `Bash:` names stay byte-identical) and `read_events()`'s check detection
  (R6); docstring names the `PowerShell:` form. `_shell()` reused as it is.
- `scripts/retro.py`: `TOOL_CALL_RE` reads `(?:Bash|PowerShell):` (R7); `_inventory()`'s
  docstring says "without its shell's prefix".
- `plugins/factory/scripts/factory.py`: `SHELL_UNKNOWN`, `shell_note(platform)`; `_start_out()`
  adds it to `warnings` for a build; `build_preview()` takes a `note` it puts last, after the cut
  (R8).
- `plugins/factory/README.md` (lines 429, 601), `docs/REFERENCE.md` (lines 1493, 1926): both tools
  and the `PowerShell:` form (R9).
- Tests: `tests/fixtures/stream-powershell-calls.jsonl` (new); `tests/test_evidence_record.py`
  (R3, R4); `tests/test_metrics.py` (R6); `tests/test_surface.py` (R7);
  `tests/test_factory_agent.py` (R8); `tests/test_skills.py` (`AGENT_TOOLS`, R1, R9);
  `tests/test_factory_docs.py:65` (R1).

## Work order

1. **Evidence reader** (R3–R5): fixture, then the two tests red, then `SHELL_TOOLS` in
   `session_calls()`. The existing `Bash` fixture tests stay green unedited.
2. **Metrics and retro** (R6, R7): tests red, then `SHELL_TOOLS` in the three readers and
   `TOOL_CALL_RE`.
3. **Start's note** (R8): test red, then `shell_note()`, `_start_out()`, `build_preview(note=)`.
4. **Agents' tools and prompts, docs** (R1, R2, R9): `AGENT_TOOLS` and the two new tests red,
   then the eight frontmatters, the paragraph, the wording, `EVIDENCE_NOTE`, README, REFERENCE.

## Tests

- R1: `test_agents_have_their_tools_and_nothing_more` (updated `AGENT_TOOLS`),
  `test_an_agent_with_a_shell_has_both` (new), `test_docs_is_a_reviewer_on_sonnet` (its `tools:`
  line updated).
- R2: `claude plugin validate --strict`, in the gate (`./check.sh`).
- R3: `test_session_calls_read_powershell_as_bash` on `stream-powershell-calls.jsonl`.
- R4: `test_a_powershell_run_is_judged_as_a_bash_run`: a record written from that fixture, judged
  for the builder on four replies (green, never ran, red, background).
- R5: every existing test on `stream-bash-calls.jsonl` and `stream-two-replies.jsonl`, unedited.
- R6: `test_a_powershell_call_is_counted_as_a_bash_one` in `tests/test_metrics.py`: a builder
  role's `Sdlc-Calls` names and counts, and, since `read_events()` makes a `check` event only from
  the person's own sessions (a factory role's run goes through `_run()`), a `/sdlc:ship` session
  whose `PowerShell` runs of the check count as `checks`/`checks_failed`.
- R7: `test_a_powershell_tool_name_is_its_command` in `tests/test_surface.py`.
- R8: `test_start_says_it_cannot_tell_the_shell_on_windows`, with a `claude` on `PATH` that leaves
  a marker if run.
- R9: `test_agents_with_a_shell_say_which_it_assumes`.

The fixture's `PowerShell` shape is assumed, not captured (spec's assumptions); its test's
docstring says so.

## Rollback

`git revert` undoes all of it. Nothing outside the repo is written. Evidence records written while
it stood keep their new note line, which no reader parses; `Sdlc-Calls`/`Sdlc-Tool` trailers
already on `Close` commits with `PowerShell:` names stay in history and read as unknown commands
to a reverted retro (counted as tools, never as a plugin command), which is harmless.
