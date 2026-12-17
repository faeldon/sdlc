---
id: 419
slug: a-reviewer-that-could-not-run-is-asked-again
tier: 2
impact: patch
stage: shipped
created: 2026-12-17
opened: 2026-12-17T04:30Z
updated: 2026-12-17
shipped: 2026-12-17
idea: 2026-12-17-5
depends_on: [412, 414]
serves: [O3]
origin: self
fixes: [2026-12-17-5]
---

# 419 — A reviewer that couldn't run is asked again, never a dead stop

## Problem

When the machine is oversubscribed, an agent's Bash call waits up to `COMMAND_WAIT` (5 minutes,
`plugins/factory/scripts/factory.py`) for a slot and then exits 75 without running. A reviewer
whose every call exits 75 can read files but run nothing: no `git diff`, no test, no command its
verdict would rest on. What it writes then is unreliable, and the factory has no way on from it
(bug 2026-12-17-5):

- **A dead stop.** On 2026-12-17, with the load at about 55 on 10 cores, 410's round-1 docs
  reviewer wrote that it "can't give a verdict, because the machine's slots stayed short and my
  commands never ran", with `VERDICT: CHANGES` and no `- CHANGE:` line. `review_rounds()` (around
  line 2384) refuses that reply as a plain problem, so `verdicts` stops the run with way `rerun`.
  No rerun clears it: the reply stays on disk, no mend covers a CHANGES verdict with no CHANGE
  lines (the mends cover a missing, split or late verdict line), and nothing re-asks the reviewer.
  `/sdlc:ship` is the only way on, though four of the five reviewers passed.
- **A pass on nothing.** The same afternoon all five of 411's reviewers had every call exit 75 and
  still wrote `VERDICT: PASS`. The approver noticed and carried it as a caveat, but `verdicts` read
  the round as reviewed.

Both come from one gap: the factory never learns that a reviewer couldn't run, so it can neither
give it another chance nor stop it vouching for a build it couldn't check.

## Outcome

- A review reply that says `VERDICT: CHANGES` with no `- CHANGE:` line is a stop the run mends
  (way `mend`, that reviewer resumed once and asked for one verdict line first with its changes),
  then `reask`, then `hand`, as the other malformed-verdict stops already go, never a dead
  `rerun`.
- A reviewer that couldn't run its commands for lack of machine slots is recognised by the script
  (from what its session ran, as the evidence record already reads a session's commands and their
  exits), and its reply is never read as a verdict on the build: the round waits for slots and asks
  that reviewer again, or stops with a way on, so a PASS no command stood behind is never counted.
- The reviewer briefs say what to do when every command is refused for slots: say so in the reply's
  shape the script reads, rather than guessing a verdict.
- Tests pin: a CHANGES reply with no CHANGE line goes to `mend`; a reviewer whose session's commands
  all exited 75 is not counted as reviewed and gets its way on; a reviewer that ran its commands
  reads as today.
- `./check.sh` passes.
- **Moves O3:** an oversubscribed machine slows a run down instead of stopping it for the person, or
  letting an unchecked build through.

## Affected

- **Area:** the factory's review rounds and their verdict reading.
- **Files & components:** `plugins/factory/scripts/factory.py` (`review_rounds()`, `verdicts`, the
  mend/reask ways, the evidence record of a session's commands), `plugins/factory/agents/reviewer-*.md`,
  the factory README's review and stop sections, and tests.
- **Downstream:** every build round and landing round; `scripts/factory_records.py` where it copies
  verdict parsing (pinned by `tests/test_modules.py`).
- **Contracts:** a verdict is read only from a reply the script can parse, never patched in; a mend
  is once a round for each role, a reask once more behind the person's yes; the evidence record is
  written from the session's own stream and vouched; `factory_records.py`'s copies stay in step.

## Constraints

- Never write or move a reviewer's verdict on its behalf.
- A reviewer that did run its commands is read exactly as today.
- No new paid run without the person's yes beyond what the mend path already allows.

## Open questions

- ~~Should a reviewer that couldn't run be re-asked automatically once slots free, or stop with a way on for the person?~~ Resolved: both, in order. Its one automatic mend runs under a whole-session hold, so it waits for room and its commands can't be refused; only after that is it a `reask` behind the person's yes, then `hand` (spec R11).
- ~~What exact signal marks "couldn't run"?~~ Resolved: the session's own stream. Every started call exited 75 with `cmd_command_run()`'s busy line, or at least one did and the reply opens with `UNRUN:`; the reply's words never decide it alone (spec R5).
- ~~Does the same apply to landing-round reviewers?~~ Resolved: yes, both rules apply in landing rounds (spec R4, R12).
