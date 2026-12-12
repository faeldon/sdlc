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

## F1. [important] [correctness] `_plugin_version()` reads `Sdlc-Runtime` `plugin=`, which holds only the version of the plugin that closed the change.

scripts/retro.py:920: `_plugin_version()` reads `Sdlc-Runtime` `plugin=`, which holds only the version of the plugin that closed the change. `closing.py:541` passes `sdlc.plugin_version()` alone, and `docs/REFERENCE.md:2065` says "`plugin` is this plugin's version at close". So a change built on 1.12.0 and closed on 1.13.0 is counted under 1.13.0, and `mixed` can't arise from a trailer close writes. The new text says the opposite: "the plugin version each ran on", and no change is "counted under a version it only partly ran on". A reader would use the table to tie the cost rise to a version the change may not have run on. Under the default below, say "the version at close" in the `_plugin_version()` and `_cost()` docstrings, the `_cost_text()` docstring and the report's heading or column (e.g. "By plugin version at close"), updating the test's header strings. In `docs/REFERENCE.md:1682-1685`, say the same, drop the "only partly ran on" promise, and say `mixed` applies only to a trailer naming several versions, which close doesn't write.

Evidence: scripts/retro.py:920
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] the edited line was left unwrapped, much longer than its neighbours

docs/REFERENCE.md:1693: the edited line was left unwrapped, much longer than its neighbours

Evidence: docs/REFERENCE.md:1693
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] no test has a numbered version and `mixed` or `unrecorded` in the same tier, so `_version_order`'s "those two go last" rule would not fail if broken

tests/test_retro.py:4410: no test has a numbered version and `mixed` or `unrecorded` in the same tier, so `_version_order`'s "those two go last" rule would not fail if broken

Evidence: tests/test_retro.py:4410
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F4. [important] [context] the new text says `per_version` splits by "the plugin version each ran on", counts a change that ran on more than one as `mixed`, and never counts a change "under a version it only partly ran on".

docs/REFERENCE.md:1682: the new text says `per_version` splits by "the plugin version each ran on", counts a change that ran on more than one as `mixed`, and never counts a change "under a version it only partly ran on". That is false. `Sdlc-Runtime` `plugin=` is only the version running when the change closed: `scripts/closing.py:541` passes `sdlc.plugin_version()` alone, and *Metrics* at docs/REFERENCE.md:2063 says "`plugin` is this plugin's version at close". So a change built on one version and closed on the next counts wholly under the closing one, and close never writes a line that would read as `mixed`. Edit the sentence to: "`per_version` splits the same changes by tier and then by the plugin version each was closed with, its `Sdlc-Runtime` `plugin=` (see *Metrics*), each group in `per_change`'s shape. That is the version at close alone, so a change that spanned an upgrade counts under the later one. A line naming more than one version, which close doesn't write, is `mixed`, and a change that recorded none is `unrecorded`."

Evidence: docs/REFERENCE.md:1682
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [context] the edited paragraph's last lines are unevenly wrapped, with one far longer than the lines around it; rewrap it (and line 1684)

docs/REFERENCE.md:1693: the edited paragraph's last lines are unevenly wrapped, with one far longer than the lines around it; rewrap it (and line 1684)

Evidence: docs/REFERENCE.md:1693
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
