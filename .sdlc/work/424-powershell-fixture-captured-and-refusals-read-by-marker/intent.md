---
id: 424
slug: powershell-fixture-captured-and-refusals-read-by-marker
tier: 1
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T10:15Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-10-13
depends_on:
serves: [O3]
origin: self
---

# 424 — The PowerShell stream fixture is a real capture, and a harness refusal is read by its marker

## Problem

330 taught the factory to read an agent's `PowerShell` calls as it reads `Bash` ones, but no
Windows session was at hand, so `tests/fixtures/stream-powershell-calls.jsonl` is the `Bash` shape
with the tool's name changed. A real headless capture now exists (Windows 11, PowerShell 7.7.1,
`claude` 2.1.317), redacted, in the main checkout's ignored
`.sdlc/reports/captures/windows-powershell-2.1.317.jsonl` (`git worktree list` names the main
checkout): a green call, a red one, an exit 75 with stderr, a background one, and the
`permission_denied` event and `tool_result` of a call Claude Code refused before it ran (its
`tool_use` line wasn't kept). Today's `evidence.session_calls()` and 419's `unrun_reply()` read the
first four correctly, but the fixture differs from them: a red result is a bare `Exit code 1`;
`tool_use_result` is an `Error: …` string on a failure and a `{stdout, stderr}` object on success;
the background result has a longer trailer and a Windows path; an init line lists both `Bash` and
`PowerShell`; a background task's completion starts a second init and result turn.

The refused call is misread. Claude Code refused it because pwsh couldn't parse the command
("The command line is too long"), and says so structurally: a `system` event with `subtype:
"permission_denied"` for the `tool_use_id`, and a `tool_result_meta` entry with
`non_execution_kind: "user-rejected"`. `evidence._refused()` (`plugins/factory/scripts/evidence.py`
~927) knows a refusal only by `REFUSED_BEFORE_RUN`, the auto mode classifier's two phrases, so it
reads this call as one that started and gave no exit: an evidence stop then names the wrong cause
(`ran with no exit`) and the wrong way on, where a refused call is no run and the citation's
problem is `CITED_REFUSED`, run it again.

## Outcome

- `tests/fixtures/stream-powershell-calls.jsonl` holds the real shapes, from the capture: a green
  call, a bare `Exit code 1` red call, an exit 75 with stderr, a background call with the real
  trailer, two init and result turns, an init listing both shells, and a call refused before it
  ran (its `tool_use` line written in, its event and result as captured). Nothing in it names a
  machine, a user or a home path (`<home>` stays), and `test_nothing_local.py` passes.
- `session_calls()` reads a call the stream marks as not executed (a `permission_denied` event for
  its id, or `non_execution_kind` on its result's `tool_result_meta`) as refused before it ran, so
  `_refused()` is true for it, whatever its words; the two `REFUSED_BEFORE_RUN` phrases still read
  as before, and a record written before this change reads the same.
- `test_session_calls_read_powershell_as_bash` and the tests that use the fixture assert the real
  shapes, including the refused call left out of every judgement and the exit 75 read by
  `unrun_reply()`; a test fails on today's `_refused()` for the marked call. Each is `portable`
  where the existing one is.
- `./check.sh` passes.
- **Moves O3:** an agent's PowerShell call that Claude Code never ran stops a Windows host's run
  with the right cause and the right way on.

## Affected

- **Area:** the factory's reading of an agent session's stream.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`session_calls()`, `_refused()`,
  its docstring's *Refused runs* paragraph), `tests/fixtures/stream-powershell-calls.jsonl`,
  `tests/test_evidence_record.py`, and any test reading that fixture (`tests/test_metrics.py`).
- **Downstream:** every evidence judgement, `unrun_reply()`, and metrics' `Sdlc-Calls` reading of
  a Windows host's sessions.
- **Contracts:** `evidence.py` is pure and loaded by path; a record is never rewritten, and how a
  call is judged is decided as it is read; the `{command, exit, why, output}` shape of a call is
  kept, or extended without changing any existing field's meaning.

## Constraints

- No change to how a `Bash` call, or a hook's refusal (`_hook_refused()`), is read.
- The capture file stays outside the repo; only the fixture built from it is committed.

## Open questions

- None.

## Approach

Rebuild the fixture from the capture, trimming each line to the fields the readers use plus the
new ones the real stream carries, and add a `tool_use` line for the refused call. In
`session_calls()`, note the ids a `permission_denied` event or a `non_execution_kind` names, and
give such a call a `why` that `_refused()` reads (or a field it checks), keeping the call's own
words visible; extend `_refused()`'s docstring and the module's *Refused runs* paragraph. Write the
failing test for the refused call first.
