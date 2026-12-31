All three pieces are built and the full check passes. Nothing is committed: the work is left in the tree for the landing.

# 777 round 1: build report

## Slices built

1. **Decisions: a blocking line with `(supersedes D<n>)`.** Both copies of `built_after_raise()` (`factory.py`, and `run_records._built_after_raise()`) now compare against the raised line's text exactly as it was written. Before, they took the `(supersedes D<n>)` words off it, so it never matched the ledger, which keeps them. I took those words out of the docstring too. `SUPERSEDES_RE` stays, because filing a decision and matching one raised again still use it.
2. **Costs read in one place.** `factory.cost_rows()` now returns `run_records.parse_costs(path.read_bytes())["rows"]`, or an empty list when there is no file. A line with a byte that won't decode is skipped instead of raising, and a row with no `session` is left out. Its docstring says both. Its callers are unchanged.
3. **One id rename.** `closing.py` has two new functions:
   - `_ids_renamed(text, ids)` does the one-pass rename and returns the text unchanged when there is nothing to rename.
   - `_ids_named(ids)` is the whole-id pattern behind it.

   `_renamed()` calls `_ids_renamed()` for each held entry, and close's refusal filter uses `_ids_named()`. `land_record._replayed_register()` no longer has its own `renumber()`: it calls `sdlc.closing._ids_renamed` for the added entries and, through `_in_added_lines()`, for the record's other files. `land_record.py`'s unused `import re` is gone.

## Tests added, and what they prove

- `tests/test_board.py::test_the_factorys_cost_rows_are_the_one_parsers`: no file gives `[]`. A costs file with a good row, a row with no `session` and a line with a `\xff` byte gives only the good row, the same as `parse_costs()`'s rows. On the old code it failed with a `UnicodeDecodeError`.
- `tests/test_factory_decisions.py::_raised_and_built_fixture` gained D7: a builder's blocking line `(supersedes D1) Keep the badge?`, answered, and built in its own round after the raise. `test_a_built_line_after_the_raise_in_its_own_round_counts` expects D7 to read as built. On the old code D7 read as `changed`.
- `tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does` checks core's copy against the same fixture. I didn't edit it, and it failed on the old code because D7 was left over.
- `tests/test_register_lands.py::test_ids_are_renamed_in_one_pass_by_one_function`: `{-1: -2, -2: -3}` turns `-1` into `-2` and `-2` into `-3` in one pass, leaves `-12` alone, and an empty map changes nothing. It also checks that `_renamed()` goes through `_ids_renamed()`.
- `checks.md`, "A record's renames go through close's one helper": `land_record.py` has no `re.escape` and no `def renumber`, and calls `sdlc.closing._ids_renamed(` twice. It passes now, and fails on the base's `land_record.py`, which has one `re.escape`.

## Proving each test can fail

- **Costs:** I made `cost_rows()` parse the lines itself again, decoding with `errors="replace"`. The costs test failed on its assertion, with two extra rows. Restored, green.
- **Factory decisions copy:** I put the `SUPERSEDES_RE` strip back. The decisions test failed on its assertion: `('D7', 'changed')` was extra. Restored, green.
- **Core's decisions copy:** I put the strip back in `run_records`. The `test_modules` pin failed on its assertion: D7 was extra. Restored, green.
- **One pass:** I made `_ids_renamed()` rename one id at a time. The helper test failed on its assertion: `-1` ended up as `-3`. Restored, green.
- **One function:** I made `_renamed()` run its own `.sub()` instead of the helper. The helper test failed on its assertion: the helper was never called. Restored, green.
- **The record's callers:** covered by the `checks.md` check, not a broken run.
- **"Ids given as today":** the existing rename tests in `test_register_lands.py`, `test_record_pull_request.py` and `test_register_github.py` pass without edits.

## Docs

No count or list in the docs changed. `git grep` for `cost_rows`, `built_after_raise`, `renumber()`, `_renamed()` and `_ids_renamed` across the Markdown files outside `.sdlc/work` found nothing.

No `plan.md` and no `notes.md`. I raised no decisions and have no `- BUILT:` lines, since there are no answers to build. I've left the behaviour reviewer in: this diff changes how cost rows and built answers are read.

## Evidence

- Before the code changes, the three new or extended tests failed, one per slice: `UnicodeDecodeError`; `('D7', 'changed')` extra; D7 extra in the pin.
- With the code in place, the same three tests by name: 3 passed.
- The register, record, decisions and board tests selected with `-k "renam or renumber or one_pass or clash or cost or built or raise or record or given or next_free"` on 4 workers: 315 passed.
- Each broken run above went red on its assertion, then green once the code was put back.
- `ruff check scripts plugins tests`: clean. `ruff format --check`: 333 files already formatted, after formatting the new test.
- The `checks.md` block, run by hand with `sh -e`: PASS.
- `factory.py check 777`: passed, ending "✔ Validation passed". Rerun: "this code already passed an earlier check… nothing ran", exit 0.

I rewrote the refused check, and the factory can now run all of `checks.md` before the landing, with no step left for the person. Run by hand, the block still passes.

# 777 round 1 (fix): the acceptance check rewritten

## What changed

The refused line was the call-count line, which used `$(...)`. That is now a plain grep piped into another, the same shape as the other two lines in the section:

```sh
grep -cF 'sdlc.closing._ids_renamed(' scripts/land_record.py | grep -qx 2
```

The check still proves the same thing: `land_record.py` holds no `re.escape` and no `def renumber`, and calls `sdlc.closing._ids_renamed(` exactly twice.

Only `checks.md` in the change folder changed. No code changed, so the earlier green `check` still stands as the round's gate.

## Evidence

I ran the section's `sh` block by hand with `sh -e` from the worktree root: PASS. `git status --short` shows the same seven modified files and the untracked change folder as before, so nothing else moved.
