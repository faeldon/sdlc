Your own pull request from a fork now says `waits on review`, with no command and not counted as yours to do, in `status`, on the board and in `sdlc.py intake`. Anyone else's from a fork still says `/sdlc:review-pr N`. The full `check` passed after the last code edit, and nothing is committed.

## Slices

1. **The step** (`scripts/sdlc.py`, `_unowned_step()`). Before approval, a fork's pull request marked `mine: true` gets `("waits on review", None, False)`. When `mine` is false or missing, including a listing cached before this change, the step is the same as before. Once approved or stopped, the steps are unchanged.
2. **The tracker** (`scripts/trackers/github.py`).
   - `open_proposals()` adds `mine` to each pull request from a fork that isn't a bot's and has an author. The login comes from `_login()`, read at most once per listing and only when such a pull request is listed.
   - `_login()` takes the host from the pull request's link and runs `gh config get user --host <host>`, which reads `gh`'s own config and asks GitHub nothing. It gets only the time the listing has left.
   - The login is treated as unknown, and `mine` left out, in these cases:
     - for github.com, `*.ghe.com` or localhost, `GH_TOKEN` or `GITHUB_TOKEN` is set;
     - for any other server, `GH_ENTERPRISE_TOKEN` or `GITHUB_ENTERPRISE_TOKEN` is set;
     - `gh` fails, returns nothing, times out or won't start.

   Logins are compared without case.
3. **The fake `gh`** (`tests/fake_gh.py`) now answers `config get user` with `FAKE_GH_USER`, and fails it when `FAKE_GH_FAIL_CONFIG` is set.
4. **Docs.** `docs/REFERENCE.md` (*Pull requests no change owns*) gives your own fork's step and when the login is unknown. `docs/CONTRIBUTING.md` (*Writing a tracker*, `open_proposals`) describes the optional `mine` key.

## Tests added (`tests/test_pr_reading.py`)

- `test_a_listing_says_which_forks_are_the_person_s_own`: your fork shows `mine: true` even though the login differs in case; someone else's fork shows `false`. Bots, pull requests from the repo itself and ones with no author get no `mine`. The only calls are one `pr list` and one `config get user --host github.com`.
- `test_no_person_s_fork_reads_no_login`: with no person's fork listed, the login isn't read.
- `test_a_login_that_can_t_be_told_leaves_mine_out` (6 cases): each of the four tokens, `gh` failing, and no login kept. Each leaves out `mine`, and the listing still comes back whole.
- `test_a_token_for_another_host_still_reads_the_login` (2 cases): a token meant for the other kind of host doesn't stop the read.
- `test_a_slow_login_read_is_unknown_and_within_the_listing_s_time`: the read gets a timeout above 0 and at most the listing's, and a timeout means unknown.
- `test_the_person_s_own_fork_waits_on_review` (12 cases): every state against mine, someone else's, and unknown.

## Proving each test can fail

Each break was put back with Edit, and the tests reran green.
- **Case-insensitive compare:** comparing logins with case turned `test_a_listing_says_which_forks_are_the_person_s_own` red on its assertion.
- **Tokens by host:** swapping which tokens apply to which host turned all four token cases and both other-host cases red on their assertions.
- **Failed or empty read:** making an empty login count as known turned the "gh fails" and "no login kept" cases red on `'mine' not in`. The four token cases crashed with `AttributeError`, which is expected for that break.
- **Time left:** passing `timeout=None` turned the slow test red. Its first red was a `TypeError` inside the assertion, so I changed it to check for a float, and it then failed on the assertion.
- **Bot forks left out:** dropping the `not p["bot"]` filter turned `test_no_person_s_fork_reads_no_login` and `test_a_listing_says_which_forks_are_the_person_s_own` red on their assertions.
- **The step:** reverting the condition in `_unowned_step()` turned `test_the_person_s_own_fork_waits_on_review[mine-not approved]` red.

## Doc search

`git grep -n "review-pr N"` over the README, `docs/` and `skills/` found `REFERENCE.md`, which is updated. It also found `skills/status/SKILL.md:88`, which says a `waits on …` line is information, so your own fork's line already reads right there.

No `plan.md`, no `notes.md` and no `checks.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: none (this diff changes what `status` and the board say, so the behaviour review stays)

## Evidence

- The new tests were red before the code: 7 failed, 60 passed in the `-k` selection.
- `uv run --group dev pytest -q tests/test_pr_reading.py`: 180 passed.
- `uv run --group dev pytest -q -n 4 tests/test_pr_reading.py tests/test_fake_gh.py tests/test_intake.py tests/test_board.py`: 899 passed, 87 skipped.
- `ruff check scripts tests`: clean. `ruff format` fixed one file (the tests).
- `factory.py check 797`: ran the full `check.sh` (`set -euo pipefail`) and ended with `✔ Validation passed`, after the last code edit.
