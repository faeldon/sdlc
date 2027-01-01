VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there is nothing to read or run.
- The spec is a Tier 1 Approach. It names no command a person would run, so I ran the closest path, the change's own tests for the landing.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows a green `./check.sh --round --remote` (Scope: round, attempt 1, exit 0), and that is the suite's result for this round.

## Evidence
I ran `uv run --group dev pytest -q -n 2 tests/test_land_base.py -k "round_tree_git_cant_read or there_before_a_round or first_landing or put_back"`. All 18 tests passed.

- **Unread record:** `test_a_round_tree_git_cant_read_is_never_clean` now also checks the new signal and `clear` at a first landing.
- **Words that keep the work:** the `changed` case of `test_a_file_there_before_a_round_opened_is_none_of_its` expects the new words on a put-back.
- **First landing vs put-back:** the tests cover a first landing with and without a patch round, and a put-back, for a tracked and an untracked file.

I read the diff of `landing.py` against the Approach:
- **Unread record:** `land_signals()` raises `ROUNDS_UNREAD` as `unreviewed` at a first landing. It does this only when the change has patch rounds and `round_owners()` returns `None`, and not when "no snapshot" already names the cause. A change with no patch round asks git nothing extra.
- **The one reading:** `_land_readiness()` now reads `round_owners()` once, before the landing commit or after a failed commit, and `_land_step()` reuses that reading instead of reading again.
- **New wording:** `unmade_said()` gives a file that was there before a round and that the round changed `BEFORE_SAID` and `BEFORE_WAY`. That is keep a copy outside the worktree, remove it here and have a patch round add it back, or leave it out. Any other path keeps "remove each".
- **Which files each landing takes in:** unchanged. The `_ship_args()` and `unmade_edits()` docstrings, the README and `patch-round.md` were edited to say why the two landings differ.

I found nothing that contradicts the Approach.
