I deleted `round-check.sh`, and both acceptance checks now pass. The full gate isn't fully green, though: it went red on 2 tests, which come from this session's environment, not from the change.

**What I built (Tier 1, so no `plan.md`):**
- **The deletion:** `round-check.sh` is removed from the worktree (`git status` shows ` D round-check.sh`). The landing stages it, and nothing else is edited.
- **`checks.md`**, two acceptance checks, because only a revert could undo either outcome:
  - **The file is gone:** `test ! -e round-check.sh`. It failed (exit 1) while the file existed and passes now. I first also checked `git ls-files`, but dropped it: that would fail until the landing stages the deletion.
  - **Nothing else names it:** `git grep` for `round-check` finds nothing outside the files the intent lists (`tests/test_holding.py`, `tests/test_modules.py`, `tests/fixtures/evidence-327-behaviour*.md`, the register) and this change's own folder. It passes now, and I saw it fail (exit 1) with `tests/test_modules.py` left in scope, so it really catches a reference. Today `git grep -l` finds exactly those five files.

**The full gate** (`factory.py check 399`): ruff and format are clean; pytest ran 6292 passed, 2 failed, 62 skipped. Both failures are in `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`, the `host0` and `host2` cases. They are not caused by this change:
- This agent session sets `BASH_DEFAULT_TIMEOUT_MS=420000` and `BASH_MAX_TIMEOUT_MS=900000`, and those cases never unset them. So they read the session's values and add the wait on top, getting 720000/1200000.
- Run by name with both variables unset, all 3 cases pass.
- The round's own gate runs from `factory.py`, not inside this session, so it may not inherit them; I haven't confirmed that.

I didn't cite the failed `check` run below, because a cited command must have passed.

**`notes.md`** has one open item: those two test cases need a `monkeypatch.delenv` for each variable. Fixing it is outside this change, whose intent says it edits nothing else.

- FINDING: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` fails when run inside a factory agent's session, because it inherits the session's `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS`. Any builder that runs `factory.py check` will see 2 failures that aren't its own.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ cd <path-to-clone>/.claude/worktrees/399-delete-round-check-stub && test ! -e round-check.sh
$ cd <path-to-clone>/.claude/worktrees/399-delete-round-check-stub && test -z "$(git grep -l "round-check" -- . ':!tests/test_holding.py' ':!tests/test_modules.py' ':!tests/fixtures/evidence-327-behaviour*.md' ':!.sdlc/work/inbox.md' ':!.sdlc/work/399-delete-round-check-stub')"
$ cd <path-to-clone>/.claude/worktrees/399-delete-round-check-stub && env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
