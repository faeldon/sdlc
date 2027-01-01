I fixed R2: a change with no recorded tier now has a null `tier` instead of the text `None`. I didn't build R1, because it rewrites R8 and spec.md still holds the old R8. The rules say that needs your answer to the blocking decision below, so the host rows still drop every string outside the vocabulary. The full gate passed on the finished code, and nothing is committed.

**R2.** The fix is one line in `_change_row()` in `scripts/retro.py`. I wrote the test first, `test_a_change_with_no_tier_has_a_null_tier`: it closes one change whose intent has no tier and one with tier 2. It failed as expected, reading `'None'` for the first change, and passes with the fix. On this repo's history, the 29 rows the finding named now read null and none read `'None'`.

**R1.** If you answer "change R8", the script rewrites R8 in spec.md. I then build it:
- `close_at`, `claude`, `models` and `plugin` are kept on a host's `change` row when shaped as a date, a version or a Claude model name, and set to null otherwise.
- The test's host fixture gets a model name of another shape, and the test checks that well-shaped values are present.

- DECISION: [blocking: spec] Change R8 to keep a host change's well-shaped close date, versions and model names? Your direction R1 asks for it, and R8 as written in spec.md keeps only vocabulary and gate words. Recommend changing R8.
  - OPTION: change R8 to: Rows from other repos exist only in the plugin's own repo with `.sdlc/hosts.local`, and only in `change` and `gate_attempt`. Each one is labelled `host-<k>`, `k` by the list's order, with the change named `host-<k>:<n>`. They come after `_host_safe()`, and every string left in them is a word of `_vocabulary()`, one of the gate record's fixed words (kinds, verdicts, scopes, remotes, `check`), or a `change` row's `close_at`, `claude`, `models` or `plugin`, each kept only when it is shaped as a date, a version or a Claude model name (`claude-…`, or `opus`, `sonnet`, `haiku` or `fable`), else null. There are no `session`, `failed_line` or `failed_test` rows for a host, and no commit id. A test gives a host fixture a unique title, slug, path, test name and a model name of another shape, and fails if any of them appears anywhere in the file's bytes, or if a well-shaped close date, version or model is missing from its row. It also fails if any host row is written outside the plugin's own repo. — this is your direction word for word; host rows can say when a change closed and what it ran on, with no name, path or commit id
  - OPTION: keep R8 — host rows stay numbers and fixed words only, with no date, version or model
  - WHY: it is your own direction R1, and a date, a version or a model name names no host
- BUILT: D4: a change with no tier recorded has a null `tier` in the `change` table, never the text `None`

## Evidence

`uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_a_change_with_no_tier_has_a_null_tier` before the fix: failed on `['001-reopen-drafts', 'None'] != ['001-reopen-drafts', None]`. After the fix, `uv run --group dev pytest -q -p no:xdist tests/test_change_records.py`: 29 passed. `ruff format` and `ruff check`: clean. `sdlc.py records "select sum(tier = 'None'), sum(tier is null) from change where host is null"`: `[[0, 29]]`. `factory.py check 811`: exit 0, "Remote gate passed: run 53074682878". No code was edited after that run.

Host rows now keep a change's close time, Claude Code version, models and plugin version, but only in the shapes the new R8 allows (a date, a version, a Claude model name); anything else is null. The full gate passed, the three acceptance checks pass, and nothing is committed.

**The code.** In `scripts/retro.py`, `_records_host()` still cuts each host row down to tier and way, as before. Then it adds `close_at`, `claude`, `models` and `plugin`, reading them from the change's `Close` record through `_ran_on()`. A new `_shaped()` keeps only the parts of each value that match one of three patterns:
- **Dates:** `HOST_DATE_RE`, an ISO date or timestamp.
- **Versions:** `HOST_VERSION_RE`, digits with two to four dot-separated parts.
- **Models:** `HOST_MODEL_RE`, `claude-…`, or `opus`, `sonnet`, `haiku` or `fable`.

Any other value is null. `sha` and `close_sha` stay null, so no commit id reaches a host row.

**The test.** `test_another_repo_s_rows_hold_numbers_and_fixed_words_alone` now runs against a host change whose `Close` records `claude=2.1.0`, `plugin=1.2.0` and the models `opus`, `claude-sonnet-4-5` and `walrus-unique-model`. It checks three things:
- The row holds `2.1.0`, `claude-sonnet-4-5,opus`, `1.2.0`, and the commit's own close time.
- The odd model name, the host's title, slug, path and test name, and both commit ids (full and first seven characters) appear nowhere in the file's bytes.
- A repo that isn't the plugin's own still gets no host rows.

**Proof it can fail.** The test went red before the code, with all four values null. I then broke `_shaped()` to keep every part: the test went red on `claude-sonnet-4-5,opus,walrus-unique-model` in the row. I put the line back and it passes again.

**Docs.** REFERENCE.md's `records` section and `retro.py`'s module docstring said host rows hold only numbers and fixed words. Both now name the four shaped values and say there is no commit id. I searched docs, scripts and skills for other places saying the same and found none.

- BUILT: D5: `records`' host rows keep a change's `close_at`, `claude`, `models` and `plugin` when shaped as a date, a version or a Claude model name, else null, with no commit id

## Evidence

- `uv run --group dev pytest -q -p no:xdist tests/test_change_records.py::test_another_repo_s_rows_hold_numbers_and_fixed_words_alone`: red before the code (the runtime columns were `None, None, None`); red with `_shaped()` broken (`walrus-unique-model` kept); then 1 passed.
- `uv run --group dev pytest -q -p no:xdist tests/test_change_records.py tests/test_windows.py tests/test_nothing_local.py`: 496 passed.
- `ruff format` and `ruff check`: clean.
- `sdlc.py accept 811`: passed.
- `factory.py check 811`: exit 0, "Remote gate passed: run 53079483427". No code was edited after that run.
