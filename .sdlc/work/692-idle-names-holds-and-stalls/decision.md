DECISION: READY

**Why:** Every requirement is built, and each has a test that fails without it. The builder broke each guarded behaviour on purpose and saw its test fail. All five reviewers returned `VERDICT: PASS`, and the round gate passed. The intent's 135-change target holds: `rest` falls to 4% of today's, against a target of under a quarter. The behaviour reviewer re-ran the builder's measurement and got the same figures.

## Open items
- code: `hold_spans()` returns `[]` for a plain hold with no later run start, so the result is `idle_hold=0` rather than no field (nit, `scripts/run_records.py:3379`).
- test: `test_idle_waits_read_a_holds_span` has no case for an unreadable `RELEASED:` beside a readable `SINCE:` (nit).
- docs: two lines in `docs/REFERENCE.md` (3855 and 3861) run past the wrap width (nits).

All four are already marked `minor` in `findings.md`. None is Critical or High, and none blocks the landing.

## Decisions to confirm
No blocking decision and no open default. D1 and D2 are `finding` lines, so each is shown at the landing and neither is a reason to escalate.

## What the person should see at the landing
- SHOWN: D1 — the builder's 5,648-minute stall figure leaves out dialog waits (`asked`), so some dialog time may be counted as stall.
- SHOWN: D2 — the hold total is 3,209 minutes over 12 changes, not the intent's 4,060. Most holds were released before the change's first run, so that time falls in `queued` and the idle split never sees it.
- SHOWN: four existing close fixtures now carry `idle_stall=0`. Every other field in them is unchanged, which is the check that older causes keep their seconds.
- SHOWN: the 135-change measurement is a one-time script in `/tmp`. The builder ran it and the behaviour reviewer re-ran it, and it is not kept as a test, as the intent asked.

## For the person at ship
- Look first at `scripts/metrics.py`: `idle_split()` and the order in which causes claim time (existing causes, then hold, then stall, then `rest`).
- Then `scripts/run_records.py`: `hold_spans()` and `idle_waits()`.
- Then `scripts/closing.py`: `_idle_split()`. A failure there is caught, so a close never fails on it.
- The trailer format in `metrics.py`'s docstring is extended, never redefined. Older `Close` commits are still read as split by the causes they carry, never as a hold or stall of 0.
- No published interface the person hasn't approved is touched.

- IMPACT: minor — a holder of the previous release can newly see, in `Sdlc-Lead` and the retrospective, how much idle time was a hold and how much was a stall. Nothing they already read changes.

`notes.md` doesn't exist, so there are no undone items.
