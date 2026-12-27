I've built 631 and the full check passed (it ran on the remote gate). Nothing is committed and there is no `plan.md` or `notes.md`.

## Slices

1. **The core figures in `factory.py tune`.** `tuning.py` has a new `CORE_TUNE_KEYS` tuple (`commands.check`, `commands.round_check`, `commands.land_rest`, `review.sensitive`) and a `_core()` function. It runs this version's `sdlc.py tune` once, through `factory._sdlc(["tune"], main, pinned=True)`. It copies each key's `figures` as they are and adds `measured` (true when a row has a value and is neither `unmeasured` nor `few`). The output gains `core` and `core_why` after `keys`. If `sdlc.py` is missing, the run fails, it prints no JSON or a key is absent, `core` is null and `core_why` says which. The factory's own keys print as before. The module docstring's "Read-only" line now names the one `sdlc.py tune` run.
2. **The factory tune skill.** Step 0 explains `core` and `core_why`. Step 4 ends with ``<keys> have figures in sdlc.py tune: run /sdlc:setup tune to see them and propose values.``, naming each `measured` key; with none, or `core` null, the line is left out. The stop with no edit in Step 1 prints the same line.
3. **The retrospective** (`skills/retro/SKILL.md`):
   - **Step 2:** the settings bullet now covers `.sdlc/factory.toml` values, only where `prose.factory_skills` is present: slot waits against `machine.slots`, base moves against `land.moves`, ejections against `land.batch`, and the share of runs at full depth against `rounds` and `[light]`. The disposition is `/sdlc-factory:tune`, and the bullet says to run neither tune.
   - **Step 3:** the Tune disposition names whichever tune owns the key.
   - **Step 7:** the end line names `<tunes>` by the file each finding's key lives in.

## Tests

- **`tests/test_factory_tune.py`:**
  - `test_tune_copies_the_core_keys_figures_from_sdlc_tune`: the four keys in order, figures copied, `measured` set, one pinned `tune` call from the main checkout, and the core part never reads `.sdlc/config.toml`.
  - `test_tune_s_core_part_is_null_with_why_when_sdlc_tune_can_t_be_read`, 5 cases: no `sdlc`, no JSON, no `keys`, a missing key, a non-zero exit. In each the factory's own `keys` and `overall` are unchanged.
  - `test_tune_skill_points_to_setup_tune_for_the_core_keys`.
  - `test_tune_prints_a_key_a_line_and_writes_nothing` now runs the real `sdlc.py tune`: the new parts appear, `core_why` is null, and nothing in the checkout, common dir or refs changes.
  - An autouse fixture stubs only `sdlc.py tune` in the other tests, so they don't each start a process. Every other `sdlc.py` call still runs for real.
- **`tests/test_skills.py`:** new `test_the_retro_points_to_the_factory_s_tune_for_its_keys`. 625's test now expects the `<tunes>` end line.

**Proof each test can fail** (each break was made with Edit, seen red on its assertion, then restored and seen green):
- **Core figures:** I dropped the `few` condition from `measured`. The copies test went red with `measured: True != False` on `commands.round_check`.
- **Null with why:** I made `if code != 0` fall through. The `exited 1` case went red: "sdlc.py tune's output has no keys" was given where "sdlc.py tune exited 1" was expected.
- **Factory skill end line:** I removed "; with none, or `core` null, leave it out". The skill test went red.
- **Retrospective:** I reverted Step 7's `<tunes>` naming to `/sdlc:setup tune` alone. The retro test went red.

**Runs:** `pytest -n 4` on `test_factory_tune.py`, `test_skills.py`, `test_modules.py` and `test_feature_map.py` gave 933 passed. Ruff check is clean. The full `check` passed.

## Docs brought in line
- `plugins/factory/README.md`, *Tuning the settings*: `core`, `core_why`, the end line, and the retrospective pointing there.
- `docs/REFERENCE.md`: the retrospective's pointer covers `/sdlc-factory:tune`, and the factory's tune points back.
- `docs/FEATURES.md`: the `/sdlc-factory:tune` entry names the core figures.
- `factory.py`'s module docstring: `tune` added to the commands that run `sdlc.py`.

- DECISION: [default: spec] Run `sdlc.py tune` through `factory._sdlc()` rather than with `child_env()` as the Approach says. Going ahead with `_sdlc()` unless told otherwise.
  - OPTION: `factory._sdlc()` — it is how every other factory command runs `sdlc.py`: this version is pinned, the env is `host_env()` without `UNSET_FOR_SDLC`, there is a timeout, and no shell
  - OPTION: a new `child_env()` subprocess — follows the Approach word for word, but is a second way of running `sdlc.py` to keep in step
  - WHY: AGENTS.md says the factory runs core only through the `sdlc.py` that `sdlc_path()` finds, and `_sdlc()` already does exactly that
- DECISION: [default: spec] Leave train sizes out of the retrospective's `land.batch` evidence. Going ahead with ejections alone unless told otherwise.
  - OPTION: ejections alone — the retrospective's `pipeline` counts hold `landing.ejections`, and as far as I can tell no train sizes
  - OPTION: add train sizes — `retro.py` would have to count them, which the intent rules out ("reads only the figures its counts already carry")
  - WHY: the intent's constraint that the retrospective adds no new counts
- FINDING: the remote gate warned during this check that the gate mirror's Actions budget runs out today (2026-12-27), before it resets on 2027-01-01. Raising it by about $167 would cover the gap. Until then, round gates will fall back to running on this machine.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_factory_tune.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
$ uv run --group dev ruff check plugins/factory/scripts/tuning.py plugins/factory/scripts/factory.py tests/test_factory_tune.py tests/test_skills.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 631
```
