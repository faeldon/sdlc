DECISION: READY

## Why
All three parts are built and tested. The reviewers all passed, the remote gate passed, and the builder showed that each new test fails when its code is broken. Seed 25's premise didn't hold, so that part adds a test and no code. D1 records this as a finding only.

## Open items
- None. All three reviewers passed. Their two nits are style only: the nested conditional that builds `less` in `factory.py`, and the short rewrapped line in `SKILL.md`.

## Decisions to confirm
- D1 is an unticked `finding`. It asks nothing of the build, and the landing's yes records it as seen.
- There are no open defaults.

## What the person should see at the landing
- SHOWN: Seed 2026-12-28-25 needed no code. `_record_land()` already carries `LEFT-OUT:` through `close`, so the change adds only an end-to-end test — it shows why part 1 has no code diff.
- SHOWN: `skills/build/SKILL.md` quotes only the single-reviewer wording. At most one reviewer can be skippable since 651, and a several-reviewer note would push the skill over its byte budget. The script keeps the several form, and a test pins both wordings.
- SHOWN: The fixture default is pinned by a `checks.md` check, not by a suite test. Every train test passes at either depth.
- SHOWN: The gate mirror's Actions budget runs out about 2026-12-29, so later gates fall back to local.

## For the person at ship
- Look first at `plugins/factory/scripts/factory.py`, `skips_clause()` and `build_preview()`. Then look at `_repo()`, `_three()` and `_conflicting()` in `tests/test_train.py`, where the light listing now sits before `[commands]`.
- The change touches no published interface that needs approval.

- IMPACT: none — only the build question's wording for one skippable reviewer, plus test fixtures and a new test. No config key, interface or behaviour a user receives changed.

- UNDONE: Tests that overwrite `.sdlc/config.toml` whole after `_repo()` (`_commit(root, {".sdlc/config.toml": ...})` and friends) drop the light listing and run at the full depth, as before this change; each could carry the listing too, if the suite is to read light throughout. → nit: tests/test_train.py: Carry the light listing in train tests that overwrite config.toml whole {tests M low}
