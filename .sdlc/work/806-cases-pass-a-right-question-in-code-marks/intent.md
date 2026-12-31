---
id: 806
slug: cases-pass-a-right-question-in-code-marks
tier: 1
impact: none
stage: shipped
created: 2026-12-31
opened: 2026-12-31T12:10Z
updated: 2026-12-31
shipped: 2026-12-31
idea: 2026-12-31-67
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-31-67]
---

# 806 — The skills' cases pass a right reply however its paths are marked

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The skills' cases (`evals/`) fail some replies that say the right thing, over how they are written
(`2026-12-31-67`).

- **A path in code marks fails the case.** Five cases (`spec`, `idea`, `idea-groom`, `ship`,
  `ship-behaviour`) match the question a skill ends on with a regex that takes its path only as plain
  text. In the full run of 2026-12-31 `spec` failed on two of its three runs, and each had asked the
  right question, its path in code marks: ``Write this as `.sdlc/work/002-draft-titles/spec.md`, advance
  the change to stage: design``.
- **Four more cases have the same gap.** `close`, `intent` and `intent-product` match a change's name
  as plain text in the same way (``Close `001-reopen-drafts`: …``), and `ship-open-finding` a finding's
  id. None failed on it in that run.
- **The `setup` case takes one wording.** It looks for `set up`, so a run that said "Setup is already
  complete" failed. The same pattern passes a reply saying the repo is *not* set up, which is wrong.

A failure like this sends a person to read a paid run that went right, and hides one that went wrong.

## Outcome

- Each of the nine question graders passes its skill's question whether its path, change name, seed or
  finding id, stage or branch is plain or in code marks.
- Each still fails a wrong question: another path or change, another stage, or a different question.
- The `setup` grader passes "the repo is set up", "already set up" and "Setup is already complete", and
  fails a reply saying the repo isn't set up or its setup isn't complete.
- `./check.sh` proves all of it with no paid run: a grader that rejects its own skill's question, plain
  or marked, fails the gate.
- **Moves O6:** a full run of the cases fails only on a reply that is wrong, so its result can be taken
  as it stands.

## Adds or removes

It loosens nine patterns and tightens one, and adds the tests that hold them. Telling the skills never
to mark a path would add a rule to each to suit a test, and a marked path reads better. A judge model in
place of the regex would cost money on each run and give a less certain answer.

## Affected

- **Area:** the skills' cases, and their offline tests.
- **Files & components:** `evals/{spec,idea,idea-groom,ship,ship-behaviour,ship-open-finding,close,intent,intent-product}/graders/asks-the-question.md`,
  `evals/setup/graders/says-set-up.md`, `tests/test_evals.py`.
- **Downstream:** whoever reads a run of the cases before a release or a landing. No host gets these
  files' behaviour: a host's own suite is its own.
- **Contracts:** `AGENTS.md`, *The skills' cases*: graders check outcomes, and what breaks a case fails
  the gate, not a paid run.

## Constraints

- No skill's text changes, and no question it asks.
- Graders stay `regex` over `last_message`, matching the same in JavaScript, which the eval runs, as in
  Python, which the tests run.
- `never-…` graders, scores, the number of runs and the cases' fixtures stay as they are.
- The gate runs no case: it reads saved text alone.

## Open questions

None.

## Approach

- **The patterns.** In each of the nine, allow an optional code mark on either side of each marked-up
  part (path, change name, seed or finding id, stage, branch) and leave the rest of the pattern as it is. Loosen
  nothing else: the words, the path and the change stay literal.
- **Setup.** Match a statement that the setup is done (`is set up`, `already set up`, `setup is complete`
  with an optional `already`), so "isn't set up", "not set up yet" and "setup isn't complete" fail.
- **The tests**, in `tests/test_evals.py`. One test runs over the nine cases with a table of replies
  per case: the question plain, the question marked, and wrong ones (another path or change, another
  stage, another question). Where the skill's own text holds the question, take the wording from the
  skill, as `test_the_idea_case_passes_both_filing_questions` does, so a reworded question fails the
  gate. Another does the same for `setup`, with both wrong replies above. Each marked reply fails on the
  patterns as they are now.
- **After landing**, a person may rerun the `spec` case, about $1, to see it on a live reply. Nothing
  waits on that.
