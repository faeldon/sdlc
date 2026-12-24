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

## F1. [important] [correctness] S4 no longer says to show the run before the seed's question.

plugins/factory/skills/build/seed.md:78: S4 no longer says to show the run before the seed's question. The base had "then the run, as Step 1 shows it for a change". `seed_preview()` puts the intent's Problem and Outcome and the spec's Requirements ahead of `build_preview()`'s lines, then cuts at 40 lines. On most Tier 2 seeds the gate, rounds, models and `max_runs` are therefore cut from the dialog and now appear nowhere else; the cut line even says "shown above". The person is asked to approve a run they weren't shown. Put the step back after "the draft and its questions", for example: "then the run, as `start`'s `preview` prints it (what the cut preview leaves out included)". Since the dialog preview is the cut text, have the sentence say to print `details` or the uncut run lines if `preview` itself ends in "… more lines".

Evidence: plugins/factory/skills/build/seed.md:78
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] "the run, as `start`'s `preview` prints it" omits the permission mode and `[ui]`'s `serve` and `paths`, which the base showed before the question "since the dev server runs unasked".

plugins/factory/skills/build/SKILL.md:181: "the run, as `start`'s `preview` prints it" omits the permission mode and `[ui]`'s `serve` and `paths`, which the base showed before the question "since the dev server runs unasked". `build_preview()` prints neither. Both are only in `details`, which the person sees only on asking. One clause naming `mode` and `ui.serve` would keep the fact. The spec's "`details` and `preview` already print" allows the cut, so this is a judgment call.

Evidence: plugins/factory/skills/build/SKILL.md:181
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [correctness] the file sends the reader to `factory.md`, which says "run nothing more" and "Never a change's folder".

plugins/factory/prompts/orienting.md:36: the file sends the reader to `factory.md`, which says "run nothing more" and "Never a change's folder". The base said the supervisor's reads and how-to-check commands override the report. Only the how-to-check case is still said, so a few words saying the four reads come on top would settle it.

Evidence: plugins/factory/prompts/orienting.md:36
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [important] [correctness] *Orienting keeps its reads and its pointer* greps multi-word phrases (`sdlc.py status`, `factory.py sweep`, `factory.py train`, `factory.py instruct --list`, `factory.py sdlc-path`) one line at a time with `grep -qF "$words" "$f"`, so a rewrap of `orienting.md` fails it while the words are still there.

.sdlc/work/552-cut-supervisor-prose/checks.md: *Orienting keeps its reads and its pointer* greps multi-word phrases (`sdlc.py status`, `factory.py sweep`, `factory.py train`, `factory.py instruct --list`, `factory.py sdlc-path`) one line at a time with `grep -qF "$words" "$f"`, so a rewrap of `orienting.md` fails it while the words are still there. Join the lines and squeeze the spaces first, as *The docs say what orienting holds* does: `tr -s '[:space:]' ' ' < "$f" | grep -qF "$words" || { echo "gone: $words"; exit 1; }`.

Evidence: .sdlc/work/552-cut-supervisor-prose/checks.md
Class: test review, round 1
Disposition: fixed
By: test

## F5. [nit] [correctness] in *Tests only tightened*, and in the `git ls-files` lines of both diff checks, the pipe into `grep -c .` hides a failing `git` command, so a `SDLC_BASE` that doesn't resolve would pass *Tests only tightened* with nothing compared

.sdlc/work/552-cut-supervisor-prose/checks.md:22: in *Tests only tightened*, and in the `git ls-files` lines of both diff checks, the pipe into `grep -c .` hides a failing `git` command, so a `SDLC_BASE` that doesn't resolve would pass *Tests only tightened* with nothing compared

Evidence: .sdlc/work/552-cut-supervisor-prose/checks.md:22
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] the spec's Verification says the checks use no `$` or redirect so `precheck` can run them unattended, but the three orienting and docs checks use both, and D1 asks only about `"$SDLC_BASE"`

.sdlc/work/552-cut-supervisor-prose/checks.md:36: the spec's Verification says the checks use no `$` or redirect so `precheck` can run them unattended, but the three orienting and docs checks use both, and D1 asks only about `"$SDLC_BASE"`

Evidence: .sdlc/work/552-cut-supervisor-prose/checks.md:36
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [important] [context] it says `/sdlc-factory:build` "shows how far behind it was, what moved and the undo".

plugins/factory/README.md:354: it says `/sdlc-factory:build` "shows how far behind it was, what moved and the undo". The new Step 1 of `plugins/factory/skills/build/SKILL.md` shows the `behind` count only when `fresh` returns `held`; otherwise it shows the state, `from` → `head` and `undo`. Neither `start`'s question nor its preview prints the count. Edit the line to "and shows what moved and the undo, or, for a run it holds, how far behind it is". If the count should still be shown after a rebase or fast-forward, keep "how far behind it was (`behind`)" in Step 1 instead and leave the README as it is. `fresh` does print `behind`.

Evidence: plugins/factory/README.md:354
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [nit] [context] it says "Whether to land now or wait" is in `prompts/orienting.md`, which now only points on to `skills/status/factory.md`.

plugins/factory/skills/land/SKILL.md:67: it says "Whether to land now or wait" is in `prompts/orienting.md`, which now only points on to `skills/status/factory.md`. It is still reachable, and spec R11 keeps the land skill out of this change.

Evidence: plugins/factory/skills/land/SKILL.md:67
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [correctness] the note says 563's rule is still stated at "line 203", but that line is the `details` text.

`.sdlc/work/552-cut-supervisor-prose/build/land-3.md`: the note says 563's rule is still stated at "line 203", but that line is the `details` text. The `## Evidence` stop reason is at line 456. The note is only mislabelled; the file is correct.

Evidence: .sdlc/work/552-cut-supervisor-prose/build/land-3.md
Class: code review, landing round 3
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F10. [nit] [context] the rewritten orienting paragraph has one overlong line, "start after a summary … ranked first, into".

plugins/factory/README.md: the rewritten orienting paragraph has one overlong line, "start after a summary … ranked first, into". It is cosmetic.

Evidence: plugins/factory/README.md
Class: docs review, landing round 3
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
