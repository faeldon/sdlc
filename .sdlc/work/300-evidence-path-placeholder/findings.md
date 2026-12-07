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

## F1. [important] [correctness] `_cloned()` rewrites every worktree path to the bare `<path-to-clone>` on both sides, so runs in the main checkout, this change's worktree and any other worktree all share one key.

plugins/factory/scripts/evidence.py:307: `_cloned()` rewrites every worktree path to the bare `<path-to-clone>` on both sides, so runs in the main checkout, this change's worktree and any other worktree all share one key. A citation can then borrow another command's run, which the intent's second outcome forbids. I confirmed it with `_expected_run()`: `cd <path-to-clone>/.claude/worktrees/300-a && pytest …` ran red, then `cd <path-to-clone> && pytest …` ran green (a builder checking the base). A citation naming the worktree is judged on the green main-checkout run, so the red is hidden. A run under `worktrees/999-b` also matches a citation naming `300-a`. Fix: make the match one-way. A citation that names a worktree path matches only a run in that same worktree. Only a citation's bare `<path-to-clone>` may also match a recorded `<path-to-clone>/.claude/worktrees/<this change's folder.name>`, never another worktree's. Apply the same rule to whole runs and parts. Add tests for both cases: the red worktree run followed by a green main run, cited by the worktree path, still reports exit 1; and another worktree's run reads "never ran".

Evidence: plugins/factory/scripts/evidence.py:307
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] a `!

plugins/factory/scripts/evidence.py:640: a `! X` citation that is now untelling under pipefail is told to "run it on its own, or join it with `&&`". Joining with `&&` can't help a negated citation, because the call's exit tells that part only when it is 0, which `!` rejects. Say "run it on its own" for a negated citation.

Evidence: plugins/factory/scripts/evidence.py:640
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [correctness] `_cloned()` rewrites every worktree path on both sides, so a citation that names one worktree matches a run in the main checkout or another worktree.

plugins/factory/scripts/evidence.py:307: `_cloned()` rewrites every worktree path on both sides, so a citation that names one worktree matches a run in the main checkout or another worktree. A red `uv run … <worktree>/scripts/sdlc.py config` followed by a green run of the main checkout's copy, citing the worktree's, now passes for the builder; without the rewrite it reads "its last run exited 1". `cd <worktree> && ./check.sh` red, then `cd <main> && ./check.sh` green, passes the same way. This breaks the intent's "a citation can't borrow another command's run" and "every other refusal reads as it does today". Let only a citation's bare `<path-to-clone>` stand for a worktree; a citation that spells out `.claude/worktrees/<name>` should match only that worktree's run. Add a test for the red-then-green case.

Evidence: plugins/factory/scripts/evidence.py:307
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F4. [nit] [context] the docstring says `<path-to-clone>` may stand for the main checkout or the worktree the command ran in, and "no other path".

plugins/factory/scripts/evidence.py:30-33: the docstring says `<path-to-clone>` may stand for the main checkout or the worktree the command ran in, and "no other path". `_cloned()` rewrites any worktree under `.claude/worktrees/`, so a run in a sibling worktree gets the same key. Say "any worktree of this checkout".

Evidence: plugins/factory/scripts/evidence.py:30-33
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F5. [nit] [context] "cited as `$ <command>`, exactly as it ran it" leaves out the `<path-to-clone>` form the check now accepts.

plugins/factory/README.md:351: "cited as `$ <command>`, exactly as it ran it" leaves out the `<path-to-clone>` form the check now accepts. Line 358 already points to the docstring for the check's rules, so adding "paths" to that parenthesis would be enough.

Evidence: plugins/factory/README.md:351
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [pre-existing] [correctness] `_placeholders()`, given a worktree, doesn't write the main checkout's path as `<path-to-clone>` when that path goes through a symlink.

plugins/factory/scripts/factory.py:4298: `_placeholders()`, given a worktree, doesn't write the main checkout's path as `<path-to-clone>` when that path goes through a symlink. In a scratch repo the path through the link came out as `<tmp>/…/link/repo/x`, while the resolved path came out as `<path-to-clone>/x`.

Evidence: plugins/factory/scripts/factory.py:4298
Class: behaviour review, round 2
Disposition: recorded
By: behaviour

## F7. [pre-existing] [correctness] `_placeholders()` takes the main checkout's path from git, which gives the resolved form.

plugins/factory/scripts/factory.py:4322: `_placeholders()` takes the main checkout's path from git, which gives the resolved form. A command that reaches the checkout through a symlink (a scratch repo under `/tmp` on macOS) isn't rewritten to `<path-to-clone>`, so a placeholder citation of it reads as "the session never ran it"

Evidence: plugins/factory/scripts/factory.py:4322
Class: behaviour review, landing round 1
Disposition: recorded
By: behaviour
