# Notes

- [x] The two families' `_git` is the same code, but `tests/factory_helpers.py` already has a `_git` → seed: 2026-12-31-11
  that passes `text=True` where theirs pass `encoding="utf-8"`. Saying it once means changing
  factory_helpers' to `encoding="utf-8"` (the Windows rule), which changes every factory test file
  that imports it, so it is left as two copies here.
- [x] Run inside an agent's session (`SDLC_FACTORY_AGENT_SESSION` set), all of → seed: 2026-12-31-12
  `tests/test_train_lifecycle.py`'s train tests and
  `test_a_put_back_change_takes_its_patch_into_its_landing_commit` fail, refused as "never in an
  agent's session". That was already so at `75dc1e74` (the old `test_train.py` fails the same way).
  The lifecycle file takes no `as_the_person` mark; why the put-back test fails under the mark
  wasn't looked into. A gate run outside an agent session doesn't see either.
- [x] `test_land_checks.py` is close to the 2,600 limit (2,584 lines). The next section added → dropped: a guard for a future edit, already enforced by the `checks.md` size check and shown at the landing
  to it should go in a file of its own.
