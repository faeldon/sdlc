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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-25-3
Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] skills/setup/tune.md:~50: The seed template runs two lines together.

skills/setup/tune.md:~50: The seed template runs two lines together. The placeholder `<The figure and its n, … a word and a colon.>` has no newline before `Theme: <a word the register already uses>`, so they sit on one line. A model that copies the template faithfully shows an entry whose `Theme:` isn't on its own line. The register reader needs `Theme:` on its own line, and `entry_problems()` and `inbox-commit` may refuse it. R17 requires each seed to appear in the preview exactly as it will be appended. Fix: put a line break after the placeholder's closing `>`, so `Theme:` and `Raised <date>.` each start their own line, as in `skills/idea/SKILL.md`'s entry format.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] scripts/retro.py `_tune_figures`: this function is long and builds several closures, so it will be hard to extend.

scripts/retro.py `_tune_figures`: this function is long and builds several closures, so it will be hard to extend. Splitting out the per-key tables would help.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [contract] [docs] skills/setup/tune.md:47: the seed template's body prompt ends `…a word and a colon.>Theme: <…>` on one line, so the `Theme:` line runs into the body prompt; put `Theme:` on its own line, as the register's entries have it

[docs] skills/setup/tune.md:47: the seed template's body prompt ends `…a word and a colon.>Theme: <…>` on one line, so the `Theme:` line runs into the body prompt; put `Theme:` on its own line, as the register's entries have it

Evidence: reviews/round-1/security.md
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F4. [important] [correctness] the seed template runs the body placeholder into the Theme line (`...a word and a colon.>Theme: <a word ...>`).

skills/setup/tune.md:53: the seed template runs the body placeholder into the Theme line (`...a word and a colon.>Theme: <a word ...>`). A seed drafted from it puts `Theme:` at the end of the body's last line, and the `Theme:` line then isn't a line of its own. `/sdlc:idea`'s entry shape, `skills/idea/SKILL.md:120-128`, has it on its own line, and the register reads it as a line. Put a newline before `Theme:`.

Evidence: skills/setup/tune.md:53
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F5. [nit] [context] the rewording drops two true statements: that a wrong `complete` skips a host's setup without a word, and the "staged by literal pathspec" detail of `setup-commit`.

AGENTS.md:311-325: the rewording drops two true statements: that a wrong `complete` skips a host's setup without a word, and the "staged by literal pathspec" detail of `setup-commit`. The spec (line 110) asks for a reword within the section's length limit, so this is deliberate.

Evidence: AGENTS.md:311-325
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] `_tune_figures` is long and builds several closures, so it will be hard to extend.

scripts/retro.py:7248: `_tune_figures` is long and builds several closures, so it will be hard to extend. Splitting out the per-key tables would help.

Evidence: scripts/retro.py:7248
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [context] docs/REFERENCE.md, *Fitting the settings…*: it states "the last 30 closed changes", but I did not trace that figure to a named constant.

docs/REFERENCE.md, *Fitting the settings…*: it states "the last 30 closed changes", but I did not trace that figure to a named constant. `ARCH_LOOKBACK = 30` is a retro constant I found, and I did not confirm it is the one `tune` uses. I'd confirm this if the number ever changes.

Evidence: reviews/land-5/docs.md
Class: docs review, landing round 5
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
