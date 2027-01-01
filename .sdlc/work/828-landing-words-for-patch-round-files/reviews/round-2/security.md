VERDICT: PASS

- NIT: plugins/factory/scripts/landing.py:2024: if `round_owners()` returns None, a first landing reads it again here when `owners` is None, though git's answers are usually cached for the call {robustness S low}

## Notes

**Round 2's review of the kept change.** I'm not raising it again. The rework changed the wording, and that was the first half of the fix. The second half (a round that opens with such a file refuses or asks first) is now the builder's open default D1. That is the person's call, not something this review can send back. I checked whether the failure scenario still happens to someone who follows the words:
- On a put-back refusal, no round is open, so "before the next patch round opens" can only mean one round.
- Inside a round's opening, `patch-round.md` now says "this round opened with it there, so it can't add it back itself". So the words no longer send the person into the round that showed them.
- If the person follows the words, the next round opens without the file, writes it back and owns it (`made`), and the change lands. `test_following_the_words_for_a_file_there_before_a_round_lands_it` covers this.
- If the person ignores the words and removes the file inside the round that showed them, the landing refuses again in the same words, with nothing staged or committed. The file stays in place, so no work is lost. `test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again` covers this.
- What's left is one wasted round, not exposure or data loss. That makes it a usability trade-off for D1, not a High finding.

**Trust boundaries.** The diff reads only git trees, the rounds' own vouched records and `UNTRACKED:` lists. The inputs are paths from git and the factory's own records. The paths go only into the words of a signal or refusal, which the board and the skill show as text. No shell, template, `eval` or path is built from them. Nothing new writes, deletes or publishes. The one destructive act involved is the person removing a file, and the new words now say to keep a copy outside the worktree first. That is the O2 improvement the intent asked for.

**Reading once in `_land_readiness`.** `_land_step` now reuses `ready_["owners"]` instead of reading `round_owners()` again. I checked everything between the readiness reading and `_ship_args()`: `forged_records`, the accept and cases refusals, and no writes. So the reused reading can't be stale, and it is still made before the first write. At a first landing, readers that used to get `None` and read for themselves now get the same `round_owners()` value, so their behaviour doesn't change. A None reading is still refused as `ROUNDS_UNREAD` on both the stage `test` and failed-commit paths.

**The new `land_signals` branch.** It only adds a signal: it never clears one or excludes anything. It fires only when the change has patch rounds and the reading is None. The `_asks_read` / `unreviewed` guard stops the same unread reason from being said twice.

**What I checked and ran.**
- Read `intent.md`, `decisions.md` (D1 is open), the round-2 build record, the round-2 gate record (PASS, round scope) and the whole diff in its six files.
- Ran `pytest -q -p no:xdist tests/test_land_base.py -k "following_the_words or removed_inside_the_next or there_before_a_round_opened or tree_git_cant_read"`: 8 passed.
