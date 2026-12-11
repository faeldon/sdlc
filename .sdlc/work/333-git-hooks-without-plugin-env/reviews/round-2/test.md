VERDICT: CHANGES

- CHANGE: tests/test_modules.py: R4's "these calls keep their values" has no test that fails when some are dropped: `git_env()` with no override at the notes fetch (`scripts/sdlc.py` `_fetch_notes`) or the update check (`scripts/updates.py` `ls-remote`) passes, since only `tests/test_push.py` asserts `GIT_TERMINAL_PROMPT`; nothing asserts `GIT_LFS_SKIP_SMUDGE`; and a lost `GIT_EDITOR` in `_go_on()` or the landing's rebases goes unseen where the suite inherits `GIT_EDITOR=true`, as this session's shell does; pin each site's override (for example a table of function to expected `env=` expression and override dict in the static test), or assert the env each call receives with `GIT_EDITOR=false` set around it

## Notes

**What is left of that change.** Most of it is done: `test_each_git_call_keeps_its_overrides` pins the notes fetch, the `ls-remote`, `_base_tree()`'s two values and `_go_on()`. The landing's rebases are only partly pinned.

- `_git_run()`'s `env` is optional, and the test doesn't record which callers pass it.
- I removed `env=env` in memory from each of these three calls in `plugins/factory/scripts/landing.py`. Both static tests still passed each time:
  - `_rebase_settling()`'s `rebase --onto` (line 3732)
  - its `rebase --continue` (line 3738)
  - the resolve's `rebase --continue` (line 4082)
- As a control, putting `**os.environ` back into `cmd_resolve()`'s dict turned the new test red.
- A small fix: in the same test, pin every `_git_run(...)` and `_rebase_settling(...)` call whose arguments include `"rebase"`, or the `env` name, as written, by function. `--abort` calls go through `factory._git` and aren't affected.

**The other kept change is done.** A `**os.environ` spread in any of the override dicts now changes the pinned text, and a function that forwards overrides may not read `os.environ`.

- NIT: tests/test_modules.py:984: `_given_git_env` accepts a bare `git_env(...)` in any file, so a local copy in `landing.py` or `autopilot.py`, which R2 forbids, would pass; assert that only `sdlc.py` and `factory.py` define `git_env` {tests S low}

**Rework in `docs/REFERENCE.md`.** It is one sentence of prose and needs no test.

**Checks.** The change has no `checks.md`.

**The run.** `build/round-2.gate.md` shows `GATE: PASS`, exit 0, `./round-check.sh` with `Scope: round`. I didn't run the suite. I called `test_every_git_call_gets_git_env` and `test_each_git_call_keeps_its_overrides` in the foreground through `uv run --group dev python`, with the source mutated in memory only (four mutations). No file in the tree was written.
