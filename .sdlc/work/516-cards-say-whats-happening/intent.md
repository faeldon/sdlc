---
id: 516
slug: cards-say-whats-happening
tier: 2
impact: minor
stage: shipped
created: 2026-12-21
opened: 2026-12-21T15:30Z
updated: 2026-12-22
shipped: 2026-12-22
idea: [2026-12-20-30, 2026-12-21-5]
depends_on:
serves: [O6]
origin: host
---

# 516 — The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two of the board's cards say less, or something other, than what is going on, so the person reads a
change as idle or failed when it is neither.

- **A patch round shows no progress (2026-12-20-30).** The card's round track knows build rounds
  (`B<n>`) and landing rounds (`L<n>`) alone, so while a patch round's builder, gate and reviewers
  work, the card has no `→ now:` line (`scripts/board.html`'s `now-line`), and the only sign is the
  next-step text `scripts/board.py` gives a change at `stage: test` ("the factory is patching it, in
  patch round 1"). Seen on 484's patch round 1, which built D6, was gated and reviewed by four
  reviewers, with nothing on its card saying so. A change at `stage: shipped` that a train put back
  doesn't get even that text, which only `stage: test` gets, so its patch round leaves no sign at all
  (seen on 495's patch round 2, and again today on 510's patch round 2).
- **A deploy handed to the person reads as a failure (2026-12-21-5).** A host's `[commands]
  land_deploy` can run the session's own steps and hand the rest to the person: its script exits
  with a code it keeps for that handover, and may print a JSON line with the person's command
  (`"command": "! <runner> deploy -- <NNN>"`). Close's `_step_deploy()` in `scripts/closing.py`
  reads any nonzero exit as stopped, so the deploy record (`DEPLOY_RECORD`) says `stopped` and the
  board's deploy card shows `deploy · stopped` with the task runner's own error line. A person in a
  host took it for a bug. Nothing failed: the deploy is waiting on its person's step.

## Outcome

- A change in a patch round, at `stage: test` or put back at `stage: shipped`, shows a `P<k>` row
  beside its B and L rows, with the round's steps shown as a build round's are (build, gate, review,
  done or stopped), a `→ now: patching · <step>` line while it runs, and one short line of what the
  round builds, by id (D6, R1), never their text. A change with several patch rounds shows a row for
  each.
- A host can list its handover exit codes beside `land_deploy`, as `[commands] land_deploy_handover
  = [77]`. A deploy that exits with one of them is recorded as waiting on the person, not stopped:
  the board's card says `deploy · waiting on you`, with the person's command when the script printed
  one, and `status` says the same. Any other nonzero exit is still stopped, and `sdlc.py deployed
  <NNN>` clears either.
- With `land_deploy_handover` unset, every deploy is read as it is today.
- Tests show each, and `./check.sh` passes.

## Adds or removes

It adds one config key, `[commands] land_deploy_handover`, a list of exit codes that is empty by
default, so a host that sets nothing keeps today's behaviour. It adds a third outcome to a deploy's
record beside done and stopped, and a patch-round row to the card's round track. Reusing `[park]
exit` for the handover would add no key, but a park is a busy resource the factory retries before a
deadline, and a handover is the person's next step that nothing retries: one shared code would make
each look like the other.

## Affected

- **Area:** the board, close's deploy step, and core config.
- **Files & components:** `scripts/board.py` and `scripts/board.html` (the round track, the `now`
  line, the deploy card); `scripts/closing.py` (`_step_deploy()`, a `[review] sensitive` path);
  `scripts/sdlc.py` (the config key's default and reading, `status`'s deploy line, `deployed`);
  `docs/REFERENCE.md` (the key and the deploy's states); the factory's readers of the deploy record,
  and their pinned copies.
- **Downstream:** hosts with a `land_deploy`, which read the deploy record through `status`, the
  board and the factory's landing; the factory's train and autopilot, which end at "the first deploy
  that stops".
- **Contracts:** close runs a host's `land_deploy` once, never retried, nothing read into what it
  prints, `stopped` a report key and never a failed close (AGENTS.md, *Closing*). Reading the
  handover's exit code and its one JSON line is a new reading of what the deploy prints, so the spec
  says how little it reads. The board writes nothing and builds every node with `textContent`
  (*The board*). A new config key with a default that keeps today's behaviour is additive (SDLC.md,
  *Tiers*), and `drift`/`setup.json` follow what `defaults/` ships.

## Constraints

- A deploy is still run once and never retried, whether it stopped or handed over; a handover never
  counts as done.
- The person's command from the deploy's JSON line is shown as text and never run.
- The train and autopilot still stop at a handover as they stop at a stopped deploy: the person's
  step is still owed before the next change lands.
- The board stays read-only and builds the new row with `textContent`.

## Open questions

- ~~Does a handover record as a state of its own (`waiting`) in the deploy record, or as `stopped`
  with a flag beside it, which the readers' pinned copies would find easier to keep in step?~~
  Resolved: a state of its own, `waiting` (R2, R6).
- ~~How much of the deploy's output is read for the person's command: the last line alone, the first
  line that parses as JSON with a `command` key, or none when the output is long?~~ Resolved: on a
  handover exit only, the newest JSON-object line in the kept tails with a string `command` (R3).
- ~~Where do the patch round's steps come from for the card: the patch round's own records
  (`build/patch-<k>.*`), read through `run_records.py`, or the step file `patch-verdicts` writes?~~
  Resolved: the round's own records, through `run_records.patch_round_rows()` (R11).
