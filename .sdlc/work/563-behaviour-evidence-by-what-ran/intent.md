---
id: 563
slug: behaviour-evidence-by-what-ran
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-24T23:50Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-25-5
depends_on:
serves: [O3, O7]
origin: self
---

# 563 — The behaviour check's evidence is what its session ran, not how it cites it

## Problem

The behaviour reviewer is the one reviewer that owes evidence (`RUNS_THE_CHANGE` in
`plugins/factory/scripts/evidence.py`), and `_judged()` holds its reply to the same citation rules as
the builder's: every `$ <command>` line in its `## Evidence` is parsed by `cited_commands()` and
matched against the session's evidence record, and a reply whose section yields no such line stops
the change with "`## Evidence` cites no command". `cited_commands()` reads only a line that starts
with `$ ` once trimmed.

On 2026-12-25 the behaviour reviewers of 560 and 561 both wrote their evidence as list items,
`` - `$ uv run --quiet --script scripts/sdlc.py tune > /tmp/tune561.json` — exit 0, 31768 bytes ``,
a fair reading of `agents/reviewer-behaviour.md`'s "cite each command your verdict rests on, as
`$ <command>`". Their records show each session ran those commands. Both changes stopped; the mend
kept the same shape, so both stopped again, now owing a paid reask that may stop the same way. 553's
and 559's behaviour reviewers passed the same day, so it turns on which form a session picks.

The direction doc revised M33 into M36 because reading one more citation shape after each stop
didn't hold: spurious stops rose to 0.81 per change. 550 matched citations by what ran, but kept the
parse that finds them. For the behaviour check the citations guard little: its failing command is a
finding, never a stop (`_wrong()`), and the script already holds what the session ran, read from its
own stream and vouched.

## Outcome

- A behaviour check's reply (`RUNS_THE_CHANGE`, at a build round, a landing round or a patch round)
  is judged by its evidence record alone: it passes when the record is one the script wrote and
  vouched, and its latest run holds at least one call that started (not refused by the harness)
  and gave an exit. Its `## Evidence` lines are never parsed, so no shape of citation stops it.
- A behaviour check whose record is missing, unvouched, unrecorded, or whose latest run holds no
  started call with an exit still stops, as a mend, in words naming what's missing
  ("its session ran no command").
- The builder's and the resolver's evidence is judged exactly as today: citations parsed and
  matched, a red or exit-less run a problem. Their tests pass unchanged.
- `agents/reviewer-behaviour.md` asks for an `## Evidence` section saying what was run and what it
  showed, for the approver and the person to read, with no citation syntax, and the mend's words
  for the behaviour role say what the script now checks.
- Replaying 560's and 561's round-1 behaviour replies, and every behaviour reply with a vouched
  record in history, through the new judge gives no evidence problem where the session ran a
  command.
- **Moves O3:** behaviour checks stop no change on how a citation is written; the next
  retrospective's spurious-stop rate falls.
- **Moves O7:** the behaviour role's citation rules and the prompt text that served them go.

## Adds or removes

Removes: the citation parse and the never-ran matching for the behaviour role, and the prompt's
citation instruction for it. Adds one small check in their place, that the vouched record holds a
started call with an exit, since without it a behaviour reviewer could pass having run nothing.
Removing something underneath instead (the evidence record) would lose the one fact the script
trusts.

## Affected

- **Area:** the factory's evidence check.
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_judged()`, its docstring, the
  behaviour role's problem words), `plugins/factory/scripts/factory.py` (the mend's words for the
  behaviour role, `mend_causes()` where it reads the refusal words back),
  `plugins/factory/agents/reviewer-behaviour.md`, `plugins/factory/README.md` and
  `docs/REFERENCE.md` where they say how a behaviour check's evidence is judged, and the evidence
  judge's tests in `tests/test_evidence_record.py` and `tests/test_factory_agent.py`.
- **Downstream:** every factory run's behaviour check, at build, landing and patch rounds;
  `runs/never-ran.jsonl`, which gets no more behaviour findings, and the retrospective that counts
  them.
- **Contracts:** none of AGENTS.md's invariants. The evidence record, its vouching and the records
  ledger are unchanged.

## Constraints

- No guard on the builder or the resolver loosens.
- The record stays the one source: a behaviour reply is never passed on its own lines, and an
  unvouched or missing record still stops it.
- A behaviour check's failing command stays a finding, never a stop.

## Open questions

- ~~Does the behaviour reply still need an `## Evidence` heading?~~ Resolved: the prompt still asks
  for it, as prose for readers, but the script no longer stops a reply for lacking it; the record is
  the evidence.

## Approach

In `_judged()`, branch on `role in RUNS_THE_CHANGE` after the record checks (no record, unvouched,
unrecorded, which stay): read the record's latest run, and return one problem when it holds no call
that started and gave an exit, else none, without calling `cited_commands()`. Name the new problem's
words once beside `EVIDENCE_CITES_NOTHING` and have `mend_causes()` read them back. Update the
module docstring's opening and *The judgement* to say the behaviour role is judged by its record
alone. Rewrite the `## Evidence` paragraph of `agents/reviewer-behaviour.md` and the behaviour mend's
words. Correct the README and REFERENCE lines that say a behaviour check's citations are matched.
Tests: a behaviour reply citing as list items with a record of runs passes; one with no `## Evidence`
and a record of runs passes; one whose record holds only refused calls, or none, stops; a builder
reply with the list-item shape still stops as today; and a replay of the committed behaviour replies
in history gives no problem where the session ran a command.
