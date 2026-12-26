`tests/test_land.py` had no conflict markers left when I opened it, so I made no edits. It was already merged, with both sides' additions in it.

- **Earlier changes in the stack:** the 569 "builder's panel" block is kept in full. It holds `test_the_shown_text_names_the_reviewers_the_builder_skipped`, `_light_ready` and `test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal`.
- **585 (this change):** its `test_a_filed_own_issue_is_an_issue_signal` follows that block under a `# the filed issue (585)` heading, with its parametrize decorator intact. It matches 585's diff.
- **590 and 594:** neither adds anything to this file.

I left alone the changes to `runs/resolver.sessions` and `runs/session-start.jsonl` in the diff stat. They are not mine, and I didn't touch them.

## Evidence

```
$ grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_land.py
$ uv run --quiet --group dev pytest -q tests/test_land.py -k "filed_own_issue or skipped_panel or shown_text_names"
```

The `grep` printed nothing, so no markers remain. Its exit status was 1, which is what an empty match gives, so I'm not citing it as a green run. The `pytest` run was unpiped on its last run in my session, but I only ran it through `| tail -5`. It reported 4 passed. I did not re-run it unpiped, so treat the pass as unrecorded by the script.
