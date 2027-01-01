VERDICT: PASS

Both directed changes are in, and I found nothing that needs rework.

- **R1 (host rows).** `_records_host()` in `scripts/retro.py` keeps `close_at`, `claude`, `models` and `plugin` only when they match `HOST_DATE_RE`, `HOST_VERSION_RE` or `HOST_MODEL_RE`, through `_shaped()`. Anything else is null. The host's `sha` and `close_sha` stay null, and it gets no `session`, `failed_line` or `failed_test` rows.
- **R1 (test).** `test_another_repo_s_rows_hold_numbers_and_fixed_words_alone` passes when I run it. It includes a model name of another shape and fails if a title, slug, path, test name or that model name reaches the file's bytes. It also fails if a well-shaped value is missing, or if a host row is written outside the plugin's own repo.
- **R2 (tier).** `_change_row()` now gives a null `tier` when none is recorded, never the text `None`. `test_a_change_with_no_tier_has_a_null_tier` covers it.
- **Docs and gate.** The `records` section of `docs/REFERENCE.md` and the module docstring in `scripts/retro.py` describe the shaped values and say there is no commit id. The round-2 gate record is `GATE: PASS`.

One note: `spec.md` has the new R8, marked "(changed by D5)".

## Notes
- NIT: docs/REFERENCE.md:3745: the read-only guard also refuses recursive CTEs (`WITH RECURSIVE`), which the entry's list of refusals doesn't say, so a person who tries one may be surprised. It is still true, so I'm raising it again word for word. {docs S low}
- Done well: the host's shaped values are added after `_scrub()` through one small pattern filter, so a host's own string can't reach a row unmatched. The test was shown to fail when `_shaped()` was broken.
- Ran: `tests/test_change_records.py` with `-k another_repo` (1 passed) and `-k "host or tier"` (1 passed, 28 deselected). I read the gate record and didn't run the gate.
