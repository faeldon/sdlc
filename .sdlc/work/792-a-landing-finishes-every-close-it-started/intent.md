---
id: 792
slug: a-landing-finishes-every-close-it-started
tier: 2
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T04:13Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-53, 2026-12-31-54, 2026-12-31-50]
depends_on:
serves: [O2]  # proposed from 2026-12-31-53: O2 (Nothing lost)
origin: self  # proposed from 2026-12-31-53
fixes: [2026-12-31-53, 2026-12-31-54]
---

# 792 — A landing finishes every close it started, and the issue says the change landed

## Problem

Landing directly or through a pull request puts a change's `Close` commit on GitHub first, and tidies up
after: its register entries, its issue, its worktree and its branch. Three things are lost when that
tidying doesn't run whole, or runs against an issue GitHub has already closed.

- **A resumed landing leaves a landed change's close unfinished** (bug `2026-12-31-53`). When a step
  after the push fails, the train has already marked the change `landed`. The next run goes on to the
  following change and never comes back. The entries it held stay unfiled, its issue isn't updated and
  its worktree and branch stay. The stop's advice is to run the landing again, which doesn't finish it.
  It happened on 2026-12-31: GitHub refused one
  `gh issue create` in a train of three, and the train's next step was the third change.
- **A landed change's issue still says `stage: plan`** (bug `2026-12-31-54`). GitHub closes the issue as
  the `Close` commit reaches it, before close updates it. `archive()` takes a closed issue that needs no
  extra comments as archived by an earlier run, and changes nothing. The issue keeps the text and labels
  it had when the change was opened: no impact, and none of the spec.
- **The note on a bug close couldn't read can still be lost** (`2026-12-31-50`). 780 keeps it in the
  train's state once `close` has proposed the change and answered. It is lost when the run is killed
  before that write, and when close proposes the change but exits with a failure. Close itself keeps the
  note nowhere.

## Outcome

- A train whose landed change has an unfinished close finishes it before it takes the next change, on
  the same yes and with no second push, on all three ways of landing. It never reports `done` while one
  is unfinished.
- A stop in that tidying names the change, what is left, and that a rerun finishes it. `sdlc.py status`
  shows such a change with its next step, whether or not a train is under way.
- After any close, the change's issue holds the landed text and labels: its stage, its impact and its
  artifacts, whether GitHub had closed the issue or not.
- A rerun files, comments and labels nothing twice.
- A bug recorded as `unknown` is named by the run that finishes the change, however the earlier runs
  ended.
- **Moves O2:** nothing a landed change held is left unfiled without a word.

## Adds or removes

It adds a reading of what is left to finish, taken from close's own record rather than a second list in
the train. It replaces one shortcut in `archive()`, which guesses from the issue being closed.

## Affected

- **Area:** close's tidying after a push or a merge, the GitHub tracker, and the factory's train
- **Files & components:** `scripts/closing.py`, `scripts/land_change.py`, `scripts/trackers/github.py`,
  `plugins/factory/scripts/landing.py`, `plugins/factory/scripts/train.py`, `docs/REFERENCE.md`,
  `plugins/factory/README.md`, the land skill's `resume.md`, and their tests
- **Downstream:** anyone who reads a change's issue on GitHub, `status`, and `retro`, which reads some
  records from closed issues
- **Contracts:** how a change's folder is archived and removed (`.sdlc/SDLC.md`, *Always Tier 2*), that
  every step refuses rather than forces, and that a rerun resumes where a failed step stopped

## Constraints

- A failed tidy never undoes or repeats a landing: the change has landed.
- The yes that covered the landing covers finishing it, and nothing beyond what it named: another
  deploy or cleanup still asks.
- A dropped change's issue, and an issue someone filed, keep the rules they have.
- A tracker of a host's own keeps working with no change to its interface.
- A train or a close record written before this change still reads.

## Open questions

- ~~How does `archive()` tell an issue GitHub closed from one an earlier run archived: by the text it
  holds, or by its labels?~~ Resolved: By both: its text and the labels sdlc manages (spec R9, R10).
- ~~Should the issues already closed with the old text and labels be repaired, and by what: a command, a
  one-off, or not at all since history holds the record?~~ Resolved: Not here: history holds the record, and a repair would be its own seed.
- ~~Where should close keep the unread bug's note, so that a killed run loses nothing?~~ Resolved: In close's own record of the change, saved with its `Close` (spec R13, R14).
- ~~When finishing one change's tidying keeps failing, does the train stop there, or land the rest and
  name it at the end?~~ Resolved: It stops there, saying what is left and how to finish it (spec R4).
