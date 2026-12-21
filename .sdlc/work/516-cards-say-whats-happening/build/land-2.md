I resolved the one conflict, in `tests/test_board.py`. The board tests pass (616 passed, 87 skipped). I didn't run the full suite, and I didn't run any `checks.md` section.

**`tests/test_board.py`**

- **The conflict:** main had deleted `test_rounds_are_labelled_b_and_landings_l`, and 516 had added one line to it, `` assert "`P${r.round}`" in rows ``.
- **Where the deletion came from:** commit `446ad5cf` (514, "The tests 502 left") removed the test, replacing page-text tests with ones that run the page under node. 518's diffstat doesn't list this file.
- **What I did:** I kept main's deletion, so the test and 516's added line are gone. The `@pytest.mark.portable` above the conflict now marks `test_the_page_labels_a_landing_track_and_says_why_it_stopped`, which keeps main's rewritten body.
- **The rest of 516's additions** merged cleanly and I didn't edit them. These are the patch-round and waiting-deploy tests and the `PRECEDENCE` rows.

**What 516's spec is left short**

R13 says `test_rounds_are_labelled_b_and_landings_l` gains the `` `P${r.round}` `` check. That test no longer exists, so that sentence can't hold literally.

What the check was for is still covered:
- `test_a_patching_card_says_patching_now` runs `roundRows()` and asserts the labels are `B1, P1, P2, L1`.
- `test_a_patch_row_says_each_step` checks each patch row's cells, which is the node-run test R13 also asks for.

**Noticed and left alone**

The 19 skips in the filtered patch and deploy run are all `PRECEDENCE` pairs skipped because the two states set different stages. The node tests did run.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py
$ ! grep -nE '^(<<<<<<<|=======|>>>>>>>)|def test_rounds_are_labelled_b_and_landings_l' tests/test_board.py
$ uv run --group dev pytest -q -rs tests/test_board.py -k "patch or waiting_deploy or deploy_drawer or landings_notes or builds_line"
$ uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py && git log --oneline -S'def test_rounds_are_labelled_b_and_landings_l' HEAD -- tests/test_board.py && uv run --group dev pytest -q tests/test_board.py -k "test_a_patching_card_says_patching_now or test_a_patch_row_says_each_step or test_a_waiting_deploy_card_and_drawer_say_its_yours"
```
