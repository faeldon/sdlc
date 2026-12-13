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

## F1. [nit] [correctness] git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, because an empty `GIT_CONFIG_GLOBAL` doesn't turn them off.

tests/conftest.py:28: git's default global ignore and attributes files (`$XDG_CONFIG_HOME/git/ignore` and `attributes`, else `~/.config/git/…`) are still read, because an empty `GIT_CONFIG_GLOBAL` doesn't turn them off. A person's global ignore could still change a test's `git status` or `git add`, and the intent's open question names "a global ignore". Fix by setting `core.excludesFile` and `core.attributesFile` to empty files in the config the fixture writes. This rests on git's documented defaults; I didn't run it.

Evidence: tests/conftest.py:28
Class: code review, round 1
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: code

## F2. [important] [correctness] with `commit.gpgsign=true` in the global config, `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` fails (`git … commit -m 'ship 001-reopen'` exits 128), though it passes without that config.

tests/test_train.py:299: with `commit.gpgsign=true` in the global config, `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` fails (`git … commit -m 'ship 001-reopen'` exits 128), though it passes without that config. Its `monkeypatch.undo()` also removes the autouse fixture's `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_NOSYSTEM`, so the rest of the test reads the person's git config. The intent says every test reads none and the suite passes with signing on. Scope the patch with `with monkeypatch.context() as patched:` instead, or keep the isolation somewhere `undo()` can't remove it. The other `monkeypatch.undo()` calls drop the isolation the same way: `tests/test_train.py:1895`, `tests/test_land.py:4630`, `tests/test_host_cases.py:623`, `tests/test_evidence_record.py:471` and `tests/test_holding.py:393` and `:1078`.

Evidence: tests/test_train.py:299
Class: behaviour review, landing round 1
Disposition: fixed
By: behaviour
