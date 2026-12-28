I've built 668: every place in `tests/test_train.py` that writes `.sdlc/config.toml` whole now keeps the light listing. The one exception is the test that needs its own sensitive list, and it now says so. Nothing outside that file changed, and the work is uncommitted. The 47 tests the change touches pass, but I didn't run the whole suite; the gate runs it next.

**What changed**
- **The helper:** a new `_config(body, light=True)` sits beside `_repo()`. It puts the light listing first, then the test's own config, so a key added after it still lands under `[commands]`. With `light=False` it returns the config unchanged. `_repo()` now builds its config through it.
- **The eleven sites:** each one the intent counted now writes through `_config()`. That includes the two changes' own configs in the bisect tests, so the base branch still lists the light path after that change lands.
- **Four more sites the intent didn't count:** these overwrote the config with plain `write_text` and also dropped the listing. They now go through `_config()` too: the hand-written-record test, the refused-push test, `_build_repo()` and the pull-request prerequisite test.
- **Full depth, said where it's chosen:** `_build_repo()` drops the listing only when it's given its own sensitive list, with a comment saying why. The marshal-prompt test now passes `light=False` in both places, with a comment: its own `[review]` table names the sensitive path the prompt has to carry. Two `[review]` tables in one file wouldn't load anyway.
- **The nit:** `entries.md` holds `Retire 2026-12-28-35`; I didn't touch the register.
- **New test:** `test_a_config_written_whole_keeps_the_light_listing` commits a config built by `_config()` with a key added after it. It checks the base reads back the light path and both commands with no warnings, and that `light=False` gives the config back unchanged.
- **Acceptance check:** `checks.md` has one check: no `".sdlc/config.toml":` site in the train tests skips `_config(`. Only putting a hand-built config back could fail it.

**Prove it can fail**
- **Helper requirement:** when I made `_config` return the config without the listing, the new test failed on its assertion, `assert [] == ['vault/**']`. When I put the listing after the config instead of first, it failed on `unknown key review.build`, which proves the ordering matters. I put the helper back with Edit and the test passed again.
- **Every-site requirement:** proved by the `checks.md` check. With one site reverted to a hand-built config, the check exited 1. I put the site back and it exited 0.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes only test helpers and test setup in `tests/test_train.py`, plus the change's folder; no script, skill or doc changes, so there's no plugin behaviour to review.

There's no `plan.md` or `notes.md`, and I raised no decisions.

## Evidence

- The new test, before the helper existed: failed with `NameError` (red).
- After adding `_config`: 1 passed.
- With the helper broken to drop the listing: 1 failed, `assert [] == ['vault/**']`. Broken to put the listing last: 1 failed, `['unknown key review.build']`. Put back: 1 passed.
- The touched tests, run by name: every test whose body changed, plus every test that calls `_build_repo` or `_round_scoped`. 47 passed, 455 deselected, in 79s.
- `uv run --group dev ruff format --check tests/test_train.py` and `ruff check`: clean.
- The `checks.md` block under `sh -e`: exit 0, and exit 1 with one site reverted.
- After putting that site back: the check passed again, and `test_reusable_gate_refuses` plus the new test gave 9 passed.
- Docs search: `git grep -n '_config(\|LIGHT_LISTED' -- README.md docs/` found only an unrelated `load_config()` mention in `docs/REFERENCE.md`, so no doc lists these helpers.
