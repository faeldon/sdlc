---
id: 445
slug: round-gates-skip-the-slow-scratch-repo-tests
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 445 — Round gates skip the slow scratch-repo tests unless the round touches their code · plan

> Written after reading the code. Tier 1, planned because the Approach touches more than a couple
> of files.

## Files to change

- `tests/round_gate.py` (new): the one trigger map, `TRIGGERS` (each left-out test file → the
  paths that bring its `tmp_path` tests back), `UNTRIGGERED` (what those files load that brings
  none back, each with its reason), `left_out(changed)` and `deselect(items, changed, root)`.
- `tests/conftest.py`: a `--round` pytest option (`pytest_addoption`) and a
  `pytest_collection_modifyitems` that, only under `--round`, hands the items to
  `round_gate.deselect()` with `SDLC_CHANGED`, reporting the dropped ones through
  `pytest_deselected`. A `-p` plugin was the Approach's first idea, but `-p` imports before
  `tests/` is on `sys.path`, and `PYTHONPATH=tests` would reach every child a test starts; the
  conftest is already loaded at startup (`testpaths`), so its option is the narrower route.
- `check.sh`: `./check.sh --round` runs the same steps, passing `--round` to the one pytest line;
  any other argument is refused before a step runs, so `./check.sh` alone is unchanged. This
  settles the open question: one list of steps, not a second script.
- `.sdlc/config.toml`: `[commands] round_check = "./check.sh --round"`.
- `tests/test_round_gate.py` (new): the selection's tests.
- `tests/test_hand_gate.py`: `test_check_sh_takes_the_share` pins `check.sh`'s pytest line
  exactly; the pin now includes the round flag's expansion.
- `tests/test_prompt_paths.py`: `seen`/`sent` read as prompt names within a top-level function
  that fills them with a prompt (appends the value after `-p`) or takes them from a module helper
  that does and returns them (`_prompts()`, `_session()`); never elsewhere, so `test_machine.py`'s
  `seen` path and `test_push.py`'s `seen` dict stay out.
- `docs/CONTRIBUTING.md`, *The gate*: what a round's gate leaves out, why, and what brings it back.
- `.sdlc/work/445-…/checks.md`: the config key and `check.sh`'s pytest line carrying the round flag.

Reused: `_guards()`'s existing walk (`test_prompt_paths.py`), pytest's own `pytest_deselected`
hook, `item.fixturenames` for "takes `tmp_path`".

## Work order

1. **Selection.** `round_gate.py`, the conftest option and hook, `check.sh --round`, the config
   key. Tests first: `left_out()` and `deselect()` on stand-in items, then a real
   `pytest --round --co` of `tests/test_retro.py` in a subprocess with a trigger and without.
2. **Trigger map pinned.** Paths exist; a static scan of each left-out file (and the test helpers
   it imports, transitively) for local imports, `.py` paths it names and `sdlc.<module>` /
   `factory.<module>` it reaches: each found path is a trigger of that file or in `UNTRIGGERED`.
   A sample file proves the scan can fail.
3. **Prompt guard (nit 2026-12-18-13).** Test-first sample in
   `test_the_guard_finds_an_exposed_assertion`, then the per-function names.
4. **Docs and checks.** CONTRIBUTING's *The gate*, `checks.md`.

## Tests

- Outcome 2 (triggers, unset): `test_left_out_*`, `test_deselect_*` in `test_round_gate.py`.
- Outcome 5 (both cases, end to end): `test_a_round_collects_*` runs `pytest --round --co`.
- Outcome 3 (one place, paths exist, loads named): `test_every_trigger_path_exists`,
  `test_every_load_of_a_left_out_file_is_named`, `test_the_load_scan_can_fail`.
- Outcome 4 (`./check.sh` plain unchanged): the subprocess test's run without `--round` keeps
  every test; `test_check_refuses_an_unknown_argument`. The landing gate, ship, hand gate and
  `factory.py check` run `check`, unchanged.
- Outcome 1 (config): `checks.md`.
- Outcome 6 (nit): `test_the_guard_finds_an_exposed_assertion` widened, and
  `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` stays green.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, and no host reads this config.
