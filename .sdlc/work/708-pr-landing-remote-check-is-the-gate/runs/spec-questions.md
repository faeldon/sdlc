
**Open questions resolved**

- *How does a host name its check?* With a new key, `[git] pr_checks`, a list of check names, plus
  `[commands] pr_rest` for what CI leaves out. `land_rest` isn't reused: its contract is the
  round check's remainder, told the round's paths, and a second meaning would change what an
  existing key does for hosts that set it (Alternatives).
- *What runs locally before the push?* The leak scan, which the push needs whatever CI does, then
  `pr_rest` if set. `[commands] build` runs as today. `check`, `land_remote`, reuse and
  `land_rest` don't run under the mode (R4).
- *A train of several changes: is each pull request's check enough?* Yes. Each is proposed only
  after the one below has merged and been finished (`_pr_first()`), so each check runs on that
  change as it lands. The cheap remainder still runs once at the tip.
- *Who answers a red check?* A person's or a self-approving batch's train answers it with its
  patch round, as for a red tip (R9). Autopilot's train, and a halt the patch rules reach, stop
  rather than eject, because ejecting would reset the branch of an open, auto-merging pull request
  (R10). This is stricter than "handled as a red gate is today" for autopilot, on purpose.
- *The third run, on the base branch after a merge.* Documented, not written: the intent's Outcome
  already asks the docs to say it, and the design notes' recommended rule is what R15 documents
  (skip only for a merged pull request whose required checks passed on the same tree, matched by
  tree; keep it for a direct landing, a release and a publish).
- `land_rest` as "the shape for what the remote check leaves out" (the intent's *Adds or
  removes*): not reused, for the reason above.

**Left for the person**

- *If the remote doesn't require the named check: refuse, or fall back to the full local gate
  with a warning?* The spec refuses (R12): `pr-check`'s `required checks` line is a prerequisite,
  so `land-check` and `train --begin` refuse until the ruleset requires every named check. Refusing
  keeps "never finished on a red check" enforced by GitHub, and costs a host one ruleset edit
  before the option works. Falling back would let a host set the key before editing its ruleset
  and still land, at today's cost, but a red check could then merge. Choosing the fallback changes
  R12 into an advice line and adds a requirement that the tip gate runs `check` when the line
  isn't `met`.
- *Does this repo take the option up?* Not in this change: `.sdlc/config.toml` and `check.yml`
  stay as they are. Taking it up needs four things:
  1. The person adds `linux` and `windows` as required status checks in this repo's ruleset; the
     plugin never does.
  2. A follow-up sets `pr_checks = ["linux", "windows"]`.
  3. It sets a `pr_rest` that runs what CI doesn't. Here that is `claude plugin validate
     --strict` for both plugins, which needs a new `check.sh` mode.
  4. Optionally, the workflow skip R15 documents.

  With the remote check as the gate, a landing here waits on Actions. If Actions can't run (a
  spending limit, an outage), every landing stops at `wait` after the hour.
- *Ejection replaced by a stop for a change with an open pull request (R10).* Say if you'd rather
  have such a change's pull request withdrawn and the change ejected. That needs a withdraw path
  outside a drop, which close doesn't have today.

**Nits**

- Taken: 2026-12-30-13 (`_remote_tip()`'s exact refname, S, `scripts/closing.py`, which this
  change edits for `pr-check`), as R14. It is widened to `_base_line()`, `pr-check`'s own reading
  of the same shape, through one helper.
- Left: `closing.pull_base()`'s `ls-remote` of the base takes its first line the same way, but
  this change doesn't edit it. Worth a nit of its own if you want it fixed.

**Design notes**

- Decided by the person:
  - pull-request landings only → R2, R3;
  - the remote check becomes the blocking one → R4, R7–R10;
  - a direct push and a merge from a pull request are checked differently → R15, as documentation
    only, since the workflow file is the host's.
- Still open in the notes, each taken as recommended:
  - a key naming the check, with `pr-check` reporting the requirement → R1, R12;
  - only what's outside CI runs locally → R4, with the leak scan kept;
  - each pull request's own check is enough → Design, *A train of several changes*;
  - the patch round answers a red → R9, with autopilot's exception in R10;
  - skip the base-branch run only for a merged pull request whose required check passed on the
    same tree, matched by tree → R15.
- The notes and the intent don't disagree. The notes name no image or file I couldn't read.
