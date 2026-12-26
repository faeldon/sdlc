I resolved both files, but the tests that rerun the merge still fail. The cause is in `scripts/register_github.py`, which I'm not allowed to edit.

## What I found
`tests/conftest.py` and `tests/test_archive.py` had no conflict markers when I opened them. They were already merged, and `git diff --cc` shows only combined hunks. I read each hunk against the three specs.

**`tests/conftest.py`**
- **Fake `gh issue list`:** I kept 590's `wanted = … --state …` filter, which handles `all`, `open` and `closed`. I kept 587's `FAKE_GH_LAG` block, which reads `issues` from the lagged copy. The filter now runs over `issues`: `found = [i for i in issues if wanted == "all" or i["state"] == wanted.upper()]`. This takes the lag from main and the state filter from 590.
- **Fixture:** it now deletes both `FAKE_GH_LAG` and 590's `FAKE_GH_PAGE`.

**`tests/test_archive.py`**
- I kept both additions. 585's `test_sync_and_close_keep_the_filed_text` stays where it was. 590's section, "the register's history (590)", sits after it with `_commented`, `test_register_history_joins_pages_and_passes_since`, `_rendered` and the rest.
- I checked that nothing was dropped or duplicated.

## What still fails
I ran `tests/test_archive.py`, `tests/test_register_github.py` and `tests/test_retro.py`. The result was 705 passed and 16 failed. Of the 16 failures:
- 15 are in `test_register_github.py`.
- One is `tests/test_archive.py::test_sync_and_close_keep_the_filed_text`, which I did not open; I assume it fails the same way.

I opened `test_a_change_takes_an_adopted_issue`. It fails with `TypeError: _Run.once() takes 3 positional arguments but 4 were given`.
- 585's side defines `once(self, key, landed, call)`. Its callers, such as the one at line 658, pass three arguments.
- The merged `scripts/register_github.py` has `once(self, key, call)` instead. The version in the merged file says a record left `sending` just runs again; the version in 585 says it asks `landed()` first. 587 is the lag work that main already carries, and `once()` there takes two arguments.
- So the 585 callers at lines 658 and 728 and the new `landed` callbacks don't fit. The 590 diff may also have added a 2-argument call. I didn't compare the three versions of this function.

The file merged without a textual conflict, which is why `factory.py` didn't list it. The break is a meaning conflict between 585 and the 587 `once()` on main. I can't fix it without editing a file I wasn't given and re-implementing one of the two sides. Someone needs to decide how 585's `landed` check combines with the new `once()`. Either `once()` takes `landed` and keeps 587's "sending runs again" rule, or the 585 callers drop `landed`.

## Evidence

```
$ uv run --quiet --group dev pytest -q -n 2 tests/test_archive.py tests/test_register_github.py tests/test_retro.py
```
This run is red: 16 failed, 705 passed. All the failures I looked at share the `once()` signature error above.
