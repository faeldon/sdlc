Clicking a deploy card opens its drawer again, with the deploy's `said` line, and a later poll repaints it. The missing id was also hiding a second bug, which I fixed too (see the decision below).

The prompt called this Tier 2, but `intent.md` says `tier: 1`. I built to its Approach and, since the change is two files, wrote no `plan.md`.

## Built
- **The missing id:** `paintDeploy()` in `scripts/board.html` now writes to `d-yours`. That element sits inside `.d-head`, which settles the intent's open question: both readings are the same place.
- **The stale row:** `openDeploy()` now clears `d-row`, as `openSeeds()` already did. Without that, a deploy opened after a change's drawer still showed that change's row.
- **The `xfail` mark:** it's gone from `test_the_deploy_drawer_is_built_by_h`, which covers nit 2026-12-22-11.

## Tests and their broken runs
- **`said` line on opening:** I made `paintDeploy()` write an empty string, and `test_the_deploy_drawer_is_built_by_h` failed on its `said` assertion.
- **Repaint on a poll:** I removed `render()`'s call to `paintDeploy()`, and the same test failed on "its deploy moved".
- **Every looked-up id exists:** the new `test_every_id_the_script_looks_up_is_in_the_markup` failed on the original code with `no such id: ['d-needs']`. It reads literal `$("…")` lookups.
- **No stale row:** the new `test_a_deploys_drawer_keeps_nothing_of_the_change_before_it` failed on its assertion with only the id fixed.
- **Closing the drawer:** `test_closing_a_deploys_drawer_returns_to_its_card` now clicks the card instead of setting the drawer open by hand. It failed on the original code.

The four named tests pass. All of `tests/test_board.py` gave 627 passed and 87 skipped; I didn't look into the skips, and none of the four is among them. I didn't run the full check or the real-browser tests in `tests/test_board_browser.py`.

The change alters no count or list, so there were no docs to bring in line. I left nothing in `notes.md`.

- DECISION: [default: scope] Clear the previous change's row when a deploy's drawer opens, though the intent says only one id changes? Going ahead with the fix unless told otherwise.
  - OPTION: fix it here — one line and one test, and the reopened drawer is right; slightly wider than the intent
  - OPTION: file it as a bug — keeps this change to one id; the drawer shows another change's row until that lands
  - WHY: the throw was hiding it, so fixing the id alone would expose it to the person

## Evidence

```
$ uv run --group dev pytest -q -rs tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
$ uv run --group dev pytest -q tests/test_board.py -n 1
$ uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py
$ ! git grep -nF '$("d-needs")' -- scripts tests docs README.md
```
