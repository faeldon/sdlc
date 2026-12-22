A change whose own `.sdlc/config.toml` sets, changes or removes `[commands] land_deploy_handover` now gets the landing's `commands` signal, so autopilot holds it for the person. The tests I ran by name pass. I haven't run the whole suite; that's left to the gate.

**Tier:** the prompt said Tier 2, but `intent.md` says `tier: 1` and there is no `spec.md`. I built to the intent's Approach, and wrote `plan.md` because the change touches several files.

**Built, in one slice**
- **Key:** `land_deploy_handover` is in `CLOSE_KEYS` in `landing.py`, right after `land_deploy`. The comment above it now covers how a deploy's exit is read. The other keys keep their order and signal wording, and close's own reading of the key is untouched.
- **Docs:** the key is named in the land skill's Step 1, the factory README and `docs/REFERENCE.md`. The autopilot skill doesn't list the close keys, so it is unchanged.
- **Land skill wording:** `SKILL.md` has a 33,000-byte limit, and my first wording went 41 bytes over. I shortened "each named with its value on the base and once it lands" to "each with its base and landed values" and left the limit alone.

**Tests**
- **New:** `test_a_change_that_sets_the_handover_codes_carries_a_signal` covers four cases: the change sets, changes or removes the key, or leaves it as forked.
- **Updated:** `test_close_keys_are_config_keys` now expects eight keys.
- **Already there:** `test_land_batch_holds_a_change_that_sets_a_close_key` shows autopilot holding any change with this signal.

**Broken runs**
- **The signal:** I removed the key from `CLOSE_KEYS`. The sets, changes and removes cases failed on their assertion, `[] == ['commands']`.
- **No signal when left as forked:** I made `close_keys_set()` name any key that is set. The as-forked case failed on its assertion.
- Both breaks are reverted and the tests are green again.

**Signal wording:** when the base doesn't have the key at all, the signal reads `unset → [77]`, as the Approach says. The Outcome's example, `[] → [77]`, appears only when the base sets `[]` explicitly. Both are tested.

`notes.md` wasn't needed, and I have no decisions to raise.

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py -k "close_key or close_value or handover_codes or only_the_base_changed or unparsable_config or push_remote"
$ uv run --group dev pytest -q tests/test_skills.py tests/test_nothing_local.py tests/test_modules.py::test_close_keys_are_config_keys
$ uv run --group dev pytest -q tests/test_autopilot.py -k "commands or close or land"
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_modules.py
$ git grep -n "archive.command" -- README.md docs plugins/factory AGENTS.md
```
