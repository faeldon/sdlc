---
id: 613
slug: comments-only-where-code-cant-say
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T13:25Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-25-7
depends_on: []
serves: none
origin: self
---

# 613 — The builder writes a comment only where the code can't say it

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The factory's builder adds comments freely, and nothing asks whether each one is needed. On
2026-12-25 the last 20 landed changes had added 315 comment lines, 17% of them citing a change, a
requirement or a URL. Many restate what the code or its docstring already says, narrate history
("added for 490"), or justify a shortcut, which belongs in a `DECISION` line or `notes.md` where the
person sees it. A comment that restates the code goes stale when the code changes, and the reader
of a later change has to work out which of the two is true.

`agents/builder.md` says nothing about when to write a comment, and `agents/reviewer-code.md`'s
readability pass doesn't ask for one to be removed. No tool can judge whether a comment is needed:
a grep for excuse wording found one hit in the repo, a false positive. So the rule has to be
prose, in the two prompts.

## Outcome

- `agents/builder.md` says the builder writes a comment only where the code can't say it, and names
  what that allows: an external reference (a URL, an upstream bug), a constraint the code can't
  show (platform, performance, an invariant held elsewhere), or a pointer to the requirement that
  sets it. It names what it doesn't allow: restating the code or a docstring, history or narration,
  and a shortcut's justification, which is a `DECISION` line or a note instead.
- `agents/reviewer-code.md`'s readability pass asks for each comment the change adds that the rule
  doesn't allow to be removed, as a `CHANGE` line, so it goes back to rework and is removed in the
  change, never filed as a nit. Only comments the change adds are judged; existing ones are left.
- A test in the factory's agent-prompt tests pins both: the builder's prompt names the three kinds
  allowed, and the code reviewer's names the check and that it judges only added comments.
- `./check.sh` passes.

## Adds or removes

It adds one rule to each of two prompts and a test. This is a prescription, and nothing else could
do it: whether a comment is needed is a judgement no grep or linter makes, as the seed's search
showed. Nothing underneath could be removed instead.

## Affected

- **Area:** the factory's builder and code reviewer.
- **Files & components:** `plugins/factory/agents/builder.md`, `plugins/factory/agents/reviewer-code.md`,
  and the factory's tests of its agents' prompts.
- **Downstream:** every factory build from the next one on; changes built by hand are untouched.
- **Contracts:** a factory agent's prompt and what its reply is read for; no reply shape changes.

## Constraints

- Keep each addition short: a few lines in the builder's prompt, one check in the code reviewer's
  readability pass. The builder's prompt is already about 24,600 bytes.
- No new reply line, verdict or mend cause: an unneeded comment is an ordinary `CHANGE`.
- The rule never asks a later change to remove comments it didn't add.

## Open questions

None.

## Approach

In `agents/builder.md`, where it says how to write code (beside its rule against burying a
decision in a comment), add the rule: the three kinds allowed, the three not, and that a shortcut's
reason is a `DECISION` line or a note. In `agents/reviewer-code.md`'s readability pass, add the
check: each comment the diff adds that isn't one of the three kinds is a `CHANGE` line asking for it
to be removed. Pin both with a test beside the existing tests of these prompts' wording.
