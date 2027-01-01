VERDICT: PASS

The three Outcome items each have a test that would fail without the change.

## Notes
- **Unread record named before the yes.** `test_a_round_tree_git_cant_read_is_never_clean` now checks, at a first landing as well as a put-back, that `clear` is false. At a first landing it also checks that the `ROUNDS_UNREAD` signal has kind `unreviewed`. It would fail without the new `land_signals()` branch.
- **Words that keep the work.** The `changed` case of `test_a_file_there_before_a_round_opened_is_none_of_its` asserts `owners["before"]` and the new refusal words on a put-back. `test_following_the_words_for_a_file_there_before_a_round_lands_it` follows those words: it keeps a copy, removes the file and adds it back in a second round. It then checks that the change lands with the round's content.
- **Difference between the two landings.** `test_an_edit_after_its_last_review_lands_first_and_is_refused_put_back` covers a build, a patch round and a put-back, each with a tracked and an untracked file. It checks that both first landings commit the edit and that the put-back refuses it.
- **Gate.** The round gate's record (`build/round-1.gate.md`) is `GATE: PASS`, with a `Scope: round` attempt. I didn't run the gate.
- **Tests I ran.** I ran `pytest tests/test_land_base.py -k "cant_read_is_never_clean or there_before_a_round or after_its_last_review"` in the foreground with 2 workers. 9 passed.
- **`checks.md`.** The change has none, and none was needed.
- **Reply reader.** The change adds no reader of an agent's freely written reply.
