---
id: 249
slug: cited-part-of-a-command
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T06:16Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-24]
reworks: [244]
serves: [O3]
origin: self
---

# 249 — Count a cited part of a piped or chained command as run

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`evidence_problems()` (`plugins/factory/scripts/factory.py:2070`, added by 244) looks each command a
reply's `## Evidence` cites up by its exact `_command_key()` among the calls the session's own
record holds. Agents routinely cite one part of what they ran: `grep -n "…" autopilot.py` for the
call `grep -n "…" autopilot.py | head -30`, `ruff check …` for `ruff check … && ruff format
--check … && git status --short`, `cat …/round-2.gate.md` for `cat …gate.md | head -12; ls …`. Each
is reported "the session never ran it", though the message itself lists the call that ran it. On
2026-12-04 this happened four times, three of them on 248 (its round-1 builder, its round-1 and
round-2 behaviour checks); the last stopped 248 with `way: rerun` after its one mend, with every
reviewer of both rounds passing (bug 2026-12-04-24).

## Outcome

- A command cited in `## Evidence` counts as run when it is one stage of a `|` pipeline, or one
  command of a `;`, `&&` or `||` chain, in a call the session ran.
- Tests cover each shape, and a part that appears in no call is still "never ran it"; 248's
  round-2 `behaviour.md`, rerun through `verdicts`, reports no evidence problem.
- A cited part is never given a better exit than the session knows it had: for the builder and the
  resolver, a cited part of a call whose exit doesn't tell for that part is still refused, as
  today.
- **Moves O3:** a factory run whose work passed doesn't stop on how an agent wrote down what it ran.

## Affected

- `plugins/factory/scripts/factory.py`: `evidence_problems()`, and a helper that splits a call into
  its parts.
- `tests/test_factory_depth.py` (or wherever 244's evidence tests live).
- Read by every builder report, behaviour check and resolver reply the factory judges, in every
  host.

## Constraints

- The evidence is still judged against the session's own record, never the reply's `exit:` lines
  (244).
- A failed command must not pass behind a pipeline: `pytest … | tail` exits 0 when pytest failed.
  For `RUNS_THE_CHANGE` roles, a cited part is accepted only when the call's exit is that part's:
  the last stage of a pipeline, or any command of an `&&` chain that exited 0 as a whole.
- Splitting respects quotes: a `|` inside `grep "a\|b"` is not a split point.
- The no-record fallback (`read_evidence()`) is unchanged.

## Approach

Add a helper that splits a call's command into its parts at unquoted `|`, `;`, `&&` and `||`
(`shlex` tokenising, falling back to the whole command when it can't tokenise). In
`evidence_problems()`, when a cited key matches no call, look for a call one of whose parts has
that key. For roles outside `RUNS_THE_CHANGE` such a match counts as run. For the builder and the
resolver it counts only where the call's exit speaks for that part (the last part of a pipeline, or
the only part, or any part of an all-`&&` chain that exited 0); otherwise it is refused with a new
message saying why ("ran only as part of `…`, whose exit doesn't tell for it: run it on its own").
Tests for each shape, the quoted `|`, and the failed-pipeline case, with 248's round-2
`behaviour.md` as the fixture to check against.

## Open questions

- Should a behaviour check's or reviewer's cited `pytest …` inside `pytest … | tail` count, when
  its exit can't be known? The draft says yes, since only `RUNS_THE_CHANGE` roles are judged on
  exit today.
- Should the builder's prompt also ask it to cite the call exactly as it ran? Belt and braces, but
  each prompt line costs every run.
