Patch round 1 is built. While a patch round runs on a change whose landing stopped, the card's red row now tells the person to wait for it.

**The kept change**

- **land-1, ux (`scripts/board.py`, `yours()`):** done.
  - **Row:** while `entry["patching"]` is set, it reads `Landing stopped at <step> · patch round <k> is fixing it, wait`.
  - **Hover:** it reads `The landing stopped, and patch round <k> is running to fix it: wait for it.`
  - **Afterwards:** once no round is running, both go back to the old text.
  - **Left alone:** `column()` and `needs_of()` are untouched, so the card stays under Needs you. The row's icon and state are the same, and its command already said to wait.

`docs/REFERENCE.md` now gives the new row wording. It also said no card shows a row while the factory works on it, so I added this case as the exception. `plan.md` says nothing about this row, so it is unchanged.

**Tests added (`tests/test_board.py`)**

- `test_a_stopped_landing_being_patched_says_wait` has a stopped landing and a running round together, at `test` and put back at `shipped`. It checks the row, hover and command, that needs and column don't change, and that the old text returns when the round ends.
- `test_a_stopped_landing_being_patched_says_wait_from_its_files` checks the row's words from real run files at `test`, during the round and after it ends.

**Proof they can fail**

- **Row:** with the patching condition switched off, both tests failed on the old `fix it, then land again` words.
- **Hover:** with the hover set back to its fixed text, the first test failed on the hover, at both stages.
- Both breaks are restored.

On the final tree, the board, local-wording and feature-map tests gave 630 passed and 87 skipped, and lint and formatting are clean. I didn't run the full suite this round.

No answers were listed for this round, so there is no `BUILT:` line. I raised no decisions and added nothing to `notes.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_board.py tests/test_nothing_local.py tests/test_feature_map.py
$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests
```
