I resolved the one conflict in `tests/test_stage_lifecycle.py`, in the `NAMES` entry for functions that ask only whether the stage is `shipped`.

- **From 789:** it renamed `landing.unmade_edits` to `landing._landed_put_back` in that list. I kept the rename.
- **From 792:** it added `closing._close_here` to the list. I kept that too.
- **What I left out:** I did not keep `landing.unmade_edits` from 792's side. `landing.py` still defines `unmade_edits`, but 789's diff replaced it in this list rather than adding to it, so I followed 789. The test passes with it absent, so the list is consistent.

The merged line reads `board.state closing._close_here factory._commit_failed landing._landed_put_back run_records.landed_tip sdlc._shipped`. No other file was touched, and I left nothing unkept from either spec.

## Evidence

`uv run --quiet --group dev pytest -q tests/test_stage_lifecycle.py` gave 52 passed. I did not run the full suite.
