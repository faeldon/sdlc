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

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the `# fmt: skip` wrapping of the `unseen = …` expression is awkward.

plugins/factory/scripts/factory.py:6717: the `# fmt: skip` wrapping of the `unseen = …` expression is awkward. A local `entries = landing._status_entries(root) or []` line would read better and let ruff format it.

Evidence: plugins/factory/scripts/factory.py:6717
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `KEPT_APART`'s `("factory.py", "landing")` reason says "a name shared by chance".

tests/test_modules.py: `KEPT_APART`'s `("factory.py", "landing")` reason says "a name shared by chance". That is accurate, but the pair could be dropped altogether by renaming the factory's binding, which the spec rejected as out of scope.

Evidence: tests/test_modules.py
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [contract] `untracked_outside()` could refuse (or treat as "exempt nothing") an `own` whose resolved path leaves `root` or differs from its unresolved relative path, so a symlinked `.sdlc/work` can't widen what it exempts

plugins/factory/scripts/landing.py:406: `untracked_outside()` could refuse (or treat as "exempt nothing") an `own` whose resolved path leaves `root` or differs from its unresolved relative path, so a symlinked `.sdlc/work` can't widen what it exempts

Evidence: plugins/factory/scripts/landing.py:406
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F4. [nit] [context] the substring example changed from `_untracked_outside(`/`_all_untracked_outside(` to `_terms(`/`_main_terms(`.

docs/CONTRIBUTING.md:213: the substring example changed from `_untracked_outside(`/`_all_untracked_outside(` to `_terms(`/`_main_terms(`. Both names exist now, so it is true. It no longer comes from the one history it cited ("502"), but it still illustrates the point.

Evidence: docs/CONTRIBUTING.md:213
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
