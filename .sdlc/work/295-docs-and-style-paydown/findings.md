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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Skill evals: ran, 2 of 2; run: .sdlc/reports/cases-2026-12-07-2

## F1. [important] [correctness] the new comment says `/sdlc:update` handles the restart-only case "through `update --installed`'s `restart_first`", which is false.

scripts/sdlc.py:10746: the new comment says `/sdlc:update` handles the restart-only case "through `update --installed`'s `restart_first`", which is false. `skills/update/SKILL.md` runs plain `sdlc.py update`, and `update_report()` sets the `restart_first` it reads. `update --installed` (`installed_check()`) is the one `/sdlc:setup` runs. Say "through `update`'s `restart_first`".

Evidence: scripts/sdlc.py:10746
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] the Outcome asks for `run_in_background` on `gate` and every other script step that can take minutes, but `open-seed` is still a bare foreground command.

plugins/factory/skills/build/SKILL.md:425: the Outcome asks for `run_in_background` on `gate` and every other script step that can take minutes, but `open-seed` is still a bare foreground command. It runs the host's `commands.worktree_setup`, which `factory.py` allows up to 15 minutes (`SETUP_TIMEOUT`), so a slow setup blocks the person just as the gate did. Add the same sentence after its block: run it with `run_in_background` and read its JSON when it exits, before carrying on.

Evidence: plugins/factory/skills/build/SKILL.md:425
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] the two inserted background sentences were not rewrapped, leaving new lines of about 120 columns here and at line 178, in a change that pays down long lines; rewrap both paragraphs

plugins/factory/skills/land/SKILL.md:108: the two inserted background sentences were not rewrapped, leaving new lines of about 120 columns here and at line 178, in a change that pays down long lines; rewrap both paragraphs

Evidence: plugins/factory/skills/land/SKILL.md:108
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [important] [correctness] the `open-seed` step still gives a bare command with no `run_in_background`, though it runs the host's `commands.worktree_setup` and waits up to 15 minutes (`SETUP_TIMEOUT`, `plugins/factory/scripts/factory.py:8563`).

plugins/factory/skills/build/SKILL.md:425: the `open-seed` step still gives a bare command with no `run_in_background`, though it runs the host's `commands.worktree_setup` and waits up to 15 minutes (`SETUP_TIMEOUT`, `plugins/factory/scripts/factory.py:8563`). The intent's Outcome says the build skill runs `gate` "and every other script step that can take minutes" with `run_in_background`, then reads its JSON when it exits; say so on this step too.

Evidence: plugins/factory/skills/build/SKILL.md:425
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F5. [pre-existing] [context] it lists `ship`, `drop`, `base`, `sync`, `preflight` and `findings` as the commands that hand themselves to the change's own script.

docs/CONTRIBUTING.md:65: it lists `ship`, `drop`, `base`, `sync`, `preflight` and `findings` as the commands that hand themselves to the change's own script. `OWN_SCRIPT_CMDS` in `scripts/sdlc.py` also holds `resolve`, `run-cases` and `gate`.

Evidence: docs/CONTRIBUTING.md:65
Class: docs review, round 1
Disposition: recorded
By: docs

## F6. [nit] [context] the two new `run_in_background` sentences (here and at line 178) were added without rewrapping what follows, leaving lines well past 100 columns in a change that pays down over-long lines

plugins/factory/skills/land/SKILL.md:108: the two new `run_in_background` sentences (here and at line 178) were added without rewrapping what follows, leaving lines well past 100 columns in a change that pays down over-long lines

Evidence: plugins/factory/skills/land/SKILL.md:108
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs
