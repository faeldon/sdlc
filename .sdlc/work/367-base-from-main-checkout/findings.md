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

## F1. [nit] [correctness] the open item says a worktree's config could shrink the context docs ship checks, but ship takes `context` from `preflight`, which already passes the main checkout's trunk to `_context_report()`.

.sdlc/work/367-base-from-main-checkout/notes.md:28: the open item says a worktree's config could shrink the context docs ship checks, but ship takes `context` from `preflight`, which already passes the main checkout's trunk to `_context_report()`. Only a direct `sdlc.py context` run without `--base` is affected, so ship shouldn't file the item as worded

Evidence: .sdlc/work/367-base-from-main-checkout/notes.md:28
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [pre-existing] [correctness] `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given.

scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diffed against. I read this in the code and did not run it.

Evidence: scripts/sdlc.py:12135
Class: behaviour review, round 1
Disposition: recorded
By: behaviour
