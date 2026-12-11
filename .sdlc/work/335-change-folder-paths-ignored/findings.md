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

Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-11-1

## F1. [nit] [correctness] `seed_command()`'s docstring still says `/sdlc:setup` is named "while `.sdlc/work/` is ignored", but `next_up()` now passes `ignored=True` for an ignored part of a change's folder too; say both

scripts/sdlc.py:9034: `seed_command()`'s docstring still says `/sdlc:setup` is named "while `.sdlc/work/` is ignored", but `next_up()` now passes `ignored=True` for an ignored part of a change's folder too; say both

Evidence: scripts/sdlc.py:9034
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F2. [nit] [correctness] `_ours()` accepts only the top-level names in `PROBE_PATHS`, so the plugin's own `decision-<n>.md` (a restarted run's archived decision) is never checked at ship, and a rule matching only that file would drop it.

scripts/sdlc.py:963: `_ours()` accepts only the top-level names in `PROBE_PATHS`, so the plugin's own `decision-<n>.md` (a restarted run's archived decision) is never checked at ship, and a rule matching only that file would drop it. This follows R9's wording; matching it too would close the gap

Evidence: scripts/sdlc.py:963
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] when `.sdlc/work/` itself is ignored, `config` warns twice, adding a second warning about `000-probe` paths.

scripts/sdlc.py:744: when `.sdlc/work/` itself is ignored, `config` warns twice, adding a second warning about `000-probe` paths. `new`, `vet` and `readiness` give today's message alone; append the second warning only when `ignored` is false

Evidence: scripts/sdlc.py:744
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [important] [correctness] R9's check of the files actually in the folder has no test that would fail without it, because every ignored file a test writes (`runs/builder.sessions`) is also in `PROBE_PATHS`; with `sdlc._ours` forced to return False all 14 tests still pass.

tests/test_folder_ignores.py: R9's check of the files actually in the folder has no test that would fail without it, because every ignored file a test writes (`runs/builder.sessions`) is also in `PROBE_PATHS`; with `sdlc._ours` forced to return False all 14 tests still pass. Add a ship test that writes a plugin file the probes don't name (e.g. `runs/reviewer-code.sessions` or `build/round-2.md`), ignores only that name, and asserts exit 1, the path and rule in stderr, `Not stamping.` and nothing staged.

Evidence: tests/test_folder_ignores.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] R10 is only tested with dotted names, so nothing fails if ship starts refusing on a host's non-dotted file at the folder's root; with `_ours` accepting every non-dotted path all 14 tests still pass.

tests/test_folder_ignores.py: R10 is only tested with dotted names, so nothing fails if ship starts refusing on a host's non-dotted file at the folder's root; with `_ours` accepting every non-dotted path all 14 tests still pass. In `test_ship_ignores_a_hidden_ignored_file` or a sibling test, also ignore and write a top-level file that isn't the plugin's (e.g. `Thumbs.db`) and assert ship still exits 0 and doesn't stage it.

Evidence: tests/test_folder_ignores.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [correctness] R11's test replaces `folder_ignores` entirely, so nothing proves the real function puts git's stderr into `errors`; pass a list in the `nowhere` case of `test_folder_ignores_names_the_rule` and assert it is filled

tests/test_folder_ignores.py:197: R11's test replaces `folder_ignores` entirely, so nothing proves the real function puts git's stderr into `errors`; pass a list in the `nowhere` case of `test_folder_ignores_names_the_rule` and assert it is filled

Evidence: tests/test_folder_ignores.py:197
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F7. [nit] [correctness] the R3 test doesn't assert that `notes.md`, `FINDINGS`, `ENTRIES`, `CHECKS` or `factory_records.RECORD_PROBES` are in `PROBE_PATHS`, so dropping one of the core names could go unnoticed

tests/test_folder_ignores.py:100: the R3 test doesn't assert that `notes.md`, `FINDINGS`, `ENTRIES`, `CHECKS` or `factory_records.RECORD_PROBES` are in `PROBE_PATHS`, so dropping one of the core names could go unnoticed

Evidence: tests/test_folder_ignores.py:100
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F8. [nit] [correctness] R5's `work.ignores: null` and R11's silence on None are only asserted for `analyze`, not for `config` or `readiness`

tests/test_folder_ignores.py:209: R5's `work.ignores: null` and R11's silence on None are only asserted for `analyze`, not for `config` or `readiness`

Evidence: tests/test_folder_ignores.py:209
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [correctness] no assertion here that a repo ignoring `.sdlc/work/` itself gets just one `ignored` problem from `analyze`

tests/test_folder_ignores.py:87: no assertion here that a repo ignoring `.sdlc/work/` itself gets just one `ignored` problem from `analyze`

Evidence: tests/test_folder_ignores.py:87
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F10. [nit] [context] "The main checkout stays on `main`" now trails the new ignore-rule text in the same paragraph, away from the `.claude/worktrees/` sentence it used to follow.

docs/REFERENCE.md:1128: "The main checkout stays on `main`" now trails the new ignore-rule text in the same paragraph, away from the `.claude/worktrees/` sentence it used to follow. Start it as its own paragraph.

Evidence: docs/REFERENCE.md:1128
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [context] the edited line was not rewrapped and runs well past the width of the lines around it.

docs/REFERENCE.md:746: the edited line was not rewrapped and runs well past the width of the lines around it.

Evidence: docs/REFERENCE.md:746
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
