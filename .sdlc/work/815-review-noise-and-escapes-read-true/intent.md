---
id: 815
slug: review-noise-and-escapes-read-true
tier: 1
impact: patch
stage: shipped
created: 2027-01-01
opened: 2027-01-01T15:09Z
updated: 2027-01-01
shipped: 2027-01-01
idea: [2027-01-01-6, 2027-01-01-7]
depends_on:
serves: [O4]
origin: self
---

# 815 — A dropped finding says why, and escapes are dated by the change that caused them

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two of the retrospective's figures said things had got worse when they hadn't.

**Review noise.** Every important finding the arbiter drops is recorded as `wrong`, whatever the
arbiter said about it. In the `/code-review` trial's rounds the arbiter does say: it marks each drop
`minor`, `false` or `spec` (true, but against the spec), or as the same fault as another finding. Of
the 29 drops in the last 60 closed changes, 12 were marked minor, 11 against the spec, 3 the same as
another, and 3 false. All 29 were recorded as `wrong`. So the retrospective reads the code review as
mostly noise when about one drop in ten was.

**Escapes.** The scorecard counts an escaped bug in the window it was reported. In the last window
that read 0.78 per change, up from 0.06, and two of the report's own questions took it as quality
falling. 39 of those 40 bugs came from changes closed before the window. The same bugs by the window
their change closed in read 0.02. That rate is worked out already, but it is a sentence under the
table, not a row of the scorecard.

That second rate has a trap of its own. The report sets 0.02 against 0.10 for the window before, but
the older window has had longer for its bugs to turn up: counting fixed bugs alone, it had 6 when it
ended and has 8 now. The two are only comparable when each is counted as it stood at its own end.

## Outcome

- In a trial round, a finding the arbiter dropped is recorded in `findings.md` as `minor`,
  `intentional` or `wrong`, by its mark. A drop with no mark stays `wrong`, as now.
- The scorecard shows both escape rates as rows of their own, each saying how it is dated, and the
  questions that read the scorecard get both.
- The new row's last value and trend compare each window as it stood when it ended, so a window isn't
  read as better only because it is newer.
- No existing figure changes its value or its name.
- **Moves O4:** the next retrospective sets direction from a noise figure and an escape trend that
  mean what they say.

## Adds or removes

Adds one scorecard row, one figure behind it, and a note on the rows that count by report date. It
asks nothing new of the arbiter: the marks are there already. Across the last 160 closed changes only
2 drops had no mark, both before the trial, so asking for marks outside it isn't worth the prose.

## Affected

- **Area:** the factory's findings record, and the retrospective's scorecard.
- **Files & components:** `plugins/factory/scripts/factory.py` (`agent_findings()`, and
  `read_verified()` where it carries a mark), `scripts/retro.py` (`bugs_retro()`, the scorecard),
  their tests, `docs/REFERENCE.md`, and `plugins/factory/README.md` where it says what a drop is
  recorded as.
- **Downstream:** the retrospective, the change records and its insight agents. A host with no trial
  sees only the new row and the notes.
- **Contracts:** the words a finding can carry, and the scorecard rows the next retrospective reads
  back by name. Both are only added to.

## Constraints

- Findings already in history keep what they say. Nothing is rewritten.
- No disposition word is added, and `templates/findings.md` and its copy in `factory.py` stay as
  they are.
- The trial's own tally (`factory.py trial`) reads the marks, not the dispositions, and doesn't
  change.
- `skills/retro/SKILL.md` isn't edited: 2027-01-01-9's change is rewriting it.

## Open questions

None.

## Approach

**A drop's disposition.** `read_verified()` already checks each `code` answer's mark in a round with
a trial record, and `run_records.trial_marks()` reads them. `agent_findings()` picks the disposition
from the mark: `minor` stays `minor`, `spec` becomes `intentional`, `false` and no mark become
`wrong`. A drop marked the same as another (`same C<k>`) takes whatever that finding was given,
`fixed` included when it was kept. The reason is still the arbiter's. The same finding raised in two
rounds keeps one entry, as now.

**The fair comparison.** Beside `rate.by_close`'s `window` and `previous`, add `previous_at_end`: the
previous window's changes, and only those of their bugs reported before that window ended, by the
same dates that bound the windows. `previous` keeps its meaning, every such bug up to today.

**The scorecard.** Add a Quality headline row, `Escape rate, by closing window`, with `by_close`'s
`window` as its value, `previous_at_end` as its last and the trend between the two (`unknown` when
either window has fewer than `RATE_MIN_CHANGES`). Its note gives `previous` when it differs, as what
that window has come to since. `Escape rate` and the two `Escape rate, <way>` rows keep their names
and values, and each gains a note: `by report date; <k> of <n> from changes closed earlier`, with
each way's own counts, or nothing extra when there were no escapes.

The Quality, Autonomy and Tradeoffs questions get these rows already, since each bundle carries its
pillar's. Give Autonomy's bundle the new row too, so its escape rates are never read without it. The
sentence under the escapes table says which count it compares.

**Tests**, each seen failing first:

- each mark's disposition, a `same` of a kept finding and of a dropped one, a drop with no mark, and
  a round with no trial record unchanged;
- a bug reported after the previous window ended is in `previous` and not in `previous_at_end`;
- a window whose older bugs are all reported late gives `Escape rate` up and the new row not up;
- each note, and that every existing row's name, value, last and trend are as they were;
- the next retrospective reads the new row back from the report;
- each of the three bundles holds both rates.
