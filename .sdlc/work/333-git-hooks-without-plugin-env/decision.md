DECISION: ESCALATE

**Why:** The arbiter kept the same test gap two rounds running, so the run stopped without converging. The shipped code looks correct: all three landing rebase calls the reviewers named pass `env=env`, and the code, security, docs and behaviour reviews that passed found no fault in it. What's missing is a test that would fail if one of those calls stopped passing it, so R4 is only partly proven.

**Open items**
- `code` (round 2): `tests/test_modules.py` doesn't catch `env=env` being dropped from the `_git_run()` calls in `landing._rebase_settling()` (about lines 3732 and 3738) or the `rebase --continue` in `landing.cmd_resolve()` (about line 4082).
- `test` (round 2): the same gap. It also notes that changing the argument of `_go_on(tree, env)` in core's `cmd_resolve()` to `{}` would pass; that comes from reading the test, not from a mutation run.

**Decisions to confirm**
- None. The change has no `decisions.md` and no open defaults.

**Reasons for escalating**
- ESCALATED: look: tests/test_modules.py: test_each_git_call_keeps_its_overrides — it pins where `GIT_EDITOR` is set and where `git_env()` receives it, but not the calls that pass it between the two, so a landing rebase could lose it with the static tests still green

## Reconsider the approach

The code is right as built, so decide whether to add the one missing assertion by hand or land with it carried as a seed, rather than run another round of the same.

- **What kept coming back:** R4's "these calls keep their values". Round 1 found that the overrides were untested and that an `os.environ` spread could return unnoticed. Round 2 fixed the spread and most of the values by pinning source text, but left the link between the caller and `git_env()` unpinned.
- **Why it repeated:** the round-2 reviewers restated the round-1 line word for word, although only the landing rebases (and the `_go_on` argument) remain.
- **What to change:** the test approach, not the spec, the plan or the model.
- **Next step:** in the same test, pin by function each call to `_git_run` (for rebases), `_rebase_settling`, `_go_on` and `_git_env`, with the override argument it passes. Then check that dropping `env=env` at each of the three landing calls turns it red.
- **A claim in R4 to discount:** it says the existing resolve and train tests would fail on a lost `GIT_EDITOR`. That doesn't hold in a shell that already sets `GIT_EDITOR=true`, as this one does. Whether they catch it with the variable unset wasn't run.

**For the person at ship**
- **Look first:** `plugins/factory/scripts/landing.py`, at `_git_run()` (`env` now means values laid over `git_env()`, not a whole environment) and its rebase callers. Then the `env=` edits in `scripts/closing.py`. Both files are sensitive paths.
- **What hosts will notice:** git and its hooks now get the same environment as host commands. The approved intent (Outcome) and spec (R1, R3, Contracts touched) cover this, and `docs/REFERENCE.md` now says so.
- **Not run by any reviewer:** a real factory landing, `release`, `publish` and Windows. The spec's check on a real host with a Python hook is yours.
- **Gate scope:** both round gates ran `./round-check.sh` (round scope), so the full suite is left to the landing's gate.

**Release impact**
- IMPACT: patch — a host's git hooks that call a bare `python` now work under ship, close, release and landing, and nobody has to do anything differently.

**Undone items**
- UNDONE: code: tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it. → seed: Pin the override each landing rebase passes on to git
- UNDONE: test: tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it → dropped: the same gap as the `code` item, carried by its seed
