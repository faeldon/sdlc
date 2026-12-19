---
id: 471
slug: answered-escalation-reads-ready
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T13:09Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-29
depends_on: []
serves: [O3]
origin: self
fixes: [2026-12-19-29]
---

# 471 — A reviewer's "no finding" files nothing, and an escalation whose every reason is answered reads as ready to land

## Problem

**An escalation with nothing left to decide still sits under Needs you (2026-12-19-29).** In
465's run the ux reviewer wrote `- FINDING: none.` to say it had nothing to report.
`raised_findings()` (`plugins/factory/scripts/factory.py`) reads any text after `- FINDING:`
(`FINDING_RE`), so `decisions` filed it as ledger line D1, `(ux round 1, finding): none.` The
approver then saw an unticked ledger line and escalated on it. The person answered D1 `seen`
(`tell`), and the approver, resumed by its mend, escalated again on the same line, now as
`- ESCALATED: D1: …`.

The board and `status` then put 465 under Needs you with `needs you: read the escalation`,
though `ask 465` listed no item. `needs_of()` (`scripts/sdlc.py`) reads only the approver's
`gate` and `look` reasons (`factory_records.reading()` drops a `D<n>` reason, which names a ledger
line) and counts ledger lines without the finding lines, so an ESCALATE whose only reason is a
ticked finding has no reason and no ledger line left, and falls through to "read the
escalation". The card stays out of Ready until the change lands.

## Outcome

- A `- FINDING:` whose text is only `none` (any case, with or without a full stop or a dash) or
  nothing is no finding: `decisions` files no ledger line for it, and `verdicts` lists none.
- An ESCALATE whose `- ESCALATED:` reasons all name ledger lines (`D<n>`) that are ticked, with no
  other open line, look, gate reason or Reconsider section, reads as having nothing left for the
  person: `needs_of()` gives no "read the escalation", so `column()` puts the card under Ready and
  `status` under `■ Ready`, as for an escalation whose every question was answered. An ESCALATE
  with no reason at all, or naming a `D<n>` still open or missing from the ledger, still reads as
  needing the person.
- The approver's prompt says a ledger line already ticked is answered and is no reason to
  escalate, so a resumed approver doesn't repeat it.
- Tests cover each: `none`, `None.`, `- none` and empty filed as nothing, a real finding still
  filed; an ESCALATE on a ticked finding read as ready on the board and in `status`, one on an
  open line still needing the person; and the copies the tests pin.

## Adds or removes

Removes a false finding and a false Needs you. It adds no record, key or step: `reading()` keeps
the `D<n>` it already parses, and `needs_of()` reads it.

## Approach

In `raised_findings()`, skip a finding whose text, stripped of punctuation and case, is `none` or
empty. In `factory_records.reading()`, keep the `D<n>` reasons it reads (today dropped as not a
look) as `refs`, and give `needs_of()` whether each is ticked in the ledger (the reading already
has the ledger's lines). In `needs_of()`, the "read the escalation" fallback no longer fires when
`reasons` is empty but every `D<n>` ref is ticked and nothing else is open. `approver.md`, as
465 left it, gets one sentence where it lists what escalates: a ticked line is answered, and no
reason. Tests in `tests/test_board.py`,
`tests/test_sdlc.py` and the factory's decision tests.

## Constraints

- `verdicts` decides from the rounds alone; nothing here makes it read a new file.
- `factory_records.py`'s copies of `factory.py`'s parsing stay pinned (`tests/test_modules.py`).
- A ledger written before this change still reads: an old `finding` line `none.` already ticked
  stays as it is.
- The approver's prompt is the only agent text that changes.

## Open questions

- Should an approver reason naming a ticked `D<n>` be refused as unread by `verdicts`, so the run
  mends it, rather than only read as ready afterwards? This change takes the reading only.
