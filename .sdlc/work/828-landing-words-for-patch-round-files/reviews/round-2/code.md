VERDICT: PASS

The rework made the kept change in substance. `BEFORE_WAY` (`landing.py:3910`) now says the file is removed "before the next patch round opens, for that round to add it back, or leave it out". `BEFORE_SAID`'s comment says why: a round that opens with the file there records it as `UNTRACKED:`. `patch-round.md` and the README carry the same caveat. `patch-round.md` also tells the person that the round showing the words can't add the file back itself.

I did not re-raise the second half of the fix, that a round opening with such a file should refuse or ask first. With the words now placing the removal before the next round, following them converges in one extra round, as the test shows. What is left is a person who removes the file inside the round that showed the words. The landing then refuses again, in the same words, and the person has to open one more round.

Two new tests cover both paths. `test_following_the_words_for_a_file_there_before_a_round_lands_it` follows the words and lands the change. `test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again` removes the file inside the round and is refused again, with nothing staged.

The gate record `build/round-2.gate.md` is PASS (`./check.sh --round --remote`, scope round). I did not run any tests myself.

## Notes
- NIT: plugins/factory/scripts/landing.py:3558: The test for "before the landing commit" here is `stage == "test" or _commit_failed(...)`. `_unreviewed_at_test()` says the same thing as `stage == "test" or (stage == "shipped" and _commit_failed(...))`. The two readings of one rule could drift apart. A shared predicate may not work, since the builder says a helper broke the stage-lifecycle tests, but matching the wording would help {refactor S low}
- NIT: plugins/factory/scripts/landing.py:2024: When `_land_readiness()` passes an `owners` of `None` (rounds read but unread), `owners or round_owners(...)` reads the rounds a second time. It only happens on the unread path, just before `land` refuses anyway. Testing `owners is None and not read` would save the repeat read {cost S low}
- NIT: plugins/factory/scripts/landing.py:3910: A round that opens with such a file still there could say so in its own opening, so the person learns it before finishing the round. `patch-round.md` does this only in prose {robustness M low}
- Done well: the second test pins the limit of the words' way out instead of hiding it. Reading `before` from the rounds' own `UNTRACKED:` records keeps it out of the `made` set.
