I've made the change and left it uncommitted. The full suite run under worksteal had 2 failures, both caused by my session's environment rather than by worksteal. The before/after timing at `-n auto` wasn't rerun, because this session only had 1 core.

**Built** (Tier 1; I wrote a `plan.md` because the Approach touches more than a couple of files):
1. **The gate.** `check.sh` and `round-check.sh` now run `pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal`, with their comments updated. I updated the three tests that pin those command lines first and watched them fail (3 failed), then edited the scripts until they passed (3 passed). Those tests are `test_hand_gate.py::test_check_sh_takes_the_share` and the two round-check tests at `:1595` and `:1623`. The two round-check lines would have gone over ruff's 100 characters, so each string is now split in two.
2. **CI and the version floor.** CI's Linux job now runs `pytest -q -n auto --dist worksteal`; the Windows job is unchanged. `pyproject.toml` now requires `pytest-xdist>=3.2`, and `uv lock` changed only that floor in `uv.lock` (3.8.0 is still the locked version). Only a deliberate revert could undo these, so they are proved by two checks in the new `checks.md` rather than suite tests. Both failed before the edit and pass after it.
3. **Docs and `retro.test_times`.** The quoted pytest lines in `AGENTS.md` and `docs/CONTRIBUTING.md` now include the flag, and *The gate* section says what worksteal does. `retro.test_times` in `.sdlc/config.toml` uses it too. `docs/REFERENCE.md` is unchanged: its `pytest -n "${SDLC_CPUS:-auto}"` is an example for a host, not this repo's gate.

**The full run.** `factory.py check 387` ran the whole suite with worksteal: 6,300 passed, 62 skipped, 2 failed, in pytest's 682 s. Both failures are cases of `test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`. My builder session has `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` set, and the test never clears them. Rerun with both unset, all 3 cases pass. The failure has nothing to do with test order or this change. I left it out of this change and listed the fix as an unticked line in `notes.md`. I don't cite that full run below because it exited 1; the factory's gate will run the whole suite itself.

**`notes.md`:**
- The before/after figures from the intent (647 s with `load`, 616 s with `worksteal`, on the same 10-core machine). Running `-n auto` twice would have taken every core from other builds, so I didn't.
- `- [ ]` Rerun that comparison on an idle machine.
- `- [ ]` Clear the two timeout variables in that `test_machine.py` test.

**`plan.md`:** written before the code, and the build follows it.

- DECISION: [default] Switch `retro.test_times` to `--dist worksteal` as well? Going ahead with switching unless told otherwise.
  - OPTION: switch: test times are measured the way the gate runs the suite; times before and after the switch aren't fully comparable
  - OPTION: keep `load`: past figures stay comparable; the retro measures a schedule the gate no longer uses
  - WHY: each test's own time barely depends on the scheduler, and the retro should reflect the suite as the gate runs it
- PERSON: run `uv run --group dev pytest -q -n auto --dist load` and then `--dist worksteal` on an idle 10-core machine, and record both wall times in `notes.md` (the intent's third outcome); the maintainer
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_hand_gate.py::test_check_sh_takes_the_share tests/test_round_tests.py::test_round_check_runs_its_steps_in_order tests/test_round_tests.py::test_round_check_with_no_changed_path_runs_the_always_set_and_validates
$ grep -qxF '      - run: uv run --group dev pytest -q -n auto --dist worksteal' .github/workflows/check.yml && grep -qxF '      - run: uv run --group dev pytest -q -m portable' .github/workflows/check.yml
$ grep -qF '"pytest-xdist>=3.2",' pyproject.toml && grep -qF '{ name = "pytest-xdist", specifier = ">=3.2" }' uv.lock
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
