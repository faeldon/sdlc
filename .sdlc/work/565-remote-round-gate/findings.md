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

## F1. [nit] [correctness] A shard whose files all have every test deselected by `--round` would exit pytest 5, which reads as a red `pytest` step.

tests/remote_gate.py:186: A shard whose files all have every test deselected by `--round` would exit pytest 5, which reads as a red `pytest` step. It is very unlikely with about 100 files over 4 shards, since left-out files still hold non-`tmp_path` tests. Mapping exit 5 to pass in `shard()` would close it.

Evidence: tests/remote_gate.py:186
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `poll()` measures `START_WAIT` from the dispatch, but `find()` can already have spent most of it waiting for the run to appear.

tests/remote_gate.py:471: `poll()` measures `START_WAIT` from the dispatch, but `find()` can already have spent most of it waiting for the run to appear. A run found late gets almost no time to start a job. Restarting the clock once the run is found would fix it.

Evidence: tests/remote_gate.py:471
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [important] [contract] The helper never checks that the mirror is private.

tests/remote_gate.py:325-338: The helper never checks that the mirror is private. The whole case for a push with no question in front of it rests on that (spec, *Contracts touched*: "It goes only to that private mirror"), and so does the rule that run records never reach a public repo. `attempt()` accepts any `<owner>/<name>` in `git config gate.mirror`. If that names a public repo, every round pushes to it a commit of the worktree as it stands: the uncommitted change folder, with its `runs/*.sessions`, `costs.jsonl` and the agents' drafts, plus any untracked file that isn't ignored. This repo's public `origin` counts, since the shape check accepts it and the person's `gh` login can push there. It also dispatches a run whose logs are public. Deleting the ref afterwards doesn't undo it: anyone fetching `refs/gates/*` during the run gets the commit, and GitHub keeps the objects reachable by sha. Three ways it happens: a typo, a mirror later made public, or a builder session (which has `Bash`) running `git config gate.mirror`. Fix: once the mirror is read and before `scratch_commit()`, ask `gh api repos/{mirror} --jq .private` and raise `Fallback("the gate mirror is not a private repo")` unless it prints `true`. Add a test: the stand-in `gh` answers `false`, and the run exits 75 with the bare mirror receiving nothing (the R3 test's shape). Also have *The round gate off this machine*, step 3, say the mirror must be private and that the gate refuses one that isn't.

Evidence: tests/remote_gate.py:325-338
Class: security review, round 1
Disposition: fixed
By: security

## F4. [nit] [contract] Telling a missing workflow from another `gh api` failure by searching stderr for "404" or "Not Found" depends on `gh`'s wording.

tests/remote_gate.py:377: Telling a missing workflow from another `gh api` failure by searching stderr for "404" or "Not Found" depends on `gh`'s wording. Either branch falls back, so only the message is at stake

Evidence: tests/remote_gate.py:377
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [correctness] the signal, poll and budget tests rely on stand-ins and a faked clock, which is right for these boundaries.

tests/test_remote_gate.py: the signal, poll and budget tests rely on stand-ins and a faked clock, which is right for these boundaries. A real round-trip against a live mirror stays with the person's Verification steps.

Evidence: tests/test_remote_gate.py
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F6. [nit] [context] docs/CONTRIBUTING.md:~129: the new *round gate* paragraph breaks its line wrap, with one short line before `which \`tmp_path\``.

docs/CONTRIBUTING.md:~129: the new *round gate* paragraph breaks its line wrap, with one short line before `which \`tmp_path\``. Re-wrap it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [context] docs/CONTRIBUTING.md:~385: the *Design philosophy* intro pointing to `PRODUCT.md`'s Principles is unrelated to this change.

docs/CONTRIBUTING.md:~385: the *Design philosophy* intro pointing to `PRODUCT.md`'s Principles is unrelated to this change. It is true, so I'm leaving it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [contract] The privacy check goes to `GH_HOST` when it is set, but the push always goes to github.com.

tests/remote_gate.py:333: The privacy check goes to `GH_HOST` when it is set, but the push always goes to github.com. Pin the call with `--hostname github.com` so the check and the push name the same host

Evidence: tests/remote_gate.py:333
Class: security review, round 2
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: security

## F9. [pre-existing] [context] docs/CONTRIBUTING.md:~150: "`./check.sh --rest` (484)" is described as "run by hand".

docs/CONTRIBUTING.md:~150: "`./check.sh --rest` (484)" is described as "run by hand". I'd call it true but unverified. I left `docs/REFERENCE.md`'s `land_rest` text alone, since it is the host-facing contract and this repo simply sets none.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: recorded
By: docs
