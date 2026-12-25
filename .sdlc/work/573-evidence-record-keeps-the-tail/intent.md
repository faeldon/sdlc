---
id: 573
slug: evidence-record-keeps-the-tail
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-25T10:35Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-18
depends_on:
serves: [O5]
origin: self
---

# 573 — Tell the builder the evidence record already keeps each command's tail

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Builders cite commands they ran piped into `tail`, `head` or `grep`, so the evidence check
(`plugins/factory/scripts/evidence.py`, `_wrong()`) rightly refuses them: a pipe's exit is its last
stage's, and a red pytest behind `| tail` exits 0. On 2026-12-25, 568's round-1 report had five
such citations and 570's eleven. Each refusal stops the round for a mend, and a citation the mend
misses stops it for a paid reask: 568's reask reran the full `./check.sh` here, holding 10 of the
machine's 18 slots, only to cite it unpiped, though its first run's pass was already the round's
gate.

`builder.md` and `resolver.md` give half the fact, in the same pinned paragraph: "The script reads
each exit from your session; behind a pipe or before a `;` it can't." They don't say that the
record already keeps each call's real exit and its output's last 20 lines (`EVIDENCE_TAIL`), so a
pipe adds nothing to the evidence, nor that a pipeline under `set -o pipefail` in the same call
tells its exit, which the judge already reads (`_pipefail()`, 263).

## Outcome

- `builder.md`'s and `resolver.md`'s evidence paragraph says both facts, in the agents' words:
  the record keeps each command's exit and its last 20 lines of output, so a `| tail` or `| head`
  adds nothing to the evidence and hides the exit; and a pipeline's exit is its last stage's
  unless `set -o pipefail` is on in the same call.
- No rule, check, step or code changes: the judge reads exactly as today.
- **Moves O5:** fewer rounds stop for a mend or a paid reask on a piped citation, read at the next
  retrospective from the pipe refusals (`SHAPE_PIPE`, 490).

## Adds or removes

It adds one sentence of fact to a paragraph two agents share. Loosening the check to accept a pipe
was turned down (it would pass a red command behind `| tail`), and so was a one-line exit summary
printed by `check` or the test runners, a mechanism working around a missing fact.

## Affected

- **Area:** the factory's agent prompts.
- **Files & components:** `plugins/factory/agents/builder.md` and `plugins/factory/agents/resolver.md`
  (*End it with `## Evidence`*), and `tests/test_evidence_record.py`'s `CITES_GREEN`, which pins the
  paragraph in both.
- **Downstream:** the builder's and resolver's sessions; nothing a host configures or reads.
- **Contracts:** the evidence check's rules are said once, in `evidence.py`'s docstring; the prompt
  states what the record does and how a call's exit is read, never a rule of its own.

## Constraints

- The sentence must be true of `evidence.py` as it is: the tail is `EVIDENCE_TAIL` lines, and
  `pipefail` counts only when set in the same call and not turned off since.
- `tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations` keeps both prompts'
  paragraphs the same.

## Open questions

- Does the fact reach the motive? A builder pipes to keep its own view short, and the record's tail
  doesn't shorten that; the `pipefail` half does, which is why it is said too. The next
  retrospective's pipe refusals say whether it worked; if `factory.py check` citations still fail,
  the fallback in the notes (the judge reading `check`'s exit from 559's ledger row) is the next
  step.

## Approach

Rewrite the paragraph's second sentence in `builder.md` and `resolver.md` alike, e.g.: "The script
reads each exit from your session, and its record keeps each command's exit and last 20 lines of
output, so a `| tail` or `| head` adds nothing to your evidence; behind a pipe the exit is the last
stage's, unless `set -o pipefail` is on in the same call, and before a `;` it can't be read." Update
`CITES_GREEN` in `tests/test_evidence_record.py` to the new paragraph, and check the wording against
`EVIDENCE_TAIL` and `_pipefail()` as they stand.
