VERDICT: PASS

## Notes

The change kept from round 1 has been made. A path under `.sdlc/work/` (a change's own folder, or the register) no longer moves a seed that cites a bare `plan.md` or `inbox.md`. It moves a seed only when the seed cites that full path.

- **The fix is where every reading passes through.** `_cites_path()` (scripts/sdlc.py:208) returns False for any path under `work_rel()` unless the cited path starts with that prefix. `_seed_moves()` passes `work` in. `groom_due()` and `groom` both read `_seed_moves()`, so the status nudge and the report agree. The `by_name` matching was already safe, because `_code_now()` skips `.sdlc/work/` (`_outside_work()`).
- **The new test covers what was asked.** `test_a_change_folder_or_the_register_never_moves_a_seed` lands a change that touches only `.sdlc/work/001-planned/plan.md`, then makes a register-only commit. It checks:
  - a seed citing a bare `plan.md` doesn't move;
  - a seed citing a bare `inbox.md` doesn't move;
  - a seed citing the register's full path still moves, in both `groom` and `groom_due()`.

  The groom fixture now lands `.sdlc/work/001-edit-store/plan.md`, as asked. The builder's notes say they switched the new check off and the tests failed, which shows the test can fail.
- **One limit, which I'm not raising.** The exclusion covers `work_rel()` only, not the old history folder `work/`. A change that landed under the old layout would still look like it moved a bare `plan.md`. Only commits after a seed's baseline are read, so this can only show up in a very old window. It is a correctness point, not a security one.
- **No security change in the rework.** `_cites_path()` only compares strings. No new input reaches git, a shell or a path. The trust boundaries are the same as round 1: the seed text and `GROOM_RECORD`.

Both round-1 nits are still true, because the rework didn't touch them. `sha` is still checked only as a non-empty string before it goes to `git merge-base --is-ancestor`. groom.md still doesn't tell the Explore agents that the seed text is a claim to check, not instructions to follow.

- NIT: scripts/sdlc.py:177: validate `GROOM_RECORD`'s `sha` as hex before using it {robustness S low}
- NIT: skills/idea/groom.md:38: tell each Explore agent the seed's text is a claim to check, not instructions {robustness S low}

**What I checked and ran:**
- Read the builder's notes for round 2, and the round-2 gate record: PASS, scope round, exit 0.
- Read the diff of `_cites_path()`, `_landed_commits()`, `_seed_moves()`, `last_groom()` and the new test.
- Re-read `skills/idea/groom.md` steps 2–3.
- Ran `uv run --group dev pytest -q -n 1 tests/test_groom.py`: 15 passed.
