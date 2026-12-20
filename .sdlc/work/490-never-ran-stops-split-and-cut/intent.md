---
id: 490
slug: never-ran-stops-split-and-cut
tier: 2
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-20T07:49Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-7
depends_on:
serves: [O3]
origin: self
---

# 490 — Find why the behaviour check and the builder stop as "never ran", and cut the commonest cause

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The evidence check's "never ran" refusal (`CITED_NEVER_RAN`, `plugins/factory/scripts/evidence.py`)
is still the commonest spurious stop: the retrospective of 2026-12-20 counted 47 of the window's
78 spurious stops, across 57 of 117 changes, 0.67 per change. Each one costs a mend, a resumed or
fresh agent session, before the run can go on. This session alone saw two: 485's behaviour check
cited `uv run --group dev pytest tests/test_prompts.py -q -n 1 2>&1 | tail -5`, and 487's builder
cited a combined `ruff format && ruff check && pytest` chain, neither of which the session ran as
written.

Why they happen can't be read from the repo. A change's records keep only the cause
(`runs/mend-causes`: `builder 1 never-run`) and the mended reply, which is written over the one
refused. The citation that was refused, and the calls the session did run, are in the mend prompt
alone, which lives only in the agent session's local transcript. Read from the transcripts on this
machine (changes 341 to 487), there are 54 refused citations across 47 changes:

- **The behaviour check: 40.** In 23 of them the prompt named no call near the cited one, and in 8
  more the nearest call was a different command. So most are a command the session never ran in
  any form, often a whole script or a `cd <path-to-clone> && …` line composed for the reply. Only
  9 were the same command with other arguments, a pipe or a chain.
- **The builder: 14.** 9 were the same command spelled otherwise: a `ruff && ruff && pytest` chain
  cited where it ran the parts, or a `| tail` dropped or added. 5 were a command it hadn't run.

The figures give causes and roles apart, and no record lets the next retrospective count shapes,
so M33 can't be steered from history.

## Outcome

- A never-ran refusal leaves, in the change's committed records, the cited command and the calls
  the session ran that the refusal named, so the split above is read from history by a command,
  not from one machine's transcripts.
- The commonest shape found is no longer a stop. Either the behaviour check no longer cites
  commands it didn't run, or the check reads what it did run. Same for the builder's re-spelled
  chains, where that is the commonest.
- The next retrospective's spurious-stops line can say never-ran by role and by shape, and M33's
  bar (spurious stops under 0.3 per change, never ran under a third of them) can be judged.

## Adds or removes

It adds a record of each refused citation, and either a prompt rule or a matching rule for the
commonest shape. Removing something underneath would not do instead. The check has to stay: it is
what keeps a reply's evidence true (292). What can go is the gap between what an agent ran and what
it cites, and that gap is mostly the agent's to close.

## Affected

- **Area:** the factory's evidence check, its agents' prompts, and the retrospective's stop figures.
- **Files & components:** `plugins/factory/scripts/evidence.py`, `plugins/factory/scripts/factory.py`
  (`agent`'s mend and the records it writes), `scripts/factory_records.py`, `scripts/retro.py`, the
  prompts of the builder and `reviewer-behaviour`, and their tests.
- **Downstream:** every factory run's builder and behaviour check, and `/sdlc:retro`'s
  spurious-stops figures.
- **Contracts:** the evidence check judges a citation only against the session's own record,
  never the reply's `exit:` lines (244, 292). A record is vouched and never edited. The core's
  copies of a run's records live in `scripts/factory_records.py` alone, pinned by tests.

## Constraints

- A citation the session didn't run is still refused: nothing here lets unrun evidence through.
- No transcript outside the change's own records is read by the script.

## Open questions

- ~~Which fix for the behaviour check's commonest shape: a prompt rule (cite only a call made in
  this session, never a command composed for the person), the script giving the agent its own
  recorded calls to cite from, or both?~~ Resolved: the prompt rule (spec R11); the calls are
  recorded only after a session ends, so the script can't give them to its first reply.
- ~~Does the record of a refused citation go in `runs/mend-causes`' line, or a file of its own beside
  the evidence record?~~ Resolved: a file of its own, `runs/never-ran.jsonl` (spec R1), so
  `runs/mend-causes`' format keeps its meaning.
