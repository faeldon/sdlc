# Notes

- [x] A change that edits its own `.sdlc/factory.toml` gets a hold digest from the base branch's → dropped: you decided D4 as "keep D1 as built", so this is the intended behaviour
  file (`_run_fields()`), not from the checkout's file its question was worded from. Both stay
  stable until the base branch changes, so a release still stops only on a base-branch change.
  Worth a line in `run_digest()`'s docstring if it ever matters.
- [x] `released_by()` runs `_start_out()` for each approving held change on every close. That is → dropped: not worth doing at the number of holds expected, and no reviewer found a cost
  cheap for a few holds. A train closing many changes with many holds open would repeat it.
- [x] AGENTS.md's factory paragraph could name the approving hold beside autopilot as a second → dropped: nothing in that paragraph is false, and the map changes only when it stops being true
  deferred approval. The spec leaves this open, so this change doesn't edit it.

- [x] test: tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcoding `mode`, `ui`, `models_at`, `max_runs` or `reviewers` there leaves the tests green; only `rounds` is exercised. Add a test on a host with non-default base-branch `factory.toml` values and a `[review] sensitive` list. It should assert `_run_fields(tree, tier)[k] == start_out[k]` for every `RUN_KEYS`, and that `start`'s `hold.run` is accepted by `hold` and differs once `sensitive` changes. → dropped: done, since `test_the_run_fields_are_the_run_start_names` now also asserts that `hold` accepts `start`'s digest, and the round-4 test review passed it
