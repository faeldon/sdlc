---
id: 519
slug: patch-round-lifecycle
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 519 — A patch round's states are declared once, and every reader of them, the landing first, handles each · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

In these, `none` is a change with no patch round its records ledger vouches for: `patch_state()`
gives `None`.

**The landing**

R1. While a change's newest patch round is `running`, `land-check` gives it the signal `patch round
<k> is running: wait for it, or /sdlc-factory:build NNN if its session ended`, of kind `unbuilt`,
ahead of the change's other `unbuilt` signals. `clear` is false, the change is in `batch` and never
in `excluded`, and the question holds the signal's words. A test in `tests/test_land.py` opens a
round on a change with nothing else to signal and fails if `land-check` calls the batch clear.

R2. `land --by auto` on a change whose patch round is `running` is refused with that signal and
writes nothing. A test fails if the change is committed.

R3. A landing review's kept lines stay an `unbuilt` signal, in today's words, until a patch round
whose ask record names that landing round is vouched `done`. A test walks one kept line through a
round that is `running`, then `stopped`, then a later one `done`, and fails if the signal is
missing in either of the first two or present after the third. This replaces the last step of
`test_land_check_signals_or_excludes_a_kept_change`, which pins the bug.

R4. A kept line no done round names is offered again. After a round that names `land-1` stops,
`start --for build` offers `land-1`'s lines, and the next `patch` writes them in its ask record. The
same holds for a stopped round's own review changes when the round sent to build them stopped too. A
test in `tests/test_patch_round.py` stops a round on a red gate, opens the next, takes it to `done`,
and fails if the second ask record lacks the `KEPT:` line or the kept-lines signal remains.

R5. A change a train put back (`stage: shipped`, its landing commit made) gets the existing signal
`changed since its last review: <paths>` for the paths of each done patch round that ran no review
and isn't in its landing commit yet. It is gone once the round is amended in, and never given for a
reviewed round. A test in `tests/test_land.py` covers the three cases: unreviewed, reviewed and
amended. At `stage: test` nothing changes, and
`test_an_unreviewed_patch_is_unreviewed_at_the_landing` still passes as it stands.

R6. Every other signal keeps its words, kind and order. `SIGNAL_KINDS` is unchanged, and a `stopped`
round still gives `patch round <k> stopped: <why>: /sdlc-factory:build NNN again`. The existing tests
of these pass unedited, apart from the step R3 replaces.

**`status`**

R7. For a put-back change, `status`'s Landing line reads `→ the factory is patching it, in patch
round <k>: wait for it, or /sdlc-factory:build NNN if its session ended` while its round is
`running`, with no `rebase and ship again` mark, and `→ /sdlc-factory:land NNN` when the round is
none, `done` or `stopped`. A test in `tests/test_board.py` runs `status` on a put-back change in each
state.

R8. `status` and the board take those words from one function. A test compares the board's `next`
with `status`'s line for the same put-back change while its round runs, and
`tests/test_board.py`'s existing pins of the board's words pass unedited.

**The declaration and what holds the readers to it**

R9. `PATCH_LIFECYCLE` in `scripts/run_records.py` declares the states, the transitions (from, to,
command) and the states a landing may take. A test puts a fixture in each declared state by its
records, and fails if `patch_state()` and `patch_reading()` don't both return that state. It also
fails if a transition names an undeclared state or a command missing from `factory.COMMANDS`.

R10. Each declared transition happens when its command runs. A test takes every pair of a state
(none included) and a declared command, and runs the command on a fixture in that state. A declared
pair must end in one of its declared to states, and every declared transition must be reached. An
undeclared pair must leave the state as it was.

R11. Every reader answers for every state. A test holds one table, reader by state, of what each
reader says, and checks each cell against a fixture in that state. It fails when a declared state has
no cell for a reader. The missing-cell check is first shown to catch a sample declaration with one
state added.

R12. No reader is left out of that table. A test finds, in the scripts' source, each top-level
function that calls `patch_state()` or `patch_reading()`, or in `scripts/sdlc.py` and
`scripts/board.py` reads a `patch` or `patch_rounds` key. It fails on one that is neither in the
table nor in a short list of functions that pass the reading on without deciding by its state, each
with why. The finder is first shown to catch a sample function.

R13. The landing reads its guard from the declaration. A test runs `land-check` in each state and
fails unless the change has a patch-round signal exactly when the state isn't one a landing may take.
A stand-in state the declaration doesn't let land also gives a signal, naming the state.

**The gate and the docs**

R14. `./check.sh` passes.

R15. The docs say what the code now does. The factory README's landing and patch-round sections and
the land skill's Step 1 name a running round among the `unbuilt` signals and say kept lines wait for
a *done* round. The README says a put-back change's unreviewed patch paths are signalled.
`docs/REFERENCE.md` gives `status`'s line for a put-back change being patched.
`docs/CONTRIBUTING.md` says where the lifecycle is declared and that adding a state means editing it
and filling the cells the tests name. Its check is a `checks.md` section, `The docs name a running
patch round`.

## Design

**The declaration.** It is a plain constant in `run_records.py`, beside `patch_reading()` and
`_patch_end()`:

```python
PATCH_LIFECYCLE = {
    "states": ("running", "done", "stopped"),
    "transitions": (
        (None, "running", "patch"),
        ("done", "running", "patch"),
        ("stopped", "running", "patch"),
        ("running", "done", "patch-verdicts --record"),
        ("running", "stopped", "patch-verdicts --record"),
    ),
    "lands": (None, "done"),
}
```

`None` is what both readers already return for no round, so it isn't listed as a state. The state is
still worked out from the vouched records on every read. Nothing stores it, and nothing moves it but
the two commands that write those records. `factory.py` and `landing.py` read the constant as
`run_records.PATCH_LIFECYCLE`, and the tests read it from there too.

**`unbuilt_signals()`** (`landing.py`) changes in two places:

- *Kept lines.* The rounds that clear them are those in `done_patches()` whose ask record names the
  landing round. The carried-fix check beside it already works this way, so both read one `done` set.
- *The round's own state.* A newest round whose state isn't in `lands` always gives a signal.
  `stopped` keeps its words, `running` gets R1's, and any other state gets `patch round <k> is
  <state>: /sdlc-factory:build NNN`. A state added later and forgotten here therefore stops a silent
  landing instead of allowing one.

The running signal goes first because autopilot's hold quotes only the first `unbuilt` signal, and
because the person should read "wait" before the kept lines' `builds them`. Both can show at once,
since the kept lines aren't built until the round is done.

**`patch_kept()`** (`patch_round.py`) has to change with it. Today it drops a landing round's lines as
soon as any ask record names them. If round 1 then stops on a red gate, round 2 is never offered
them, so its ask record doesn't name them. Under R3's rule the signal would then never clear. It will
count only the ask records of done rounds, for `land-<n>` and `patch-<k>` lines alike. Two effects
follow:

- After a round stopped by its review, the next is offered the landing's lines and the review's
  together. The builder may find the first already built, and its report says so.
- While a round runs, `start`'s preview lists its kept lines instead of `none`.

A change already part way through, whose stopped round named the lines and whose done round didn't,
gets the signal back and is offered the lines by the next `/sdlc-factory:build`.

**Unreviewed paths on a put-back change.** At `stage: test`, `land_unreviewed()` already signals a
done, unreviewed round's paths (456 R17). On a put-back change `_unreviewed_at_test()` returns nothing
once the landing commit exists, so the same round went unmentioned. That is what happened at 516's
second landing. For that case it will return the paths of a new `landing.py` function:

- It takes the rounds in `patch_unamended()` whose done record says `REVIEWED: no` and that are newer
  than the newest reviewed done round, the same precedence `patch_snapshot()` gives at `test`.
- Each round's paths come from `_patch_item()`, the reading the amend itself uses, less what can never
  land (`_unlanded()`).
- When a round won't read it returns None, today's `no snapshot of its last review` signal, so it
  errs towards asking.

Only paths not yet in the landing commit count. The person's yes at the landing that amends them in
is the one that saw them.

**`status`.** A new `patching_step(rec)` in `sdlc.py`, beside `held_step()` and `decide_step()`,
returns the wait's words when `patch` is `running` and the change is at `test`, or put back at
`shipped`; otherwise None. `board.next_action()` calls it where it words the same line now.
`_close_line()` calls it before choosing between land and close. `status` builds the ready list's
records apart from the open ones, so that loop gains `rec["patch"]`, read by `patch_reading()` with
the records ledger, for put-back changes only. With no ledger it reads none and the line is today's.

**The tests.** The declaration's tests go in a new `tests/test_patch_lifecycle.py`, one table and a
few fixtures, with no helper module and no generated code. Its first readers are:

| Reader | none | running | done | stopped |
| --- | --- | --- | --- | --- |
| `landing.unbuilt_signals()` | nothing | the wait | nothing | `stopped: <why>` |
| `patch_round.patch_offer()` | a new round | the same round, `running` | a new round | a new round |
| `patch_round.patch_verdicts()` | `stop`, no round open | the round's next step | `done`, recorded | `stop`, recorded |
| `factory.py gate --patch` | refused | runs | refused | refused |
| `factory.py agent --task patch` | refused | the builder's prompt | refused | refused |
| `sdlc.needs_of()`, an answer unbuilt | `build answers` | nothing | `build answers` | `stopped`, and `build answers` |
| `sdlc.column()`, a READY at `test` | ready | building | ready | needs you |
| `sdlc.patching_step()`, put back | none | the wait | none | none |
| `board._patching()` | none | the live step | none | none |

`board.next_action()` reads the state only through `patching_step()` after R8, and
`board.yours()` only through `_patching()`.

## Contracts touched

- **The landing's WAIT approves itself only when no change carries a risk signal.** Kept, and made
  true for two cases it missed: a running round and a put-back change's unreviewed patch. Signals are
  only added, so no batch that asks today stops asking.
- **456 R7's clearing rule changes.** It said a kept line stops being a signal once a patch round
  names it. It now waits for that round to be done. This is the bug, and the one existing assertion
  this spec overturns.
- **A run's records are parsed in `run_records.py` alone**, and no factory script defines a name it
  defines. The declaration lives there once, with no new pair in `KEPT_APART`.
- **`factory.py` never imports `sdlc.py`, nor the reverse.** Kept. Both already load `run_records.py`.
- **`run_records.py` is pure.** Kept. The declaration is data.
- **`landing.py` is `[review] sensitive`.** This change gets the deep review. What it touches there is
  `unbuilt_signals()`, `_unreviewed_at_test()` and one new reader. Nothing that commits, pushes or
  locks changes.
- **Autopilot lands only what isn't held.** The running signal is `unbuilt`, which it already holds
  and weighs, so `autopilot.py` needs no edit.
- **A skill's side of the contract.** The land skill's prose changes in Step 1 only. Its WAIT, its
  commands and its `allowed-tools` don't.

## Alternatives rejected

- **A stored state field moved by a `transition()` engine.** It would be a second copy of what the
  records say, and every write would have to keep the two in step.
- **Fixing the two readers and declaring nothing.** This is the smaller change, but the cause is that
  each reader decides for itself which states to ask about. The next one could leave a state out the
  same way.
- **Removing readers instead.** `patch_state()` and `patch_reading()` could merge, but they are
  already pinned to agree and neither had the fault. The faults were in what callers did with the
  answer.
- **Pinned copies of the declaration in `factory.py` and `sdlc.py`.** `run_records.py` is loaded by
  both, so a copy would only add a pin to keep.
- **A signal kind of its own, `patching`.** It would need a weight, a hold branch in autopilot and a
  row in each list of kinds, to say what `unbuilt` already means: the build isn't what the person
  asked for yet.
- **Making a running round an exclusion.** An exclusion says `ship it by hand`, which is the wrong way
  on for something that only needs waiting for.
- **Clearing kept lines through a chain of rounds** (round 2 names `patch-1`, which named `land-1`).
  It fails when round 1 stopped on a red gate, since round 2 then has nothing of round 1's to name.
  Offering the lines again covers both cases.
- **Running `land_unreviewed()` on a put-back change.** It compares against the last build round's
  snapshot, so a change brought up to date on the base would list every path both sides touched, not
  the patch's.
- **Tables for the build loop's `next`, deploys, the train or the stages, and a diagram in
  `docs/PROCESS.md`.** The build loop is a scheduler with a dozen outcomes. The rest is seed
  2026-12-22-7, which waits on this change showing the shape is worth it.

## Verification

Run unattended:

```bash
uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_patch_round.py
uv run --group dev pytest -q tests/test_land.py -k "kept or patch or unbuilt or unreviewed"
uv run --group dev pytest -q tests/test_board.py -k "put_back or patching"
uv run --group dev pytest -q tests/test_modules.py tests/test_autopilot.py tests/test_skills.py
./check.sh
```

Healthy output is every selection collecting tests and passing, and `./check.sh` exiting 0. To see
that the tests hold the readers, add a state `paused` to `PATCH_LIFECYCLE["states"]` and run
`tests/test_patch_lifecycle.py`: it fails, naming each reader with no cell for `paused`. Undo it
after.

The person's:

- While a real patch round is running, run `factory.py land-check NNN` and `sdlc.py status`. The first
  shows the wait and `"clear": false`. The second shows the wait on the Landing line if the change was
  put back.
- The land skill's prose changes, so ship may find skills' cases in scope. Each run is a paid call and
  theirs to start or skip.

**Boundaries**

- *Always:* derive the state from the vouched records, give a signal when the state isn't one a
  landing may take, and word a running round as a wait.
- *Ask first:* changing any existing signal's words, adding a signal kind, or making `land` refuse
  what the person's yes approved.
- *Never:* store a patch round's state, exclude or eject a change because its round is running, declare
  another lifecycle here, or change what `patch` and `patch-verdicts` write, beyond the kept lines
  `patch` is offered.

