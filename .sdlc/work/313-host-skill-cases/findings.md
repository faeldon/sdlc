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

Fresh review: ran
Security review: ran
Docs review: ran
Behaviour check: ran
Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-08-4

## F1. [important] [contract] A change can turn its own host cases off by editing the script `scope` runs

`[cases] scope` is read from the base branch, but runs from the change's checkout, so the script it names is the change's own copy. A change can make it print an empty scope (no `Skill evals:` note asked, no landing signal, so `by=auto` or autopilot lands it with no cases) or a low `cap_usd`, against the spec's claim that a change can't turn its own cases on, off or around (spec.md:124). Running change-written code was the spec's accepted cost (spec.md:132); turning the cases off was not.

Evidence: scripts/sdlc.py:4455
Class: a review control whose input the reviewed change controls
Disposition: fixed
By: ship-security

## F2. [nit] [contract] A scope that times out is killed at `sh` only, so a child can outlive it, and on Windows hold `preflight`

Evidence: scripts/sdlc.py:4454
Class: an unbounded host subprocess; the gate and `after_bump` run the same way
Disposition: recorded
By: ship-security

## F3. [nit] [contract] A note's `run:` path is joined onto the main checkout without checking it stays under `.sdlc/reports/`

`findings.md`, which the change controls, can point the landing at any `scope.json`, making a run read as inconclusive or naming graders it never had (display only).

Evidence: plugins/factory/scripts/landing.py:222
Class: a path from untrusted text joined onto a root
Disposition: fixed
By: ship-security

## F4. [important] [context] RETRO-SCORECARD says a host's scorecard never shows the skills' cases

docs/RETRO-SCORECARD.md:485 says the cases are this repo's only; with `[cases]`, `has_cases()` now lists `cases` and `run-cases` in a host's `surface` and counts ship's `cases.md` in `prose`.

Evidence: docs/RETRO-SCORECARD.md:485
Class: a "plugin's own repo only" claim the diff made false; REFERENCE.md and AGENTS.md were fixed, this doc isn't on the context list
Disposition: fixed
By: ship-docs

## F5. [nit] [context] The docs and the landing's question leave out where `scope` runs and what an `unread` or `inconclusive` run shows

REFERENCE.md:143 names only `preflight` and `land-check` as where `scope` runs (it also runs in `ship`, `cases <NNN>` and `run-cases`); the land skill and the factory README leave `unread` and `inconclusive` out of what the cases show and signal; and the landing question approves an inconclusive run as "failed or skipped".

Evidence: docs/REFERENCE.md:143
Class: lists left incomplete by a new case
Disposition: fixed
By: ship-docs

## F6. [nit] [correctness] An unread host scope is shown under a made-up $5 cap, and the run after it may spend under the host's own

Evidence: plugins/factory/scripts/landing.py:604
Class: a default shown as a fact before a paid step
Disposition: fixed
By: fresh

## F7. [nit] [cost] `sdlc.py ship` runs the host's `scope` before checking whether the note is already there

Evidence: scripts/sdlc.py:4969
Class: a costly call made before the cheap check that makes it unneeded
Disposition: fixed
By: fresh

## F8. [pre-existing] [context] The land skill's fullest question says "its build check" where the script says "its slow gate"

plugins/factory/skills/land/SKILL.md:142's template is out of date with `land_question()`; the skill asks the printed question, so nothing is asked wrong.

Evidence: plugins/factory/skills/land/SKILL.md:142
Class: a hand-kept copy of script wording that drifted
Disposition: recorded
By: ship-docs


## F9. [important] [contract] A change can fake its own host cases passing by editing the script `[cases] run` calls

`run` runs from the change's checkout too, and nothing checks whether the diff edits its runner: a change could make it print `Skill evals: ran, N of N` and exit 0, recorded as a pass. F1's guard covers `scope` alone.

Evidence: scripts/sdlc.py:4708
Class: a review control whose input the reviewed change controls; the same as F1, guarded there and not here
Disposition: fixed
By: ship-security

## F10. [important] [contract] F1's guard covers only a file the command names, but REFERENCE says the change's copy never decides its cases

A change that edits a file the named script imports or reads (a module, a map, a `Makefile` target, `python -m`) still decides its own scope. REFERENCE.md:146 claims more than the guard does, and REFERENCE.md:151 still says the named script's code runs unprompted, contradicting line 146. Running `scope` and `run` from the base branch's own tree would close it; that is a design change, filed as an idea.

Evidence: docs/REFERENCE.md:146
Class: a safety claim stated wider than the guard that backs it
Disposition: fixed
By: fresh

## F11. [important] [context] The land skill still says an unread scope's run is capped at "$<cap_usd>", which is now None

Evidence: plugins/factory/skills/land/SKILL.md:104
Class: a hand-kept copy of a shown value the F6 fix outran (line 93 too)
Disposition: fixed
By: ship-docs

## F12. [nit] [contract] An unread scope's reason is the script's own last line, put verbatim into the question

A change-written script can print any line there, including one posing as the plugin's.

Evidence: scripts/sdlc.py:4490
Class: untrusted process output placed in an approval prompt
Disposition: fixed
By: ship-security

## F13. [nit] [context] `_scope_runner_edited()`'s docstring still describes the `scope` guard alone

Since F9, `_run_host_cases()` calls it for `run` too, and its own docstring doesn't list that skip.

Evidence: scripts/sdlc.py:4444
Class: a docstring the fix outran
Disposition: recorded
By: fresh

## F14. [nit] [contract] REFERENCE's `run` bullet doesn't say a runner's imported code can still decide its verdict

F10 states the guard's limit and the `[review] sensitive` advice for `scope` only; a host reading the `run` bullet alone won't see that a module the runner imports can still print its own pass.

Evidence: docs/REFERENCE.md:166
Class: a guard's limit stated for one of two commands sharing the guard
Disposition: recorded
By: fresh

## F15. [nit] [contract] The run's skip reasons still put the runner's last line, uncut and unquoted, into the question

F12 quoted the scope's words; `_run_host_cases()`'s "printed no Skill evals note (exit N): <last>" and "exited N: <last>" don't.

Evidence: scripts/sdlc.py:4726
Class: untrusted process output placed in an approval prompt (F12's, for `run`)
Disposition: recorded
By: ship-security

## F16. [nit] [contract] The runner guard compares only the resolved path, so a changed symlink pointing outside the checkout or at an ignored file gets through

A word is also matched only as a whole `shlex` word against the checkout's top (`cd tools && ./cases` resolves `./cases` from the top). Running from the base branch's own tree (2026-12-08-26) would close it with the rest.

Evidence: scripts/sdlc.py:4457
Class: a path check made on the symlink's target rather than the name the command uses
Disposition: recorded
By: ship-security

## Evidence

$ uv run --quiet --script scripts/sdlc.py cases
available True cases 9 scope None

$ uv run --quiet --script scripts/sdlc.py config
warnings [] cases {'scope': None, 'run': None}

$ uv run --group dev pytest -q -m portable -n 4
1494 passed, 30 skipped in 229.55s (0:03:49)
