VERDICT: PASS

## Notes

Both changes kept from round 2 were made. I found no Critical or High issue in what the rework touched.

- **Staged files stay out of the amend:** `_relanded_by_person()` at `plugins/factory/scripts/landing.py:2266` now amends with `--only` and no paths. With `--amend`, that rewrites only the commit message, so anything staged stays out of the commit. `_amend_record()` then still finds a staged file outside the change's folder and refuses it, and close stops through `_close_stopped()`. The new test `test_a_relanded_close_never_commits_a_staged_stray` stages `stray.txt` in a relanded change's worktree before `land --close`. It asserts that close exits 1 and that `stray.txt` is in neither `HEAD` nor `main`. Without `--only` the amend would take the file into `HEAD`, so this test would fail. That was the gap.
- **Both guards are now tested:** `test_only_the_persons_train_records_a_relanded_landing_as_theirs` covers three trains where the message must stay as it was: an `auto` train with `relanded` true, an `autopilot` train with `relanded` true, and a `person` train with `relanded` false. Each asserts the message is unchanged. The `person` train with `relanded` true starts from a `by=autopilot impact=minor proposed=patch unreviewed=2` line. It asserts that only `by=` changes and that a second call changes nothing. If either guard (`by != "person"` or `not relanded`) were removed, this test would fail.
- **Message input:** the new message is built from the commit's own text by a regex that matches only `by=` at the start of the `Sdlc-Landed:` line. It goes to git on stdin (`-F -`), never as an argument, so a crafted commit message can't inject anything.
- **What I checked and ran:**
  - Read the rework diff in `landing.py` and `tests/test_train.py`, plus `_amend_record()` and `cmd_land_close()`'s order: the rewrite comes first, then the auto/autopilot checks, then the amend.
  - The round 3 gate record (`build/round-3.gate.md`) shows PASS (`./check.sh`, exit 0).
  - Ran `pytest tests/test_train.py -k "relanded or kept_change_lands"`: 3 passed.
  - I didn't mutate the code to watch the stray test fail, because this review changes no file. The claim above comes from reading the code.

- NIT: plugins/factory/scripts/landing.py:2263: `_relanded_by_person()` and `_say_fixed()` duplicate the stdin amend call. A shared `_amend_message(root, text)` would put the error handling in one place {refactor S low}
