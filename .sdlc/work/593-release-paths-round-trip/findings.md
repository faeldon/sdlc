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

## F1. [nit] [correctness] `_release_unready()` still reads `ls-tree … -z` through the strict `sdlc._git()`, then splits on `\0` by hand.

scripts/closing.py:3989: `_release_unready()` still reads `ls-tree … -z` through the strict `sdlc._git()`, then splits on `\0` by hand. This is the one release-path read that 593 left on the strict decode. It only sees `report["files"]`, which looks empty before a release's commands run, so I couldn't show it raising. Switch it to `sdlc._git_paths()` so no path read in the release code can raise

Evidence: scripts/closing.py:3989
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F2. [nit] [correctness] `_git_paths()` and the new `_json_text()` have no unit test of their own.

scripts/sdlc.py:1272: `_git_paths()` and the new `_json_text()` have no unit test of their own. The release tests cover them end to end, and those tests need a filesystem that accepts the name. The `index` variant runs on any disk, but a small direct test of `_json_text` on a surrogate string would run everywhere

Evidence: scripts/sdlc.py:1272
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [pre-existing] [contract] a proposed release's `add -f -- *report["files"]` reads each name as a pathspec, not a literal path.

scripts/closing.py:4086: a proposed release's `add -f -- *report["files"]` reads each name as a pathspec, not a literal path. The local release's `git add` (scripts/sdlc.py:11019) and `_put_back()`'s `reset` and `checkout` (scripts/sdlc.py:10543–10545) do the same. A tracked file named `*` or `[ab]` that `after_bump` or `prepare` changes therefore matches other files too. I tried it in a scratch repo: with a tracked file named `*`, `read-tree HEAD` and then `add -f -- '*'` in a separate index also staged an ignored `secret.env`. The `swept` check compares only against `report["files"]`, so it wouldn't catch that file, and the release commit would push it to the remote. Fix: run these calls with `--literal-pathspecs` (or `GIT_LITERAL_PATHSPECS=1` in their env), as closing.py:5042 already does.

Evidence: scripts/closing.py:4086
Class: security review, round 1
Disposition: recorded
By: security

## F4. [nit] [correctness] `odd_name()` and `odd_text()` are imported by another test module as helpers (`rel.ODD_STEPS`).

`tests/test_release.py:1228`: `odd_name()` and `odd_text()` are imported by another test module as helpers (`rel.ODD_STEPS`). A shared helper module would be cleaner than cross-importing test files.

Evidence: tests/test_release.py:1228
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] scripts/sdlc.py:`_json_text`: the new `\udcXX` JSON escape for a non-UTF-8 name is only in the docstring.

scripts/sdlc.py:`_json_text`: the new `\udcXX` JSON escape for a non-UTF-8 name is only in the docstring. That is enough for a case this rare.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
