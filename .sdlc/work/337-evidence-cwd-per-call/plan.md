---
id: 337
slug: evidence-cwd-per-call
kind: plan
created: 2026-12-11
updated: 2026-12-11
---

# 337 — The evidence check knows where each call ran, and a reask that ran nothing is named · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/evidence.py`: `citations_digest()` (new), `record_runs()` (new),
  `CITED_COPIED` (new); `evidence_run_text()` / `write_evidence_record()` / `_record_evidence()`
  take an optional `replaced` and write `Replaced: <digest>` after `Task:`; `evidence_problems()`
  renames a never-ran problem to `CITED_COPIED` when the reply is copied (R7–R9). `_home_calls()`
  and a new `_inside()` for R1–R3 as D1 decided: a call that exited non-zero, every move home or
  inside the checkout, leaves the session at home. Docstring: *A copied reply* and *A move inside
  the checkout*.
- `plugins/factory/scripts/factory.py`: `cmd_agent()` reads the target's citations before the
  overwrite, for the mending tasks, and passes the digest to `_record_evidence()` (R6);
  `MEND_CAUSE_NAMES` gains `copied` before `other`, `MEND_MARKERS` maps `CITED_COPIED` before
  `CITED_NEVER_RAN` (R10).
- `scripts/factory_records.py`: `MEND_CAUSE_NAMES`'s copy (R10).
- `tests/test_evidence_record.py`: R6's reader test, R7–R9's copied tests, R1–R4's tests.
- `tests/test_factory_agent.py`: R6's `agent` test; `_stop()` gains a `copied` branch (R10).
- `tests/test_modules.py`: `EVIDENCE_NAMES` gains the new names.
- `tests/fixtures/evidence-327-behaviour.md` and `evidence-327-behaviour.evidence.md` (new):
  327's reply and record from `c8015fc5`, as committed (R4).
- `plugins/factory/README.md`, `docs/REFERENCE.md`: R11.

Reused, not re-derived: `cited_commands()`, `_command_key()`, `_expected_run()`, `_home_cd()`,
`_home_calls()`, `factory._placeholders()`.

## Work order

1. **R6, the record keeps what it replaced.** `citations_digest()`, the `Replaced:` header line
   through `_record_evidence()` → `write_evidence_record()` → `evidence_run_text()`, and
   `record_runs()`; `cmd_agent()` computes the digest from the target before it writes. Tested on
   its own: the line on a reask, none on a first review, and `read_evidence_record()` the same
   with or without it.
2. **R7–R9, the judge names a copied reply.** In `evidence_problems()`, after its loop: the
   latest run's `replaced` equals the reply's digest, and no call of the latest run's session ran
   any citation (whole, part, or a `cd` home's rest), so each never-ran problem reads
   `CITED_COPIED`. Every other problem as before.
3. **R10, the mend cause.** `copied` in both `MEND_CAUSE_NAMES`, `MEND_MARKERS`, `_stop()`'s
   branch, `EVIDENCE_NAMES`.
4. **R11 (copied half)**: docstring, README, REFERENCE.
5. **R1–R5, as D1 decided.** `_inside()` and the rule in `_home_calls()`; 327's fixture.

Round 1 built steps 1–4. `cmd_agent()` takes the digest where it reads the stop's causes, before
the session runs, not just before the write: the reply is read before the session can touch it.
Round 2 built step 5. R1 as built is D1's: only a call that exited non-zero keeps a move inside
the checkout from carrying; the same move exiting 0 takes the session away as before (305, 322).
D1 is read as about moves inside the checkout alone, the survey's scope, so a failed move outside
reads as before (the spec's *Ask first* boundary); raised as a default.

## Tests

- R6: `test_a_mending_session_records_what_it_replaced` (test_factory_agent.py);
  `test_a_replaced_line_changes_no_call_read` (test_evidence_record.py).
- R7: `test_a_copied_reply_is_named_copied`: 327's reask shape.
- R8: `test_a_reply_is_copied_only_when_its_session_ran_none_of_it`, one case per bullet.
- R9: `test_a_copied_reply_keeps_every_problem`.
- R10: `test_each_mend_cause_comes_from_its_own_stop[copied]`; `tests/test_modules.py`.
- R11: `checks.md`'s one check, each file on its own for `copied reply`, and the README and
  `evidence.py` for `inside the checkout`.
- R1, R2: `test_a_failed_call_s_move_inside_the_checkout_moves_nothing`.
- R3: `test_a_failed_call_s_move_away_still_leaves`.
- R4: `test_327_s_behaviour_check_reads_as_run`, from the fixtures.
- R5: the existing tests, unedited, in the gate.

## Rollback

`git revert` undoes all of it. Records written while it's in carry a `Replaced:` header line,
which the old reader skips (it reads nothing before a run's first `### Call`), so nothing written
needs undoing. `runs/mend-causes` lines naming `copied` read as `other` to an older retrospective
(`factory_records.py` maps an unknown name to `other`).

## Notes

### The survey (spec, Verification)

Every committed evidence record in history (377, the newest version of each path, git reads
only), each call whose last `cd` names a place inside the session's checkout other than the
checkout itself, and the calls after it: 140 such calls.

- **A call that exited non-zero moved nothing: 12 of 12.** Its next call ran at the checkout's
  root every time (246, 280, 303, 308, 309 ×2, 315, 326, 327 ×3, 328). 327's three are the
  stops the intent names: `cd <own>/.sdlc/work/327-… && cat …; ls checks.md spec.md` exits 1 on
  the missing `spec.md`.
- **A call that exited 0 carried its move in many records.** Builders: 250, 271, 273, 274 (`cd
  …/plugins/factory`, then `sed -n … scripts/factory.py`, `README.md`), 293, 301 (`…/scripts`,
  then `sed -n … factory.py`), 308 round 3 (`…/.sdlc/work/308-…`, then `cat spec.md plan.md`),
  319, 321 round 2 (`plugins/factory/agents`, output `../../../tests/…`). A behaviour check: 326
  round 1 (`cd .sdlc/work/326-…`, then `git diff HEAD -- ../../../plugins`).
- **And stayed in others.** Behaviour checks, each an absolute `cd <own>/.sdlc/work/<name> &&
  cat …` that exited 0, then a call reading root paths that found them: 315 land 3 (`sed -n …
  scripts/factory_records.py`), 332 round 2 (`git diff docs/REFERENCE.md …`, its diff printed),
  333 round 2 (`cat .sdlc/work/333-…/reviews/…`), 335 land 1.
- Most of the other 128 exit-0 calls are followed by a call with its own `cd` home, which tells
  nothing.

So R1 as written ("a move inside the checkout does not move the calls after it") is contradicted
by at least ten records, and a home-led citation of a command a builder ran in `plugins/factory`
would pass as run at home. The one rule no record contradicts is narrower: **a call that exited
non-zero leaves the session where it was**, which fits a harness that records the new directory
only after the command succeeds. It explains 327. This is D1, raised blocking.

### The window's never-ran stops (spec, Verification)

The changes closed between the retrospectives of 2026-12-07 and 2026-12-11 hold 50 `never-run`
lines in their `runs/mend-causes` (the retrospective counts 41 spurious stops, the mend and
reask of one stop counted by its own rule). Each line's stopped reply was overwritten by its
mend, so each is sorted from its record instead: the run the mend answered (the one before the
`mend` or `reask` run) and the mend's own session (git reads only):

| Cause, read from the stopped run | Lines |
|---|---|
| A failed call's move inside the checkout, then more calls: what D1 fixes (327 ×2, 308 b3, 309 b1 reask) | 4 |
| A successful move inside the checkout, then more calls: D1 doesn't touch these | 7 |
| A move outside the checkout with no reset line, then more calls | 10 |
| No move before the stop: a citation that ran nowhere, as written or at all | 29 |
| **Total** | **50** |

No reask in the window is a copied candidate by its record: each of the window's five reask
sessions ran seven to twelve calls of its own (327's reask ran eight, not the one the intent says), so whether its reply
repeated the one it replaced can't be told now, the replaced text being gone; from this change on,
`Replaced:` tells. The 41 the retrospective counts fall inside these 50 by its own rule. So this
change's `cd` fix explains about one stop in twelve; most never-ran stops are citations of
commands that ran nowhere, which the copied words now name only where a reply repeats the one it
replaced.
