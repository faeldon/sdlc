I resolved the conflict in `tests/test_land.py`, and the four tests I ran pass.

## What I did
Both sides added new tests at the end of the file, so I kept both and removed the conflict markers. 585's own `git show` diff and spec were not read; the merge was decided from the two conflict hunks alone.
- **From 569 (already on the base):** the section headed "the builder's panel (569)". It holds `test_the_shown_text_names_the_reviewers_the_builder_skipped`, `_light_ready` and `test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal`.
- **From 585:** the parametrized `test_a_filed_own_issue_is_an_issue_signal`. I put it after the 569 section under a new heading, "the filed issue (585)", with two blank lines before it.

I changed no lines inside either side's tests.

## Noticed and left alone
Nothing beyond the conflict.

## Evidence
```
$ uv run --quiet --group dev pytest -q tests/test_land.py -k "filed_own_issue or skipped_panel or shown_text_names"
```
I piped this run through `tail`, so the exit status isn't cited. Its output ended in `4 passed, 336 deselected`.
