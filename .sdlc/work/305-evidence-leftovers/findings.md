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

Skill evals: ran, 2 of 3; environment: ship; run: .sdlc/reports/cases-2026-12-08-1
Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] In a worktree session, `_stayed()` gets the same `own` set as the citation, which includes the bare `<path-to-clone>`.

plugins/factory/scripts/evidence.py:682: In a worktree session, `_stayed()` gets the same `own` set as the citation, which includes the bare `<path-to-clone>`. In a recorded call that bare mark means the main checkout, so a `cd` there is not seen as leaving. I confirmed that a citation of `cd <path-to-clone>/.claude/worktrees/305-x && pytest -q` is satisfied by a recorded `cd <path-to-clone> && pytest -q`, and also by `cd <path-to-clone>` followed by `pytest -q`. A run in the main checkout therefore vouches for the worktree, which breaks 300's one-way rule and the intent's "a `cd` into any other directory still has to have run". Fix: give `_stayed()` only the session's own marked path, `{factory._placeholders(root.as_posix(), root)}`, and keep the bare mark for the citation side (`_home_cd()`) alone. In a main-checkout session the two are the same, so nothing changes there. Add a test in a real worktree (`_in_tree`) where both call shapes above are still refused with `CITED_NEVER_RAN`.

Evidence: plugins/factory/scripts/evidence.py:682
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `CD_MOVES_RE` misses a `cd` after `{`, `then`, `do` or `else`.

plugins/factory/scripts/evidence.py:325: `CD_MOVES_RE` misses a `cd` after `{`, `then`, `do` or `else`. With `{ cd /opt/x; }` or `for d in /opt/x; do cd $d; done` followed by `pytest -q`, `_stayed()` is still true, so a run elsewhere satisfies the home citation. Match those openers too and add one case to `test_a_cd_elsewhere_still_has_to_have_run`

Evidence: plugins/factory/scripts/evidence.py:325
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [correctness] `_linked_main()` only learns of a symlink from `root`'s own path.

plugins/factory/scripts/factory.py:4364: `_linked_main()` only learns of a symlink from `root`'s own path. `repo_root()` takes `git rev-parse --show-toplevel`, which as far as I know returns the resolved path. If so, a production run never marks a citation written through a link, and the new test passes only because it hands in a linked `root`. Running the factory from a symlinked checkout and checking what `root` it passes would settle it

Evidence: plugins/factory/scripts/factory.py:4364
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [contract] `CD_MOVES_RE` sees only `cd`, `pushd` and `popd`.

plugins/factory/scripts/evidence.py:325: `CD_MOVES_RE` sees only `cd`, `pushd` and `popd`. A call that runs elsewhere through `git -C`, `uv run --directory` or `env -C` still counts as having stayed home. This is harmless today, since the remainder still has to match a part the session ran, but a one-line comment would stop a later change from leaning on `_stayed()` too much.

Evidence: plugins/factory/scripts/evidence.py:325
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F5. [nit] [correctness] no case has the session itself run `cd <own checkout> && …` (or `cd <path-to-clone>; …`) before a cited home `cd`.

tests/test_evidence_record.py:1057: no case has the session itself run `cd <own checkout> && …` (or `cd <path-to-clone>; …`) before a cited home `cd`. `_stayed()` could count every `cd` as a move and all three new tests would still pass; add one such call and assert no problem

Evidence: tests/test_evidence_record.py:1057
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F6. [nit] [correctness] only `cd` is tried as a move away; add a `pushd /opt/elsewhere` call and a `popd` call, which `CD_MOVES_RE` also names

tests/test_evidence_record.py:1065: only `cd` is tried as a move away; add a `pushd /opt/elsewhere` call and a `popd` call, which `CD_MOVES_RE` also names

Evidence: tests/test_evidence_record.py:1065
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [correctness] `_linked_main()`'s fallback, where `root`'s path doesn't end in its place under the main checkout (a worktree that is itself a symlink), has no case

tests/test_hand_gate.py:283: `_linked_main()`'s fallback, where `root`'s path doesn't end in its place under the main checkout (a worktree that is itself a symlink), has no case

Evidence: tests/test_hand_gate.py:283
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F8. [nit] [correctness] `assert not hasattr(sdlc, "EVIDENCE_EXIT_RE")` can only fail if the change is reverted; drop the line, since the behaviour assertions above it already prove the reader is gone

tests/test_findings.py:662: `assert not hasattr(sdlc, "EVIDENCE_EXIT_RE")` can only fail if the change is reverted; drop the line, since the behaviour assertions above it already prove the reader is gone

Evidence: tests/test_findings.py:662
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [important] [correctness] `_placeholders()` still doesn't write a main checkout path reached through a symlink as `<path-to-clone>` in a real run.

plugins/factory/scripts/factory.py:4364: `_placeholders()` still doesn't write a main checkout path reached through a symlink as `<path-to-clone>` in a real run. `factory.py` takes its root from git, which resolves the link, so `_linked_main()` returns the resolved main checkout; from a linked cwd, `<link>/repo/x` came out as `<tmp>/…/link/repo/x`. Outcome 2 says it is marked whether reached directly or through a symlink, and the Approach says to resolve symlinks before comparing. Resolve the paths found in the text, in this and the `factory_records.py` copy, and test with the resolved root that `repo_root()` gives, since the current test passes a linked root that no run has.

Evidence: plugins/factory/scripts/factory.py:4364
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F10. [pre-existing] [correctness] it tells ship that a factory run's `## Evidence` holds "each command with its output and exit".

skills/ship/factory.md:20: it tells ship that a factory run's `## Evidence` holds "each command with its output and exit". The builder and behaviour reviewer are told to write neither (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`), so whoever ships may look for exits that aren't there, or treat their absence as a gap.

Evidence: skills/ship/factory.md:20
Class: ux review, round 1
Disposition: recorded
By: ux

## F11. [pre-existing] [context] it says the builder reports and behaviour check end with `## Evidence` holding "each command with its output and exit".

skills/ship/factory.md:20: it says the builder reports and behaviour check end with `## Evidence` holding "each command with its output and exit". The factory's agents cite `$ ` lines only, with no `exit:` line and no copied output (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`). Each exit and output is in the reply's evidence record, `build/*.evidence.md`.

Evidence: skills/ship/factory.md:20
Class: docs review, round 1
Disposition: recorded
By: docs

## F12. [nit] [correctness] `_through_links()` drops a trailing `/`, because `Path.resolve()` removes it.

plugins/factory/scripts/factory.py:4384: `_through_links()` drops a trailing `/`, because `Path.resolve()` removes it. `<link>/repo/dir/` becomes `<path-to-clone>/dir`, while the direct path stays `<path-to-clone>/dir/`, so a citation through the link wouldn't match a direct run written with the slash. Keep the slash when `m[0]` ends in one, in both copies

Evidence: plugins/factory/scripts/factory.py:4384
Class: code review, round 2
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F13. [nit] [correctness] the `else` opener in `CD_MOVES_RE` has no case of its own, since the `then cd /opt/x` in the same call already counts as a move; use `then true; else cd /opt/x`

tests/test_evidence_record.py:1078: the `else` opener in `CD_MOVES_RE` has no case of its own, since the `then cd /opt/x` in the same call already counts as a move; use `then true; else cd /opt/x`

Evidence: tests/test_evidence_record.py:1078
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F14. [important] [correctness] `_through_links()` drops a path's trailing `/` when the main checkout is reached through a symlink.

plugins/factory/scripts/factory.py:4385: `_through_links()` drops a path's trailing `/` when the main checkout is reached through a symlink. `ls <link>/repo/*.py` is recorded as `ls <path-to-clone>*.py`, while the direct path gives `ls <path-to-clone>/*.py`, so citing `ls <path-to-clone>/*.py` after the linked run is refused with "the session never ran it". `<link>/repo/src/` also becomes `<path-to-clone>/src`. Outcome 2 says the checkout is marked the same whether reached directly or through a symlink. Keep the matched text's trailing `/` in this and the copy at `scripts/factory_records.py:1425`, and test a linked path followed by a glob.

Evidence: plugins/factory/scripts/factory.py:4385
Class: behaviour review, round 2
Disposition: fixed
By: behaviour

## F15. [important] [correctness] `_through_links()` resolves the whole path, so it also follows symlinks inside the checkout.

plugins/factory/scripts/factory.py:4383: `_through_links()` resolves the whole path, so it also follows symlinks inside the checkout. When the checkout is reached through a symlink and the file is itself a link out of it (as `.venv/bin/python` usually is), the path is left unmarked. Citing `<path-to-clone>/venv-python -V` after running `<link>/repo/venv-python -V` is refused with "the session never ran it", while the same citation after the direct run is accepted. Outcome 2 says the checkout is marked whether it is reached directly or through a symlink. Mark only the leading part of the path that resolves to the main checkout and keep the rest as written, in this and the copy in `scripts/factory_records.py:1410`, and test a linked path to an in-checkout symlink that points outside.

Evidence: plugins/factory/scripts/factory.py:4383
Class: behaviour review, round 3
Disposition: recorded
By: behaviour
