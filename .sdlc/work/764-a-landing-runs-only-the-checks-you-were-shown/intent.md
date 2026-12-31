---
id: 764
slug: a-landing-runs-only-the-checks-you-were-shown
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-30T23:47Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-19, 2026-12-31-20, 2026-12-31-21, 2026-12-31-22, 2026-12-31-23]
depends_on:
serves: [O6, O3]
origin: self
fixes: [2026-12-31-19, 2026-12-31-20, 2026-12-31-21, 2026-12-31-22, 2026-12-31-23]
---

# 764 — A landing runs only the acceptance checks you were shown or the approver cleared, and says what it couldn't read

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Five small bugs in the factory's landings and patch rounds. In the first three, an acceptance check can run
without the approval it should have. In the last two, something goes wrong and you aren't told what.

- **Checks edited after the landing question count as approved** (`2026-12-31-22`). Your yes covers the checks
  the question showed. `train --begin` records `checks.md` as it stands at that moment and never compares it
  with what was shown. A check added in between then runs unattended as if you had approved it. It takes
  another session, or an edit by hand, in that gap.
- **The approver's reply on changed checks isn't protected** (`2026-12-31-20`). When `checks.md` changes later,
  during the landing, the approver judges whether the new checks are harmless. The train reads that reply from
  `build/land-<n>.checks.md` without checking that the script wrote it, so an agent could write its own
  `HARMLESS`. A command off the read-only list is still refused.
- **The read-only list lets one form of `grep` read outside the repo** (`2026-12-31-21`). `grep -f/etc/passwd x`
  is refused, but `grep -rf/etc/passwd x` passes, because only the first letter after the dash is taken as the
  option. `grep` then uses the outside file as its patterns, and prints only lines from inside the repo.
- **A line break in a file's name breaks a patch round** (`2026-12-31-19`). `patch` writes each untracked file's
  name on its own line of the round's record. A name holding a line break makes that record unreadable.
  `patch-verdicts` and `gate --patch` then crash with `KeyError: 1`, while `patch` still says the round is
  running. The only way out is to delete the record by hand, and nothing says so.
- **The landing's final report drops an error** (`2026-12-31-23`). A landing lists the held changes it frees to
  start. When it can't read the holds it records why, in `released_problem`, but the train's loop passes on
  only the list. The report then shows an empty or partial list with no sign that anything failed.

- **Moves O6:** no acceptance check runs unattended unless you were shown it, or the read-only list and the
  approver both cleared it.
- **Moves O3:** a patch round no longer gets stuck with no way on.

## Outcome

- With a person's yes, a change whose `checks.md` differs from what the landing question showed is left out of
  the landing, with why, and `/sdlc-factory:land` as its way on. That includes one added or removed since. The
  other changes land.
- With a batch that approves itself, a change whose checks haven't passed as they now stand is left out the
  same way.
- A `HARMLESS` reply the script didn't write clears nothing: the approver is asked. One the script wrote works
  as it does today.
- A path glued to `grep`'s or `ugrep`'s `-f` is checked wherever the `f` sits among joined options. A command
  that can't be told apart is refused, which stops for the person. `grep -rn word docs` still passes.
- `patch`, and a patch round a landing train opens, refuse an untracked file whose name holds a line break. The
  refusal names the file with the break shown as an escape, and says to rename, remove or ignore it. Nothing is
  written.
- A patch round whose record can't be read is a stop that names the record, not a crash. Recording that stop
  ends the round, so the next `/sdlc-factory:build` can open a new one with nothing deleted by hand.
- The loop's final JSON holds `released_problem`, with the reason from every close that gave one, whether the
  landing finished or stopped. With none, the key isn't there.
- With none of these conditions, a landing asks, runs and reports as it does today.
- Each case has a test that fails on today's code. `./check.sh` passes.

## Adds or removes

It adds no setting, command or question. It adds one field to the landing's own record of what it last showed,
which already decides the same thing for the skills' cases. Dropping checks that run unattended would remove
three of the bugs, but every landing with checks would then stop for the person.

## Affected

- **Area:** which acceptance checks a landing runs unattended, a patch round's record, and a landing's report
- **Files & components:** `plugins/factory/scripts/landing.py` (`write_shown()`, `read_shown()`,
  `checks_clearance()`, `read_only_command()`), `train.py` (`_train_begin()`, `_run_end()`, the loop's
  `released`), `factory.py` (filing the `land-checks` reply, `patch_state()`), `patch_round.py` (`patch`, a
  train's round, `patch_verdicts()`), their tests, and the factory README where it describes these
- **Downstream:** `/sdlc-factory:land`, `/sdlc-factory:build`'s patch rounds, `precheck` and autopilot, which use
  the read-only list
- **Contracts:** a record is a verdict only while the records ledger vouches for it; no command runs unasked
  that wasn't shown or cleared; the landing's question and its full terms stay word for word

## Constraints

- The landing's question, its terms and when it is asked don't change. This holds a landing to what the yes
  already says, `its acceptance checks run as shown`.
- A missing or older record of what was shown leaves a change with checks out, never in. A change with no
  checks needs no such record.
- The comparison comes before any branch moves, as it does for the skills' cases.
- Autopilot's own landings, and a change the marshal adds, keep the rules they have.
- A train under way when this lands has replies no ledger vouches for: each is asked for again, never a stop.

## Approach

1. **Record what was shown.** `land-check --asking` stores each change's `checks_sha()` in its entry of the
   shown record, read before the checks it shows. `read_shown()` still reads an entry without one.
2. **Compare at `train --begin`**, where `cases_unseen()` is applied, and leave a change out through the same
   path. By a person, the hash must be the one shown. By `auto`, `accept_due()` must be false.
3. **Protect the approver's reply.** File the `land-checks` reply through `_vouch()` before it is written, as
   the marshal's is. `checks_clearance()` reads one the ledger doesn't vouch for as missing.
4. **Read joined `grep` options.** In `read_only_command()`, for `GREPS`, also check what follows each `f` in a
   joined short option, with or without an `=` in it.
5. **Refuse the file name** where both kinds of patch round list untracked files. Use the characters
   `str.splitlines()` breaks on, since that is how the record is read back.
6. **Name an unreadable record.** Where `patch_verdicts()`, the patch gate and `factory.py`'s other reader index
   `patch_asks()`, give a stop or refusal naming the file in place of the `KeyError`.
7. **Pass `released_problem` on** from each `--close` step to `_run_end()`.
8. **Tests first**, one for each bug's own *How to see it*, then: checks removed since the question; a record
   with no hash; a batch that approves itself; a script-written reply still clearing; the `ugrep` form; a
   train's patch round; and a landing that stops after a close gave a `released_problem`.
