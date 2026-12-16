---
id: 400
slug: landing-keeps-fix-and-retries-refusal
tier: 2
impact: patch
stage: shipped
created: 2026-12-16
opened: 2026-12-16T09:09Z
updated: 2026-12-16
shipped: 2026-12-16
idea: [2026-12-15-9, 2026-12-15-6]
depends_on:
serves: [O2, O3]
origin: self
closes: [380, 397, 383]
fixes: [2026-12-15-9, 2026-12-15-6]
---

# 400 — A landing keeps its fix through an ejection, and retries a refusal whose cause is gone

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two ways a landing train throws away what a person already approved, both in
`plugins/factory/scripts/landing.py`, both reported from real landings.

**A landing fix is lost when the train ejects or stops the change (2026-12-15-9, #380, #397).** A
fix given at landing (`yes, with a change`, an `R<n> (person, fix)` line) is made by `land-fix` on
the change's stacked commit. When that train then ejects or stops the change (a red slow gate, a
kept landing review, a refusal), `_train_eject()` and `_train_stop()` put the branch back with
`_put_back()`: `git reset --keep` to the pre-train commit, then the change's folder checked out
again from the stacked commit, so the train's records survive. The fix's code goes with the reset,
but anything the fix wrote inside the change's folder comes back, its new `checks.md` section
included. The next landing's acceptance check then expects what the code no longer has, and fails
until the fix is asked for again. One landing needed four resends, each longer; a host saw the
same twice (#397).

**A refusal stays an eject after its cause is gone (2026-12-15-6, #383).** A landing command that
refuses (untracked files outside the change's folder, say) tells the train through
`_train_fail()`, which sets the change's `failed`. Every later reading of the train then names
`eject`, cause `refusal`, as long as `failed` is set (`cmd_train()`'s commit pass), and
`_train_cleared()` forgets it only when a `resolve --continue` or a commit finishes on a rerun.
With the cause removed by hand, rerunning `/sdlc-factory:land` still offers only `eject` or `stop`
and a new train, with a new question for the same batch. #394 reports the same from another host:
a refused `commit` whose cause was fixed in the worktree still read `eject`, twice in one day.

## Outcome

- A fix the person approved at landing survives the train ejecting or stopping its change: the
  next landing of that change has the fix's code and its records together, or neither, and never
  asks the person to give the same fix again. Its acceptance checks pass or fail on code and
  `checks.md` that agree.
- After a refusal, a rerun of the landing re-checks what the refusal named. When that cause is
  gone, the train resumes at the step it refused, with no ejection and no new question; when it
  is still there, the reading stays `eject` and its reason says what is still there.
- The tests pin both: an ejection after a `land-fix` whose next landing keeps the fix (or replays
  it) with `checks.md` in step, and a refusal whose cause is removed resuming at its step.
- `./check.sh` passes.
- **Moves O2:** an approved landing fix is no longer work a train can lose.
- **Moves O3:** a fixed refusal costs one rerun, not an ejection, a second train and a second
  question.

## Affected

- **Area:** the factory's landing train.
- **Files & components:** `plugins/factory/scripts/landing.py` (`_put_back()`, `_train_eject()`,
  `_train_stop()`, the stored fixes and the `fix` step, `_train_fail()`, `_train_cleared()`,
  `cmd_train()`'s reading), `plugins/factory/skills/land/SKILL.md` where it says what an
  ejection keeps and what a rerun does, `plugins/factory/README.md`, and their tests
  (`tests/test_train.py`, `tests/test_land.py`).
- **Downstream:** every host that lands through `/sdlc-factory:land`: a fix asked for once, and a
  refusal fixed by hand, now carry through. The train's state file in the git common dir may gain
  what it needs to replay a fix.
- **Contracts:** the landing's WAIT. A fix applied in a later landing than the one whose yes asked
  for it must still be one the person approved and can see in that landing's question. And
  `landing.py` is on `[review] sensitive`.

## Constraints

- No fix is applied that the person didn't approve, and none twice: a fix the builder finds
  already made answers `FIX: ALREADY MADE`, as today.
- An ejection the person chose stays an ejection: only a refusal is retried, never a `gate` or
  `review` cause.
- The train still never forces, stashes or merges, and a branch still goes back to a commit
  `git reset --keep` can reach, with its undo printed.
- A resolution a review or a refusal stopped on is still never replayed (289 R5).

## Open questions

- ~~Should a fix survive by being committed on the change's branch, so an ejection keeps it, or by
  being stored and replayed on the next landing, as a gate-ejected change's resolution is?~~
  Resolved: stored and replayed from the person's ticked line, named by a vouched
  `runs/land-fix-carried`; a put-back takes the fix's documents back with its code (spec R1–R5).
- ~~On replay, does the next landing's question show the stored fix as already approved, or ask
  for it again in the same words?~~ Resolved: shown as a carried fix with its own clause and a
  `fixed` signal, so a plain yes makes it; never under auto or autopilot (spec R3, R4, R6).
- ~~Which refusals can be re-checked without running the refused step: the untracked check, a
  register edit, a missing record? And what does a rerun do with one it can't re-check?~~
  Resolved: none needs its own re-check; a rerun whose worktree print changed runs the step
  again, whose own checks re-check, and one with nothing changed stays an eject (spec R7–R11).
