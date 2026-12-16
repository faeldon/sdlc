---
id: 402
slug: evidence-reads-escapes-and-hook-refusals
tier: 1
impact: patch
stage: shipped
created: 2026-12-16
opened: 2026-12-16T12:18Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-16-13
depends_on:
serves: [O3]
origin: self
closes: [395]
fixes: [2026-12-16-13]
---

# 402 — The evidence check reads a backslash-escaped citation and a command a hook refused

## Problem

`evidence_problems()` in `plugins/factory/scripts/evidence.py` stopped a change for good although
every reviewer passed it (#395). It refused the behaviour reviewer's citations as "the session
never ran it" for two reasons, and its mend and its paid reask hit the same two, so the change went
to `way: hand` and was shipped by hand.

**A backslash-escaped citation matches nothing.** A citation is compared with the session's runs
of "that exact command, runs of whitespace aside" (`_command_key()`). The reviewer ran
`… -exec <task> {} \\;` inside a JSON string and cited it with each backslash doubled, as Markdown
escaping writes it. The doubled text matches no run. Every command holding `\;`, `\\`, `\n` or a
JSON-escaped quote is exposed, which covers most hook and guard tests, and each mend or reask
repeats the doubling.

**A command a hook refused can't be cited as refused.** A reviewer proving "the hook refuses this"
runs the command and sees a `PreToolUse` hook block it. The call never starts, so the check reads
it as never run, or as a run with no exit. The one piece of evidence for that claim is the one the
check can't accept.

## Outcome

- A citation that matches no run as written, but matches one once a single level of doubled
  backslashes (`\\` → `\`) is undone, is judged against that run. The fallback goes one way only,
  and a citation that matches as written is judged as it always was.
- A call a hook refused before it started is recorded with the hook's refusal as its result. A
  citation led by `! ` (the negation rule, 255) whose latest run the hook refused passes, since the
  claim is that it doesn't run. A plain citation of such a call is a problem that says a hook
  refused it, never "the session never ran it".
- The agents' briefs that ask for `## Evidence` say to cite each command as it was typed, in a
  fenced block, where backslashes are not escaped.
- Tests cover a doubled-backslash citation that passes, one that matches nothing either way, a
  hook-refused call under `! ` that passes, and the same call cited plainly with its new wording,
  using a captured stream of a real hook refusal as their fixture.
- `./check.sh` passes.
- **Moves O3:** a change every reviewer passed is no longer stopped for good by how its evidence
  was quoted.

## Affected

- **Area:** the factory's evidence check.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_command_key()` or the
  matching beside it, `_read_result()`, `_refused()` and the refusal wordings, the module
  docstring's rules), the agents whose replies end with `## Evidence`
  (`plugins/factory/agents/builder.md`, `reviewer-behaviour.md`, `resolver.md`), `tests/` for
  evidence, and a captured stream fixture under `tests/fixtures/`.
- **Downstream:** every factory build and landing, whose behaviour check, builder and resolver
  replies this judges; `factory.py`'s `mend_causes()`, which reads the refusal wordings back.
- **Contracts:** the evidence record is vouched and never rewritten (the change reads it
  differently, never edits it); the module docstring is where the rules are stated, once.

## Constraints

- Nothing an agent didn't run passes: the backslash fallback only matches runs that exist, and a
  hook refusal passes only a citation that claims the command fails.
- For the builder and the resolver, a hook-refused citation without `! ` stays a problem, as a red
  run does.
- `REFUSED_BEFORE_RUN` (the harness's own refusals, 322) keeps its meaning: a hook's refusal is
  told apart from it by the hook's own wording, read from a captured stream, never guessed.

## Open questions

- What exactly does a `PreToolUse` hook's block look like in the `stream-json` `tool_result`,
  as `session_calls()` reads it? The builder captures one and pins it as a fixture before matching
  it.

## Approach

In `evidence.py`, when a citation matches no run, try it once more with each `\\` read as `\`,
and judge it against that run if one exists. In `_read_result()`, recognise a hook's refusal by
the wording of a captured real one and record it with a `why` of its own (`HOOK_REFUSED`); in the
judgement, count such a call as a non-zero run for a `! ` citation, and give a plain citation of it
its own problem wording. State both rules in the module docstring, and tell `builder.md`,
`reviewer-behaviour.md` and `resolver.md` to cite in a fenced block as typed. Tests drive
`evidence_problems()` with a recorded stream holding both cases.
