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
>
> Fresh review: ran, on the fixes since round 1

## F1. [nit] [correctness] `_replay` runs `git show` and `git cat-file` through bare `subprocess.run` with no `encoding`.

plugins/factory/scripts/landing.py:3436: `_replay` runs `git show` and `git cat-file` through bare `subprocess.run` with no `encoding`. This is fine for bytes, but it is a different style from `factory._git`, which every other call here uses.

Evidence: plugins/factory/scripts/landing.py:3436
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [contract] `_conflict_stages()` discards the mode field, so `_replay()` can't refuse a symlink (mode 120000), and `write_bytes` follows a symlink at the conflicted path out of the worktree; keep the mode and don't replay a path that is a symlink

plugins/factory/scripts/landing.py:3417: `_conflict_stages()` discards the mode field, so `_replay()` can't refuse a symlink (mode 120000), and `write_bytes` follows a symlink at the conflicted path out of the worktree; keep the mode and don't replay a path that is a symlink

Evidence: plugins/factory/scripts/landing.py:3417
Class: security review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F3. [nit] [correctness] the added sentence about `behind` runs onto a line much longer than the file's wrap (`…so you see it before the yes.

plugins/factory/README.md: the added sentence about `behind` runs onto a line much longer than the file's wrap (`…so you see it before the yes. Then the changes close in order, each by close's fast-forward…`).

Evidence: plugins/factory/README.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [nit] [context] the new `[land] behind` clause makes this line much longer than the paragraph's wrap width {docs S low}.

docs/REFERENCE.md:1753: the new `[land] behind` clause makes this line much longer than the paragraph's wrap width {docs S low}.

Evidence: docs/REFERENCE.md:1753
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F5. [nit] [context] plugins/factory/README.md:118 and plugins/factory/skills/land/SKILL.md:239: both also run past the wrap width after the edit {docs S low}.

plugins/factory/README.md:118 and plugins/factory/skills/land/SKILL.md:239: both also run past the wrap width after the edit {docs S low}.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F6. [important] [correctness] The template's join-lines example still fails on a rewrap of indented prose, the case that caused the incident.

`tr '\n' ' ' < <file> | grep -qF '…'` turns each newline into one space but keeps a continuation
line's indentation, so a rewrapped markdown bullet (AGENTS.md's continue with two spaces) or a
docstring (four or more) joins to `that   wraps`, and `grep -qF 'that wraps'` still fails with the
text all there; the intent's incident was exactly such prose. The change's own `checks.md` adds
`tr -s ' '` for this reason. R15's test writes unindented text, so it passes for a narrower reason.

Evidence: templates/checks.md:13, plugins/factory/agents/builder.md:95, plugins/factory/agents/reviewer-test.md:55, tests/test_land.py:3324
Class: a rule tested only on the easy input, not on the input that caused the bug
Disposition: fixed
Fix: in templates/checks.md and plugins/factory/agents/builder.md replace `tr '\n' ' ' < <file> | grep -qF '…'` with `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`; in reviewer-test.md say "join the file's lines and squeeze its spaces first"; in R15's test write NOTES.md as "- This is a phrase that\n  wraps across two lines.\n" so the old example fails; then rerun `sdlc.py record`.
By: fresh
