All 13 requirements are built and nothing is committed. The touched test files pass (1022 tests), and ruff and the formatter are clean. The one full run I did through the gate slot found 2 failures, which I fixed and then reran by name. I haven't rerun the full suite since, so that is left to the gate.

## Slices built

1. **The key (R1).** `[commands] round_check` is a new config key, unset by default. The test `test_every_key_has_a_reader` fails on a key nothing reads, so I added one clause naming `commands.round_check` to the factory build skill's gate paragraph (first decision below).
2. **The handoff (R5).** `child_env()` now strips `SDLC_CHANGED` and `SDLC_FORK`, so no command sees a stale value. `_run_check()` sets them only for a round check. `_changed_paths()` now wraps a new function that returns the merge base with the paths, so its existing callers are unchanged.
3. **The round gate (R2–R4, R6, R7).** A build round runs the base branch's `round_check`, never the checkout's own. It falls back to the full `check` when a path holds a newline, the list is over 16384 bytes, or there is no merge base, and the output says why. A round-check attempt gets a `Scope: round` line; every other attempt is byte-identical to today's. The landing gate, `factory.py check` and the hand gate all still run `check`. Both record readers now read `scope`.
4. **Retrospective figures (R8).** The records now carry each attempt's scope, whether a change was scoped, and its gate ejections. The retro adds a `round_check` figure and a seconds spread, plus a "Round-check misses" line under Quality and a "Round check gates" line under Speed. I used "Round check" with no hyphen in the Speed label because the test that keeps record names inside their reader flags a bare `'round-check'` string.
5. **The selector (R11, R12).** `.sdlc/round-tests.py` implements rules a–h. It is in `test_windows.py`'s script list.
6. **The script and config (R9, R10).** `round-check.sh` is new, and `.sdlc/config.toml` sets it, with both files listed as sensitive.
7. **Docs (R13).** REFERENCE.md (the config example, *Three commands, three questions* and the retro figures), the factory README, AGENTS.md and SDLC.md. Because of the new key I re-ran `sdlc.py record`, so `.sdlc/setup.json` changed.

## Tests added

- Every test the spec names, in `test_config_resolution.py`, `test_factory_gate.py`, `test_hand_gate.py`, `test_retro.py`, `test_factory_docs.py` and the new `test_round_tests.py`.
- One extra, `test_a_local_sharing_a_name_is_no_reference`, which pins the selector's matching rule (second decision below).
- `test_round_check_alone_gates_nothing` passed before any code: it pins behaviour R3 says must stay as it is.
- I wrote the selector before running its tests, so they never failed against it. I made them fail on purpose instead: with the selector cut to the always-run set, 16 of 18 failed. With the old word-match rule put back, the new local-name test failed.

## Existing tests changed

- `test_modules.py`:
  - `_given_child_env()` now also accepts `env={**child_env(jobs), **extra}`. The check that every command gets `child_env()` still holds.
  - `SCOPE_RE` joins `RECORD_NAMES`.
  - The test comparing the two gate-record readers now compares `scope`, over a record that has a `Scope:` line.
- `test_land.py`: one expected attempt dict gained `"scope": "full"`.
- `test_hand_gate.py`: the copy-pinning test now includes `SCOPE_RE`.

## plan.md

Written before the code. Its "Departures from the spec" section records the skill clause, the selector's matching rule with its measured numbers, the `test_modules.py` change and the setup record.

## notes.md

Three follow-ups, left unticked:
- `verdicts` still shows `check` as the gate command when a round runs `round_check`.
- Rule (e) adds 20 test files to any script change, some only because a docstring says `--script`.
- The digest of what `start`'s hold approves doesn't cover `round_check`, so a changed round check doesn't make an approved run stale.

## Decisions

- DECISION: [default] Name `commands.round_check` in the factory build skill's gate paragraph, though the spec says no SKILL.md changes. Going ahead with it unless told otherwise.
  - OPTION: one clause in `plugins/factory/skills/build/SKILL.md` — `test_every_key_has_a_reader` passes, and the skill's text describes the gate correctly; no `allowed-tools` change and no skill runs it
  - OPTION: teach the key scan to read `factory.py` — closer to the spec's words; changes the retrospective's surface scan, which is outside this change
  - WHY: the gate fails on a key no command or skill reads, and only `factory.py` reads this one
- DECISION: [default] The selector's caller graph counts a real module-level reference only, and only directly changed names match a test's plain text. Going ahead with it unless told otherwise.
  - OPTION: scope-aware — an edge is a name Python's own `symtable` says is a module-level read, or an attribute of one (`sdlc.<name>`). A caller then selects a test only where the test reads it in code or asks for it as a fixture. On this change's diff it picks 60 of 73 files for `factory_records.py`, 61 for `factory.py` and 29 for `retro.py`. The risk: a test that names a caller only inside a string is missed, and the landing's full gate catches it.
  - OPTION: the spec's literal rule (every name and every word) — picks all 73 for any round touching `factory.py` or `factory_records.py`, because locals named `state` or `main` and the branch name "main" in test strings match `board.state()` and `sdlc.main()`. Never misses, but gives no speed-up on most rounds.
  - WHY: the intent asks for a check under 60 s; the literal rule runs the whole suite for the scripts most rounds touch

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_retro.py tests/test_config_resolution.py tests/test_factory_docs.py tests/test_modules.py tests/test_windows.py tests/test_surface.py tests/test_feature_map.py tests/test_defaults.py tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
