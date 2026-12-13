---
id: 353
slug: tests-ignore-global-git-config
tier: 1
impact: none
stage: shipped
created: 2026-12-13
opened: 2026-12-13T00:59Z
updated: 2026-12-13
shipped: 2026-12-13
idea: 2026-12-12-10
depends_on:
serves: [O3]
origin: self
---

# 353 — Tests read no global or system git config, so commit signing can't fail the suite

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The seed (2026-12-12-10) asked for `test_adoption.py`'s narrowed-PATH tests to run git with an
empty global config, so a machine's signing setup can't fail them. `207a4a8a` did that for one
test, `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist`, by pointing `GIT_CONFIG_GLOBAL`
at an empty file. The rest of the suite still reads the person's global git config.

On 2026-12-13, with `commit.gpgsign=true` set globally, the full suite failed in under three
minutes: every test that commits in a scratch repo failed with exit 128, because gpg can't sign
from a non-interactive session (`test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads`
failed on its first `git commit -m init`). So a maintainer who signs their commits has to turn
signing off globally to run the gate, and every factory gate and landing from that machine fails
until they do. The suite's result shouldn't depend on the person's git config at all.

## Outcome

- Every test, and every git and script child process a test starts, reads no global or system git
  config: with `commit.gpgsign=true` (or any other global setting, such as a `core.hooksPath` or an
  `init.defaultBranch`) in the person's `~/.gitconfig`, the suite passes as it does without.
- A test that needs a git setting sets it itself, in its scratch repo or its environment.
- The author identity the suite already gives (`git_identity` in `tests/conftest.py`) still
  applies.
- A test proves it: with a global config that sets `commit.gpgsign=true` and a bogus
  `gpg.program`, a test's commit in a scratch repo succeeds.
- `test_adoption.py`'s own per-test override (from `207a4a8a`) is kept or folded into the shared
  one, whichever reads simpler; the adoption test still passes on its narrowed `PATH`.

## Affected

- **Area:** the test harness.
- **Files & components:** `tests/conftest.py` (the autouse `git_identity` fixture, or one beside
  it), `tests/test_adoption.py`, and a new test.
- **Downstream:** every test, the gate (`./check.sh`, `./round-check.sh`) and CI, including the
  Windows job's `portable` tests.
- **Contracts:** none. The scripts are unchanged; a host's git config is still read by the plugin
  in a host.

## Constraints

- No change to `scripts/` or `plugins/`: only how the tests set up git.
- The suite must still pass on CI's Windows job.
- A test that deliberately reads the real config (if any) says so and opts out.

## Open questions

- Does any test today depend on a global git setting (`init.defaultBranch`, `safe.directory`, a
  global ignore)? The builder lists any it finds and sets the value in the test instead.

## Approach

In `tests/conftest.py`, extend the autouse fixture that sets the author identity: write an empty
file under pytest's session temp dir once, and set `GIT_CONFIG_GLOBAL` to it and
`GIT_CONFIG_NOSYSTEM=1` for every test, so git in the test process and in every child it starts
(the scripts run through `uv run --script` inherit the environment) reads neither. Fold
`test_adoption.py`'s per-test override into it, or leave it if it reads clearer there. Add a test
that writes a config with `commit.gpgsign=true` and `gpg.program=/nonexistent` as a stand-in for
the person's `~/.gitconfig` (by `HOME` or `XDG_CONFIG_HOME`, never the real one), and shows a
scratch repo commit still succeeds with the fixture in force. The person's own global config is
never edited.
