---
id: 442
slug: split-the-factorys-questions-by-role-and-reason
tier: 2
impact: minor
stage: shipped
created: 2026-12-18
opened: 2026-12-18T05:38Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-07-12
depends_on:
serves: [O6]
origin: self
---

# 442 — Split the factory's questions by role and reason

## Problem

The retrospective's `autonomy.asked` (`_autonomy()` in `scripts/retro.py`, from
`factory_records.autonomy_counts()`) counts the questions a factory change put to the person: the
blocking decisions answered, the defaults kept or changed, and the looks seen or checked. It was
0.29 per change in the window to 2026-12-07, down from 1.09. It doesn't say which agent or round
raised each one, or why. So no one can tell which kinds of question are worth keeping and which
a better spec, a clearer policy or a narrower scope would have removed.

Half of that is already recorded and never read. Every ledger line in a change's `decisions.md`
names who raised it and in which round: `- [x] D1 (builder round 1, default): …`, matched by
`LEDGER_RE` in `plugins/factory/scripts/factory.py` and its copy in `scripts/factory_records.py`.
`autonomy_counts()` reads only the kind and the mark. The other half isn't recorded anywhere. A
`- DECISION: [blocking|default] …` line (`RAISED_RE`) carries no reason, so the ledger line
`decisions` files from it can't carry one either.

2026-11-22-42 asked for the factory's questions and its spurious stops to be read by stage and
reason. 290-spurious-stops-by-cause took the stops, and this change takes the questions.

## Outcome

- `retro`'s JSON gives `autonomy.asked` split two more ways, over the same questions it already
  counts:
  - by the role that raised each one (builder, each reviewer, the approver), with the round;
  - by a reason from a short fixed list, such as a spec gap, a policy call, scope or a version to
    approve.
  
  Each part carries its `n`, as every figure does. A question with no reason, which is every line
  filed before this change, counts as `unknown`, never as a guess.
- The report's Autonomy section says the same in a line or two. A test builds a fixture whose
  ledger holds lines from several roles and reasons, plus old lines with none, and checks the
  split.
- An agent can give its reason on a `- DECISION:` line, and `decisions` copies it onto the ledger
  line. A line with no reason reads exactly as it does today, in every reader:
  - `ask`,
  - `/sdlc-factory:decide`,
  - the landing's question,
  - `status`,
  - the board,
  - autopilot's `answer`.
- **Moves O6:** the retrospective can name the role and reason behind most of the questions the
  person answers. Its insight for the autonomy pillar can then recommend which kind to remove,
  rather than reporting a count.

## Adds or removes

It adds a reason to a decision line, the reading of the role and round the ledger already holds,
and two splits in the retro's figures. Nothing underneath would do this instead. The role and
round are recorded and unread, which is why this change reads them. Only the agent raising a
question knows why it asks, so the reason has to come from the agent's line. A reason inferred
later from the question's words would be a guess the retro then counts as fact.

## Affected

- **Area:** the factory's decision ledger, and the retrospective's autonomy figures.
- **Files & components:**
  - `plugins/factory/scripts/factory.py` (`RAISED_RE`, `LEDGER_RE`, `decisions`);
  - `scripts/factory_records.py` (`LEDGER_RE`'s copy, `autonomy_counts()`);
  - `scripts/retro.py` (`_autonomy()`, the report's Autonomy text, its scorecard);
  - the agent prompts that teach `- DECISION:` lines (`plugins/factory/agents/*.md`), and the
    factory README's ledger description;
  - tests in `tests/test_retro.py`, the factory's decision tests, and the pins in
    `tests/test_modules.py`.
- **Downstream:**
  - every reader of `decisions.md`: `ask`, `decide`, `land-check`'s question, `status`'s
    `needs you`, the board, autopilot's `answer`, and `session_edits()`;
  - the retro's JSON and report, which the `sdlc:insight` agents read;
  - hosts' committed ledgers, which a new reader must still read as they are.
- **Contracts:** the ledger line is read by core through `factory_records.py`'s pinned copies. A
  ledger a host already committed must read the same after this change, so the reason has to be
  optional and old lines must match unchanged. The retro's figures are always over their `n`, and
  are null, never 0, when it is 0.

## Constraints

- Old ledgers, in this repo's history and in hosts', parse exactly as before. Their questions
  count under reason `unknown`, and the total `asked` doesn't change.
- A reason never decides anything: no stop, hold, depth or landing signal reads it. It is for the
  retrospective alone.
- The reason list is small and fixed. A free-text reason would split into as many kinds as there
  are questions.
- The retrospective stays read-only but for its report. It reads ledgers from the history it
  already walks and runs nothing new.

## Open questions

- ~~Which reasons make the list, and what does each mean? Is a reviewer's disagreement with the
  builder another?~~ Resolved: spec R2, `spec`, `policy`, `scope` and `version`, any other word
  filed as `other`; a reviewer's disagreement is no reason, `by_role` shows it.
- ~~Where does the reason go on the line so that every current reader still matches it?~~
  Resolved: spec R1 and R3, inside the decision line's brackets (`[blocking: spec]`), filed as
  an indented `- REASON:` line under the ledger line, which stays as it is.
- ~~Do looks, which the approver files from its escalation reasons, get a reason?~~ Resolved:
  spec R7, no; a look counts under reason `look`.
- ~~Is a split by round worth reporting, or only by role?~~ Resolved: spec R7 and R9, both, the
  round as `first` against `later`.
