VERDICT: PASS

## Notes

- **Checks:** the change has no `checks.md`, so there were no acceptance checks to read.
- **End-to-end path:** the intent names no command. I used the closest one, the change's board tests, which run the page's own script under node against a stand-in page. I did not start a `board` server or click in a real browser.
- **What the tests showed:** all five named tests passed, with none skipped or marked as expected to fail.
  - A click on a deploy card opens its drawer, and a poll repaints it.
  - A deploy's drawer keeps none of the previous change's row.
  - Closing the drawer returns focus to the card.
  - Every id the page's script looks up is in its markup.
- **Lookups:** the search found no `$(…)` call with anything but a double-quoted id, so the new id test covers them all. It also found no remaining `d-needs`.
- **Suite:** I did not run it. The gate record I read, `build/round-1.gate.md`, is green (`./check.sh --round`, exit 0), but it is scoped to the round and comes from build round 1.

## Evidence

```
$ uv run --group dev pytest -q -rs tests/test_board.py::test_the_deploy_drawer_is_built_by_h tests/test_board.py::test_a_deploys_drawer_keeps_nothing_of_the_change_before_it tests/test_board.py::test_closing_a_deploys_drawer_returns_to_its_card tests/test_board.py::test_every_id_the_script_looks_up_is_in_the_markup tests/test_board.py::test_a_waiting_deploy_card_and_drawer_say_its_yours
$ grep -nE '(^|[^A-Za-z0-9_$])\$\([^"]|getElementById|d-needs' scripts/board.html
```
