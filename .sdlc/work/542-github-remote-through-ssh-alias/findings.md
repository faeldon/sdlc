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

## F1. [nit] [correctness] the alias fallback also runs `ssh -G github.com` for a `git@github.com:…` remote of another repo, though the intent asks ssh only for a host that isn't `github.com`; skip hosts that are already `github.com` and compare the path directly, or leave it, since the answer is normally the same

scripts/trackers/github.py:196: the alias fallback also runs `ssh -G github.com` for a `git@github.com:…` remote of another repo, though the intent asks ssh only for a host that isn't `github.com`; skip hosts that are already `github.com` and compare the path directly, or leave it, since the answer is normally the same

Evidence: scripts/trackers/github.py:196
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] the new pattern allows for the ` [blob:none]` suffix a partial clone adds after `(fetch)`, which the old parsing also handled, but I found no test for it in `tests/test_pull_review.py`, so dropping the group could go unnoticed

scripts/trackers/github.py:190: the new pattern allows for the ` [blob:none]` suffix a partial clone adds after `(fetch)`, which the old parsing also handled, but I found no test for it in `tests/test_pull_review.py`, so dropping the group could go unnoticed

Evidence: scripts/trackers/github.py:190
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [important] [correctness] the Outcome's "with a timeout" has no test that would fail without it.

tests/test_pull_review.py: the Outcome's "with a timeout" has no test that would fail without it. In `test_with_no_ssh_to_ask_a_remote_is_read_as_written[hangs]` the fake is `exec sleep 30`, then exits 0 with no output. With `timeout=SSH_TIMEOUT` removed from `_ssh_host()`, the test still gets `(False, False)` and passes, only about 30 s slower per call. Make the hanging fake answer after the deadline, e.g. `#!/bin/sh\nsleep 3\necho "hostname github.com"\n` with `SSH_TIMEOUT` patched to 0.2. The `(False, False)` assertion then fails without the timeout, with no timing assertion needed.

Evidence: tests/test_pull_review.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [nit] [correctness] no case has the fake `ssh` print a mixed-case hostname (`GitHub.com`), so the `.lower()` on ssh's answer is untested

tests/test_pull_review.py:349: no case has the fake `ssh` print a mixed-case hostname (`GitHub.com`), so the `.lower()` on ssh's answer is untested

Evidence: tests/test_pull_review.py:349
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F5. [nit] [context] the inserted sentences leave the line "labelled `sdlc`, `tier: N`, `stage: <stage>`" wrapped much shorter than its neighbours; reflow the paragraph

docs/REFERENCE.md:1772: the inserted sentences leave the line "labelled `sdlc`, `tier: N`, `stage: <stage>`" wrapped much shorter than its neighbours; reflow the paragraph

Evidence: docs/REFERENCE.md:1772
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F6. [nit] [correctness] an alias whose `HostName` is `ssh.github.com`, GitHub's port-443 setup, is still not GitHub's, though the same host written in the URL is

`Host github-work` / `HostName ssh.github.com` / `Port 443` gives `hostname ssh.github.com` from `ssh -G`, and `_alias_path()` takes an alias only when that is exactly `github.com`, so `unavailable()` and `review-pr` still refuse it; `ssh://git@ssh.github.com:443/o/r.git` written out passes the literal match. The approver settled D1 as `github.com` only, from the Outcome's wording; `ssh.github.com` is GitHub's own host, not another one, so the one fact "is this host GitHub's" is read two ways.

Evidence: scripts/trackers/github.py:196
Class: two readers of one fact that disagree
Disposition: fixed
By: fresh

## F7. [nit] [correctness] `test_the_remote_is_known_in_every_form_people_have` now runs the machine's real `ssh -G` and reads the developer's own ssh configuration

Its `git@github.com:o/r2.git` and `git@notgithub.com:o/r.git` cases miss the literal match, so `_remote_of()` falls back to `_alias_path()`, which runs the real `ssh` on `PATH`: the test's answer now depends on that machine's `~/.ssh/config`, and the gate runs whatever `Match exec` it holds.

Evidence: tests/test_pull_review.py:338
Class: works only here
Disposition: fixed
By: fresh

## F8. [nit] [context] REFERENCE.md and the alias test's docstring still say an alias counts only when ssh names `github.com`, which F6's fix made incomplete

`docs/REFERENCE.md` says an alias "counts when `ssh -G` gives its `hostname` as `github.com`", so someone on GitHub's port-443 setup (`HostName ssh.github.com`) would read their alias as unsupported, though the code now takes it; the docstring of `test_an_ssh_alias_is_the_host_ssh_says_it_is` says the same.

Evidence: docs/REFERENCE.md:1773
Class: a doc stating a rule the fix widened
Disposition: fixed
By: fresh
