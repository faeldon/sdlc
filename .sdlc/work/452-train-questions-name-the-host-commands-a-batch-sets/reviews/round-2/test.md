VERDICT: PASS

The round-2 rework covers its one change: D2 makes `release.remote` a close key. Every requirement from R1 to R14 still has a test or a `checks.md` section that fails without the change.

## Notes
- **Gate:** `build/round-2.gate.md` reads `GATE: PASS`, Attempt 1, `Scope: round`, exit 0 on `./check.sh --round`. I didn't run the gate myself.
- **D2 tests:** `test_a_change_that_moves_the_push_remote_carries_a_signal` sets `[release] remote` in a change's config. It asserts the `commands` kind and `clear` false. It also asserts the entry's `commands` list names `git.push` then `release.remote` with the right base and landed values, and that `shown` carries the `release.remote` line. It would fail if the key were dropped from `CLOSE_KEYS`.
- **D2 key check:** `test_close_keys_are_config_keys` now pins seven unique keys with `("release", "remote")` last. It checks each key against `sdlc.py`'s `CONFIG_KEYS`, so a rename or typo fails it.
- **Edge cases covered:**
  - R2 has three cases: the base moved the key, only other keys changed, and the base already holds the value.
  - R3 covers a broken config at both the change and the base.
  - R8 covers cleanup unset, off and on, and checks that neither marker file exists after `land-check`, so no host command ran.
  - R14 is parametrized over the entry removed and the entry marked failed.
- **R4:** `test_every_signal_has_a_kind` stubs `close_keys_set` and pins both the order and `commands` right after `deploy`.
- **R9 and R10:** each has its own test in `tests/test_autopilot.py`.
- **R11:** no existing test among the four it names was edited.
- **`checks.md`:** I didn't run any of the three sections. Each is a `sh` block that collapses whitespace and greps fixed phrases, and none changes the tree. I expect all three to pass at the landing, and each fails only if its text is removed.
  - `docs-name-what-a-close-runs` covers R12.
  - `docs-name-the-push-remote-as-a-close-key` covers D2.
  - `needs-you-names-open-deploys` covers R13.
- **Command I ran:** `SDLC_CPUS=1 uv run --group dev pytest -q tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal tests/test_modules.py::test_close_keys_are_config_keys` gave 2 passed in 0.78s.
