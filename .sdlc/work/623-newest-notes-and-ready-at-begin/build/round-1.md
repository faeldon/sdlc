Both nits are fixed, each with a new test that failed before the fix. The full gate passed (exit 0) on the final tree, with no edits after it. Nothing is committed.

**`view()` keeps each entry's newest notes.** In `scripts/register_github.py`, `view()` now overwrites each trusted member's notes comment as it walks oldest first, so the newest wins, instead of keeping the first one. An outsider's comment still never counts. I updated two docstrings to match: `view()`'s now says `notes` holds each entry's newest, and `_notes_posted()`'s now says `view()` keeps only the newest. `post_notes()`'s rerun check still reads every notes comment, as the intent requires.

**The ready-at-begin check reads as meant.** In `plugins/factory/scripts/train.py`, the addition check now reads `name in (state.get("ready_at_begin") or [])`.

**New tests:**
- `tests/test_register_github.py::test_an_entrys_newest_notes_are_read`: one entry has an older and a newer notes comment from the owner, plus an even newer one from an outsider. `notes_of()` must return the newer owner's text, `"New notes.\n"`.
- `tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin`: `_join_refusal()` runs on a train state with no `ready_at_begin` and a change that is ready. It must give its own answer (`why is None`, the ready entry returned) rather than raise `TypeError`.

**Proof each test can fail:**
- **Newest notes:** I added `and m.group(2) not in out["notes"]` to the trusted-member condition, which brings back "first one wins". The test failed on its assertion (`'Old notes.\n' == 'New notes.\n'`). With the code put back, it passed.
- **Ready-at-begin:** I removed the parentheses. The test failed with `TypeError: argument of type 'NoneType' is not iterable`, which is the failure the intent describes. With the code put back, it passed.

**Tests run by name:** the two new tests, red first and then green. With the 621 notes tests (`test_stopped_notes_are_posted_over_older_ones`, `test_notes_go_with_the_entry`), 5 passed. The two new tests again after restoring the code: 2 passed.

**Docs:** a `git grep` of `docs`, `README.md` and the factory README finds nothing that says which notes comment is read, so no doc needed changing.

There is no `plan.md`, and nothing is left in `notes.md`.

The gate printed a warning: the remote gate mirror's Actions budget runs out on 2026-12-28, before it resets on 2027-01-01. It said raising the limit by $56 would last until then.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin tests/test_register_github.py::test_stopped_notes_are_posted_over_older_ones tests/test_register_github.py::test_notes_go_with_the_entry
$ uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 623
```
