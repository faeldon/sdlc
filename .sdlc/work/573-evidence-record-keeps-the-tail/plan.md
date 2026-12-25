---
id: 573
slug: evidence-record-keeps-the-tail
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 573 — Tell the builder the evidence record already keeps each command's tail · plan

> Written after reading `evidence.py` (`EVIDENCE_TAIL`, `_pipefail()`, `_piped()`, `_part_exit()`)
> and the paragraph both prompts share.

## Files to change

- `plugins/factory/agents/builder.md`: the second sentence of *End it with `## Evidence`* says
  the record keeps each command's exit and last 20 lines, so a `| tail` or `| head` adds nothing
  and hides the exit; a pipeline's exit is its last stage's unless `set -o pipefail` is on earlier
  in the same call; a command before a `;` can't be read.
- `plugins/factory/agents/resolver.md`: the same paragraph, word for word.
- `tests/test_evidence_record.py`: `CITES_GREEN` takes the new paragraph, and
  `test_the_evidence_prompts_ask_for_citations` checks the paragraph's line count against
  `factory.evidence.EVIDENCE_TAIL`, so a changed tail fails the test until the prompts follow.

No code changes: the judge reads as today.

## Work order

1. Change `CITES_GREEN` and add the `EVIDENCE_TAIL` check; run the test: red on both prompts.
2. Rewrite the paragraph in `builder.md` and `resolver.md`; the test goes green.

## Tests

- Approach (the paragraph in both prompts, true of `evidence.py`):
  `tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations`.

## Rollback

`git revert` undoes it all; nothing is written outside the repo.
