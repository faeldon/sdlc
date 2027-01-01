VERDICT: PASS

## Notes

I found nothing Critical or Required. All four Approach steps in the intent are built and tested:

- **The unread record, at a first landing.** `land_signals()` has a new `elif` that adds `ROUNDS_UNREAD` as kind `unreviewed`. It runs only when `patch_rounds(folder)` is non-empty, so a change with no patch round asks git nothing more. It also keeps the "no snapshot" guard, so the cause isn't said twice. `test_a_round_tree_git_cant_read_is_never_clean` now checks `clear` and the kind at a first landing too, and the builder's flip of `is None` turned it red.
- **Words that keep the work.** `before` comes out of `_rounds_made()` as `(paths | took) & there`. `round_owners()` drops any path that is in `made` or `after`, so it never counts as the round's own, and the split between landings is unchanged. `unmade_said()` words these paths apart. The follow-the-words test copies the file, removes it, runs round 2, and checks that the change lands with round 1's content.
- **The difference between the landings.** It is said in `_ship_args()`, `unmade_edits()`, the README and `patch-round.md`. `test_an_edit_after_its_last_review_lands_first_and_is_refused_put_back` covers a build, a round and a put-back, each for a tracked and an untracked file.
- **Reading the rounds once.** `_land_readiness()` returns its `owners` reading and `_land_step()` uses it, so a first landing still reads the rounds once (`test_a_first_landing_reads_the_rounds_once` passes).

Nits:
- NIT: plugins/factory/scripts/landing.py:3558: The test for "before the landing commit" here is `stage == "test" or _commit_failed(...)`. `_unreviewed_at_test()` says the same thing as `stage == "test" or (stage == "shipped" and _commit_failed(...))`. The two readings of one rule could drift apart. A shared predicate may not work, since the builder says a helper broke the stage-lifecycle tests, but matching the wording would help {refactor S low}
- NIT: plugins/factory/scripts/landing.py:2024: When `_land_readiness()` passes an `owners` of `None` (rounds read but unread), `owners or round_owners(...)` reads the rounds a second time. It only happens on the unread path, just before `land` refuses anyway. Testing `owners is None and not read` would save the repeat read {cost S low}

Done well: the put-back words are constants (`BEFORE_SAID`, `BEFORE_WAY`) that the tests build from, instead of copying the text. The `_checked_alone` fixture stub is explained in the report, and it is the right fix: without it the new signal correctly flags the fixture's made-up tree.

Ran: `uv run --group dev pytest -q -n 2 tests/test_land_base.py -k "git_cant_read_is_never_clean or there_before_a_round or following_the_words or edit_after_its_last_review or reads_the_rounds_once"`: 10 passed. I didn't run the gate; its record (`build/round-1.gate.md`) shows it passed.
