---
id: 269
slug: landing-ship-args-agree
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 269 — A landing and the change's own ship agree on ship's arguments · plan

> Written after reading `factory.py`'s `_sdlc()`/`UNSET_FOR_SDLC`/`sdlc_path()`, `landing.py`'s
> `_preflight()`, `cmd_land()` and `cmd_land_close()`, and `sdlc.py`'s `_own_script()`/`_run_own()`.

## Files to change

- `plugins/factory/scripts/factory.py`: add `OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"` (a copy of
  `sdlc.py`'s), name it in `UNSET_FOR_SDLC`, rewrite the comment above it, and give `_sdlc()` a
  keyword `pinned=False` that sets `env[OWN_SCRIPT_ENV] = "factory"`.
- `plugins/factory/scripts/landing.py`: `_preflight()` and both `ship` calls in `cmd_land()` pass
  `pinned=True`. `close`, `config`, `bugs`, `next-entry` stay as they are.
- `tests/test_land.py`: new tests for R1, R2 (calls and source scan), R3 (end to end), R4, R6;
  the existing stand-ins `_with_cases()` and `_ship_calls()` wrap the real `_sdlc` and take
  `**kw` through, since the landing now passes `pinned`.
- `tests/test_factory_decisions.py`: the `lambda args, cwd` stand-in in
  `test_a_superseded_default_is_neither_assumed_nor_a_signal_nor_a_decision` takes `**kw`, since
  `land-check`'s `_preflight()` reaches it pinned.
- `docs/CONTRIBUTING.md`: one sentence in "Before it lands, a change runs its own script where it
  writes".
- `plugins/factory/README.md`: the same fact where it describes the landing's `ship`.
- Nothing in `scripts/sdlc.py` or `scripts/closing.py` (R4, R5). No AGENTS.md edit.

Reused: `factory.sdlc_path()` (monkeypatched in R1's test to a stand-in), `_repo()`, `_ready()`,
`_resnap()`, `_folder()` in `tests/test_land.py`.

## Work order

1. **The pin itself (R1, R6).** Test first: `_sdlc` against a stand-in script printing its
   environment, pinned and unpinned; `factory.OWN_SCRIPT_ENV == sdlc.OWN_SCRIPT_ENV`. Then the
   constant and the keyword. Stops with nothing calling `pinned` yet.
2. **The landing pins its own-script calls (R2, R4).** Test first: a recording stand-in for
   `factory._sdlc` driving `cmd_land`'s `stage: test` path, its rerun after a failed commit,
   `_preflight`, and `cmd_land_close`; and a source scan of `landing.py`. Then `pinned=True` on the
   three calls; update the two wrapping stand-ins to pass `**kw` through.
3. **End to end (R3).** A scratch repo laid out as the plugin's own (`.claude-plugin/plugin.json`
   naming `sdlc`, a `scripts/sdlc.py`), a change whose worktree replaces `scripts/sdlc.py` with a
   script that writes a marker whenever it runs and refuses `ship` without
   `--a-flag-only-the-change-knows`. Seen red with the pin taken out, green with it.
4. **Docs.** CONTRIBUTING.md and the factory README.

## Tests

- R1: `test_a_pinned_sdlc_call_stops_the_own_script_handoff` — stand-in `sdlc_path()` script run
  under `sys.executable` (`shutil.which` stubbed so no `uv`), so it is `portable`.
- R2: `test_the_landing_pins_every_ship_and_preflight` (recording stand-in) and
  `test_every_landing_call_to_an_own_script_command_is_pinned` (source scan against
  `sdlc.OWN_SCRIPT_CMDS`).
- R3: `test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory` (`needs_uv`).
- R4: the R2 recording test drives `cmd_land_close` and asserts `close` is unpinned;
  `tests/test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold` stays green.
- R5: `tests/test_archive.py`'s three own-script tests, run unchanged.
- R6: `test_the_factory_names_the_own_script_variable_as_sdlc_does`.

## Rollback

`git revert` covers it all: no data written, nothing published, no state outside the repo.
