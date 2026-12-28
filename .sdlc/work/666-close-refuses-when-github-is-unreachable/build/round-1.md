Built and green. Close now refuses with `archive.target = "github"` when GitHub can't be reached, instead of landing the change and leaving its issue open. The full gate passed on the finished code (ruff, the static and full pytest runs, `claude plugin validate --strict`). Nothing is committed.

## Slices

1. **The tests, written first and seen red (R1–R3, R5, R6).** Every new test failed before the fix because close landed unarchived (exit 0, `kept_because` set). R5's failed because the old message had no `archive:` refusal and no `close again`. The spec asks for R1's test to be committed before the fix; I can't commit, so it is in the uncommitted tree with the rest.
2. **The fix, in `scripts/closing.py`.**
   - In `_close_target()`, only target `none` now sets `archive.kept_because`.
   - Target `github` now gets its own refusal, which names the tracker's reason, says nothing was written, and says to close again once `gh` is on PATH and a remote points at GitHub.
   - The `c.unavailable` line in `_tracker_refusals()` is gone, since no target reaches it now.
   - The comment on `_Close.unavailable` is updated to match.
3. **Docs (R7).**
   - `skills/close/SKILL.md`, Step 0: `kept_because` is set only for `none`, and with `github` an unreachable GitHub is a refusal.
   - Step 1: an `archive:` refusal now names its way on (put `gh` on the PATH of the process that runs close, or add a github.com remote, then close again).
   - `docs/REFERENCE.md`, *Trackers*: one sentence in the `github` bullet.
   - `checks.md` holds the one acceptance check.

## Tests added

- `tests/test_archive.py`:
  - `test_close_with_github_unreachable_refuses_before_its_merge`, over 2 reasons × `--check` (R1).
  - `test_a_drop_with_github_unreachable_refuses_before_its_record` (R2).
  - `test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived` (R3).
- `tests/test_pull_request.py`: `test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal` (R5).
- `tests/test_land.py`: `test_a_close_refused_for_an_unreachable_github_stops_the_landing` (R6).

**One departure from the spec:** for the `gh` case, R1's check says to take the fake `gh` off `PATH`. The first full gate showed that on the Linux machine `gh` and `git` share `/usr/bin`, so removing that directory also lost `git`. The tests now replace `shutil.which` with a wrapper that finds no `gh` and finds every other command as before. The tracker reads `gh`'s absence through that same call, so the test still checks what R1 describes.

I also had to reword the refusal: it first said "a remote names github.com", which `test_core_never_calls_gh_itself[closing.py]` refuses, so it now says "a remote points at GitHub". The tracker's own reason, "no remote on github.com", still comes first in the message.

## Proof each test can fail

- **R1, R2, R3:** I put the condition back to `in ("none", "github")`. All four R1 cases, the R2 test and the R3 test failed on `assert code == 1` (close exited 0). I did this twice, once after rewriting how the tests hide `gh`.
- **R5:** the same break, with the tests' final way of hiding `gh`, made the PR test fail on its `code == 1` assertion. With the PATH-based version, the condition break alone crashed on the missing `gh` instead. So I also broke it a second way, putting back the `_tracker_refusals()` line and filtering `archive:` refusals out of `_close_pr()`, which made it fail on its `all(s in told …)` assertion.
- **R6:** the condition break made the landing test fail on its unpack of the `archive:` refusal, because there was none: close landed.
- **R4:** I changed the `none` check to `== "nothing"`. `test_target_none_still_removes_the_folder` and `test_sdlc.py::test_close_lands_removes_the_folder_in_a_commit_and_tidies` failed on `code == 0`. The other R4 tests are existing ones and were not edited.
- **R7:** proved by `checks.md`. Against the base branch's skill, the negated grep counts 1, so putting the old wording back fails the check.

The code was put back with Edit after every break, and the tests were green again afterwards.

## Docs lists

`git grep` for "kept_because", "can't be reached", "nowhere to mirror", "fix \`archive\`" and the old PR refusal text. Left as they are, as the spec says:
- `guide/process.md`: speaks of `none` only.
- `skills/drop/SKILL.md`'s `kept_because` line: that key is now only ever `none`'s, so it still holds.
- `tests/test_sdlc.py:1041`'s docstring: that test uses target `none`.

No other doc restates Step 1's list of refusals.

## plan.md and notes.md

`plan.md` is still the unfilled scaffold: I didn't write a plan, since the spec's design names the single branch to change. Nothing is left in `notes.md`.

## Evidence

- `uv run --group dev pytest -q tests/test_archive.py -k unreachable -n 4`, before the fix: 6 failed, each at `assert code == 1` with the report showing `kept_because`.
- `pytest -q tests/test_pull_request.py -k unreachable`, before the fix: 1 failed on its `all(...)` assertion (the refusal read "no pull request can be opened from here").
- `pytest -q tests/test_land.py -k unreachable`, before the fix: 1 failed, with `-l` showing `code = 0` and `kept_because: 'no remote on github.com'`.
- After the fix:
  - `pytest -n 1` over `tests/test_archive.py tests/test_pull_request.py tests/test_land_pr.py tests/test_record_pull_request.py tests/test_push.py tests/test_adoption.py`: 990 passed, 1 skipped.
  - The targeted set (`-k "unreachable or target_none or host_command or target_command or test_close_lands_removes… or gh_itself or source_guards_reach_closing"`): 25 passed.
  - `ruff check` and `ruff format --check` on every changed file: clean.
- `sdlc.py accept 666`: passed, with no warnings once the negated grep read the file whole.
- First run of `factory.py check 666`: red. The `gh`-hidden tests lost `git` on the remote, and the `github.com` literal in `closing.py` failed `test_core_never_calls_gh_itself` and `test_the_source_guards_reach_closing_py`.
- Second run of `factory.py check 666`, after both fixes: ended with `✔ Validation passed` and no failures. It also warned that the gate mirror's Actions budget runs out on 2026-12-29.
