---
id: 582
slug: cite-only-unpiped-runs
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T01:06Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-9
depends_on:
serves: [O3]
origin: self
---

# 582 — The builder cites only commands whose last run was unpiped

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The evidence check refuses a citation whose command ran only inside a pipe: behind `| tail` a red
pytest exits 0, so the exit can't be read (`CITED_PART_RUN`, `plugins/factory/scripts/evidence.py`;
mend cause `part-run`). Each refusal costs the builder a mend turn. 573 (landed 2026-12-25) tried
to cut these with a fact in the Evidence section of `plugins/factory/agents/builder.md` and
`resolver.md`: the record keeps each command's exit and last 20 lines, "so a `| tail` or `| head`
adds nothing to your evidence and hides the exit".

It didn't. 579's builder, started 2026-12-26 after 573 landed, piped about 61 of its 106 Bash
calls and cited six commands it had run only through a pipe, and needed a mend. Two reasons, from
its transcript: the builder pipes to keep its own context small, which the record (the script's,
never seen by the builder) doesn't help with, so "adds nothing to your evidence" answers a motive
it doesn't have; and the sentence is read when the report is written, after the runs were made, so
it looks back at runs the builder can no longer change.

## Outcome

- The Evidence section of `builder.md` and `resolver.md` tells the agent, at the moment it writes
  its citations, to cite a command only if its last run was unpiped, and to rerun any that wasn't,
  unpiped, before citing it. Pipes stay free while it works.
- Fewer mends with cause `part-run` over the next builds (`runs/mend-causes`, counted by the
  retrospective's mends by cause). If they don't fall, `pipefail` in the agent's shell is the
  fallback, as a seed of its own.
- **Moves O3:** a build that ends needing no mend for a piped citation has one stop fewer.

## Adds or removes

Replaces one sentence with another in two agent prompts; adds no mechanism. It is a prescription
(an instruction of how to run a command), where 550 R15 and 563 kept these prompts to facts: the
fact alone was tried by 573 and didn't change the habit (579, above), and the instruction is the
one the mend already gives (`CITED_PART_RUN`'s own words, "run it unpiped"), moved to before the
refusal instead of after it. Removing something instead: dropping the evidence check's refusal of
piped runs would let a red behind `| tail` pass as green, which the check exists to stop.

## Approach

- In `plugins/factory/agents/builder.md` and `plugins/factory/agents/resolver.md`, rewrite the
  `**End it with `## Evidence`:**` paragraph's middle: keep "cite each command your claims rest on,
  as `$ <command>`, and cite a green run" and the record's fact (exit and last `EVIDENCE_TAIL`
  lines), then say: cite a command only if its last run was unpiped and stood on its own (not
  before a `;`); before citing one you ran through a pipe, run it again unpiped and cite that run.
  Keep the negated-citation sentence.
- Update `CITES_GREEN` in `tests/test_evidence_record.py` to the new paragraph and its docstring
  (573's line), so `test_the_evidence_prompts_ask_for_citations` pins it in both prompts; the
  `EVIDENCE_TAIL` assertion stays.
- Leave `evidence.py`'s refusal words, the mend prompt and the behaviour reviewer's prose evidence
  as they are.
- Check: `uv run --group dev pytest -q tests/test_evidence_record.py`, `./check.sh`.

## Open questions

- Should the paragraph still mention `set -o pipefail` as a way to cite a piped run? Recommended:
  no; one instruction is easier to follow, and the refusal's own words still name it.
