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

## F1. [nit] [correctness] the `os.environ` check only reads the `env=` expression, so a variable holding `{**os.environ, ...}` passed as an override to `_git_run()` or `_go_on()` would put the plugin's `PATH` back unnoticed; also assert that no override dict in these scripts spreads `os.environ`

tests/test_modules.py:1030: the `os.environ` check only reads the `env=` expression, so a variable holding `{**os.environ, ...}` passed as an override to `_git_run()` or `_go_on()` would put the plugin's `PATH` back unnoticed; also assert that no override dict in these scripts spreads `os.environ`

Evidence: tests/test_modules.py:1030
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `len(lines) >= 2` doesn't show that one line came from close's `pre-commit`, since two `post-checkout` firings would also pass; have each hook log its own name and assert both appear

tests/test_adoption.py:533: `len(lines) >= 2` doesn't show that one line came from close's `pre-commit`, since two `post-checkout` firings would also pass; have each hook log its own name and assert both appear

Evidence: tests/test_adoption.py:533
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [important] [correctness] R3/R4 aren't proven for the resolve and landing rebases; putting `{**os.environ, "GIT_EDITOR": "true"}` back at `scripts/sdlc.py` `cmd_resolve()` (about line 6077) or `plugins/factory/scripts/landing.py` (about lines 2184 and 3876) lays the plugin's `PATH` and `VIRTUAL_ENV` back over `host_env()` and passes every new test, because `test_every_git_call_gets_git_env` reads only the `env=` of the `subprocess` call (`git_env(env)` / `factory.git_env(env)`), never the dict handed to it; add an assertion that no dict holding a `GIT_*` key in `scripts/` or the factory's scripts spreads another mapping, or a behaviour test that runs these paths with a fake plugin prefix and checks every git child's `PATH`

tests/test_modules.py: R3/R4 aren't proven for the resolve and landing rebases; putting `{**os.environ, "GIT_EDITOR": "true"}` back at `scripts/sdlc.py` `cmd_resolve()` (about line 6077) or `plugins/factory/scripts/landing.py` (about lines 2184 and 3876) lays the plugin's `PATH` and `VIRTUAL_ENV` back over `host_env()` and passes every new test, because `test_every_git_call_gets_git_env` reads only the `env=` of the `subprocess` call (`git_env(env)` / `factory.git_env(env)`), never the dict handed to it; add an assertion that no dict holding a `GIT_*` key in `scripts/` or the factory's scripts spreads another mapping, or a behaviour test that runs these paths with a fake plugin prefix and checks every git child's `PATH`

Evidence: tests/test_modules.py
Class: test review, round 1
Disposition: fixed
By: test

## F4. [important] [correctness] R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it

tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it

Evidence: tests/test_modules.py
Class: test review, round 1
Disposition: recorded
By: test

## F5. [nit] [correctness] `_given_git_env` accepts a bare `git_env(...)` in any file, so a local copy in `landing.py` or `autopilot.py`, which R2 forbids, would pass; assert that only `sdlc.py` and `factory.py` define `git_env`

tests/test_modules.py:984: `_given_git_env` accepts a bare `git_env(...)` in any file, so a local copy in `landing.py` or `autopilot.py`, which R2 forbids, would pass; assert that only `sdlc.py` and `factory.py` define `git_env`

Evidence: tests/test_modules.py:984
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [context] "The environment a host's command gets" is where a host would check what its git hooks see, and it names only host commands and agent sessions.

docs/REFERENCE.md:285: "The environment a host's command gets" is where a host would check what its git hooks see, and it names only host commands and agent sessions. The line is still true, and AGENTS.md and `git_env()`'s docstring already state the new rule. One sentence would help, saying that git, and so any hook it fires, gets the same environment.

Evidence: docs/REFERENCE.md:285
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F7. [important] [correctness] R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it.

tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it.

Evidence: tests/test_modules.py
Class: code review, round 2
Disposition: recorded
By: code
