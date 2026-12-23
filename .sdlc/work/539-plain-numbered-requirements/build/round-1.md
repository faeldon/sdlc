The factory now reads and edits specs numbered `1.`, `2.`, and `instruct --set` takes `--clear`. The tests I ran pass; I did not run the whole suite. The prompt called this Tier 2, but the intent says Tier 1 and there is no `spec.md`, so I built to the intent's Approach. I wrote a short `plan.md` because it touches several files.

## Slices

1. **Plain-numbered specs.**
   - **Reading:** `requirement_items()` reads each top-level `<n>.` item as `R<n>` when the section holds no `R<n>` item.
   - **Editing:** move, add, change and drop all work on such a spec and keep its plain numbers. `verdicts` names the step instead of stopping.
2. **`instruct --set S<n> --clear check|name`**, repeatable. It is refused beside a file holding words for the same part, for a closed or unknown line, in an agent's session, and without `--set`. The instruct skill now passes `--clear` for a part its preview showed changed to `none`.
3. **Docs.** I updated the factory README, `REFERENCE.md`, `FEATURES.md` and the build skill's `answers.md`.

## Where the build goes past the Approach

All three are in `plan.md`:

- **Stricter test for a plain spec.** The Approach checks only for `R<n>.` items. That would misread a spec using `R1:`, `**R1**` or `- R1 (…)` with a plain sub-list, which the intent's constraint forbids. Any of those shapes now keeps today's reading.
- **Where a changed or dropped item ends.** On a plain spec it stops at the next `<n>.` item. Otherwise the edit would swallow the requirement straight under it.
- **Ids inside the person's words.** For an answer like `change R2 to: R2. …`, the leading id is left out on a plain spec. Kept, it would stop the other items being read.

## Broken runs

I broke each behaviour, saw its test fail, then restored the code:

- **Plain reading turned off:** the reading, move, add, change, drop and `verdicts` tests went red. The `verdicts` test first failed on a `TypeError`, so I rewrote its assertion. It then went red on an assertion under the block-end break below.
- **Only `R<n>.` checked for:** `test_a_plain_list_beside_an_id_is_no_requirement` went red for `R1:`, `**R1**` and `- R1 (nit a)`. Its three `R<n>.` cases describe today's behaviour and were green from the start.
- **Added item written `R<k>.`:** `test_amend_adds_a_plain_number_to_a_plain_list` went red.
- **Block end put back to the next `R<n>`:** `test_change_keeps_a_plain_number` and `test_drop_keeps_a_plain_number` went red.
- **Clearing removed:** `test_clear_sets_a_part_to_none` and `test_clear_goes_with_what_else_is_set` went red.
- **Refusal beside a file removed:** both file cases of `test_clear_refuses_and_writes_nothing` went red.
- **Skill's `--clear` sentence removed:** `test_instruct_clears_a_part_its_preview_showed_as_none` went red.

The final run of the eight affected test files gave 1564 passed. There is nothing in `notes.md`, and I have no decisions to raise.

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ ! git grep -n "replaced but not removed\|--set takes --rank alone" -- docs README.md plugins/factory
```
