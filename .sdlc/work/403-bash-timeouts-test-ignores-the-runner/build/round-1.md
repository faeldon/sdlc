The ten nits are fixed, and the change touches only `tests/test_machine.py`. The new and neighbouring tests pass (27), and ruff is clean. `factory.py` is unchanged. I didn't run the full suite or `./check.sh`; the gate does that.

This is Tier 1 and touches one file, so there's no `plan.md`. Nothing went into `notes.md`.

**What changed**
1. **Bash timeouts test** (2026-12-15-2, -15-4, -15-15, 2026-12-16-6, -16-9, -16-10, -16-11, -16-14): the test now clears both `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` with `monkeypatch.delenv(..., raising=False)` before setting each case's own values. A new `runner` parameter runs all three cases twice: with nothing set, and with both variables already set to other values (`7` and `8`).
   - **Red first:** this session sets both variables (420000 and 900000), so before the fix 4 of the 6 cases failed. The two original cases failed on the session's own values (`720000`/`1200000`), and two of the new ones on `300007`/`300008`. These are the two failures every builder has been seeing.
2. **`rules_finding()` cases** (2026-12-14-29): two new captures, `plain runs under default` and `plain refused under bypass`. Each expects no finding.
3. **Version bound** (2026-12-14-30): new test `test_a_claude_newer_than_the_finding_keeps_it`, in both `auto` and `bypassPermissions`. With a `claude` one patch newer than `RULES_MATCH_FROM`, an `allow` rule and the `command` finding, the holds stay per command.

**Mutation check:** to prove the new cases catch each wrong condition, I edited `factory.py` temporarily, ran the tests, and put it back with `git checkout`:
- `==` instead of `>=`: both new version tests failed.
- Removing the default-mode `plain` condition: `plain runs under default` failed.
- Removing the bypass-mode `plain` condition: `plain refused under bypass` failed.

`git diff --quiet` on `factory.py` exits 0, so it is back as it was. Those runs aren't cited in the Evidence below because their failures were the point.

The change folder `.sdlc/work/403-…/` shows as untracked in this worktree. That's not something I did, and I've left it alone.

- UNTESTABLE: none

No decisions raised.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait tests/test_machine.py::test_a_capture_gives_its_finding tests/test_machine.py::test_a_claude_newer_than_the_finding_keeps_it tests/test_machine.py::test_the_finding_is_the_captures tests/test_machine.py::test_rules_matching_the_command_keep_holds
$ uv run --group dev ruff format --check tests/test_machine.py && uv run --group dev ruff check tests/test_machine.py
$ git diff --quiet -- plugins/factory/scripts/factory.py

I made no code change this round. The red gate came from one test this change doesn't touch, and it passes when run alone. The gate will run again on the same build.

**What the gate showed:** of 6,386 tests, 6,323 passed, 62 were skipped and 1 failed: `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo`. A `git commit` in that test's scratch repo exited 128 on its sixth `ship` commit. The test's `_git` helper captures git's output, so the gate's record shows only `CalledProcessError` and not git's error message. The cause can't be read from it.

**Why I think it's not this change:** the only file the change edits is `tests/test_machine.py`. The diff touches no retro code, no `test_retro.py` and no shared fixture. Run alone, the failing test passed (1 passed in 36.7s). It looks like a flake that shows up when the full suite runs in parallel.

**What I did:** I added an unticked line to `notes.md` describing the flake. It suggests a later change make `_git` include git's error message in the failure, so the next occurrence shows its cause. I left the test as it is, since it's outside this change.

- FINDING: `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` failed once in a full gate run (`git commit` exit 128) and passed alone. Its helper hides git's error message, so any build's gate can go red on it with no readable cause.
- UNTESTABLE: none

No decisions raised.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
