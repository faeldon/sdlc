# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

## F1. [important] [correctness] A factory change that just became Ready never gets its landing step.

skills/status/SKILL.md:238: A factory change that just became Ready never gets its landing step. `factory.md` makes landing a Ready change "a step under pick 2". But this line says "An open change in flight gives no step, but under pick 3", and Step 1 (lines 54-56) says the same unless the change is under `■ Needs you` or `■ Stalled`. "In flight" means touched within 24 hours (`QUIET_HOURS`), and a freshly built Ready change almost always is. So the report says neither "land now" nor "wait", which R11, R15 and the spec's Verification ("a ready change says land now or wait and why") require. Fix: in both places, exempt the factory's landing step (a change under `■ Ready` when `■ Factory: enabled` printed, pick 2) from the in-flight rule, without naming the factory to a host that lacks it, for example "but under pick 3, or a landing the side file names under pick 2". Extend the `checks.md` section *The order of picks* to require that wording.

Evidence: skills/status/SKILL.md:238
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] in *The docs*, `grep -qF '■ Factory: enabled' AGENTS.md` matches a three-word phrase on a single line of prose.

.sdlc/work/524-status-gives-the-orientation/checks.md: in *The docs*, `grep -qF '■ Factory: enabled' AGENTS.md` matches a three-word phrase on a single line of prose. A rewrap of AGENTS.md would break it while the text is still there; this change's own diff already rewraps that paragraph. Join and squeeze the file first, as the section does for REFERENCE.md: `tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '■ Factory: enabled'`.

Evidence: .sdlc/work/524-status-gives-the-orientation/checks.md
Class: test review, round 1
Disposition: fixed
By: test

## F3. [nit] [correctness] no case has a name in the train's `order` with no entry in `changes`; `train_of()` drops it from the section and its count, though R5 says each change is listed, and nothing pins that choice

tests/test_status.py:453: no case has a name in the train's `order` with no entry in `changes`; `train_of()` drops it from the section and its count, though R5 says each change is listed, and nothing pins that choice

Evidence: tests/test_status.py:453
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [correctness] no real-folder case has an `owed.md` that exists but won't read, or a run with no `step.md` (step `build`); only the pure rule covers the fallback

tests/test_stalled.py:318: no real-folder case has an `owed.md` that exists but won't read, or a run with no `step.md` (step `build`); only the pure rule covers the fallback

Evidence: tests/test_stalled.py:318
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the board's **Stalled** definition still says only "at a step its supervisor owes".

docs/REFERENCE.md:1124: the board's **Stalled** definition still says only "at a step its supervisor owes". It defers to `■ Stalled` above, which now also covers a run with no record, so adding "or whose run ended before it recorded one" (as `docs/FEATURES.md` does) would make it complete.

Evidence: docs/REFERENCE.md:1124
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [context] the `■ Train` paragraph gives two closing lines.

docs/REFERENCE.md:1043: the `■ Train` paragraph gives two closing lines. `_train_lines()` has a third, "no loop runs it, and nothing in it is left to land", used when no change is live, and `command` is then null.

Evidence: docs/REFERENCE.md:1043
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [pre-existing] [correctness] while a landing train's loop is running, a member it has already committed still reads `→ /sdlc-factory:land NNN` under `■ Landing`; in this worktree 524 and 529 both did, just above `■ Train` saying `its loop is running`

scripts/sdlc.py:14192: while a landing train's loop is running, a member it has already committed still reads `→ /sdlc-factory:land NNN` under `■ Landing`; in this worktree 524 and 529 both did, just above `■ Train` saying `its loop is running`

Evidence: scripts/sdlc.py:14192
Class: behaviour review, landing round 1
Disposition: recorded
By: behaviour
