VERDICT: PASS

## Notes

- NIT: tests/test_pull_request.py:192: the `CREDIT` messages are all invented; add one copied from a real ship commit in history, with its full body and `Sdlc-*` trailer block, since `_credited()` reads text an agent wrote {tests S low}
- NIT: tests/test_pull_request.py:2219: nothing I found pins what `_overlaps()` lets through; add a fixup to `.sdlc/config.toml` and `.sdlc/workshop.md` that folds, so a refusal widened to all of `.sdlc/`, or one that drops the trailing `/`, fails a test {tests S low}

**The kept change was made**
- `scripts/closing.py` now refuses a path when it or the work folder contains the other, ignoring case. The refusal says the path "is in or replaces" `.sdlc/work/`.
- `test_a_fixup_under_the_work_folder_is_refused` has the `.SDLC` symlink (mode `120000`, added through `update-index --cacheinfo`), alone and taken back by a later commit. It answers with the question's own key and checks that the ignored `.sdlc/reports/notes.md` survives.

**Last round's nits**
- The email one is fixed. `test_an_author_s_name_forges_no_trailer` now has an author whose email holds U+2028 and an `Sdlc-Landed:` line.
- The `CREDIT` one is still true, so it's repeated above.

**`checks.md`, "The docs say a teammate's commits are folded in"** (read, not run)
- I expect it to pass on this tree.
- It would fail without the change, because the base `docs/REFERENCE.md` says a teammate's commits "aren't taken up".
- It can fail: it matches whole words, and it limits the `REFERENCE.md` match to the pull-request section.
- It only reads files, so it leaves the tree unchanged.

**What is well covered:** R6 now covers other spellings of the folder and a symlink in place of its parent, each plain and reverted. R7's one-line collapse is now tested for both the name and the email.

**The run**
- The gate record (`build/round-3.gate.md`) shows PASS for `./check.sh --round`: exit 0, tree unchanged, scope `round`. Its last 80 lines show only plugin validation, so I have no suite test count from it.
- I ran `uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "under_the_work_folder or forges_no_trailer or credited_once or names_an_agent"`: 26 passed.
