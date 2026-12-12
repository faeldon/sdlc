I built all of R1–R10. The 46 tests in `tests/test_surface.py` and `tests/test_feature_map.py` pass, and ruff is clean. The full gate (`factory.py check 345`) didn't finish: it waited 387s for a gate slot, got about 30% through pytest, and was stopped at the time limit. I didn't restart it because it already had the longest timeout allowed, so R10 rests on the factory's own gate run.

**Plan.** I wrote `plan.md` in five slices with the tests mapped to each requirement. The only edit after that: it now says R3's and R7's tests pass before and after the change, so they had no red phase.

**Slices:**
1. **Side-file call sites (R1, R8).** `SKILL_RUNS` gets the key `"sdlc:intent/batch.md": "outside"`. `_callers()` files a call under `<skill>/<path.name>` when `SKILL_RUNS` classes that file, and under the skill otherwise. `_skill_where()` looks up the site, then its skill, then defaults to `inside`.
   - `test_a_batch_only_call_runs_outside` failed first with a KeyError, then passed.
   - The extended `test_every_skill_says_where_it_runs` checks every key: it must be a skill folder, or `plugin:name/<file>.md` naming a real side file other than `SKILL.md`. I injected a key for a missing `sdlc:intent/nope.md` and the test failed with "names no side file".
2. **Commands whose recorded callers never ran (R2, R3, R7).** `_states()`' `measured()` reads a command as `IDLE_CALLER_WHY` ("no skill that records its calls ran") when no call counted it and none of its `inside` call sites' skills ran in the window. It uses the `_uses()` counter `_states()` already builds.
   - `test_a_command_whose_recorded_callers_never_ran_is_unmeasured` was red before the change.
   - `test_a_command_its_recorded_caller_ran_without_is_unused` and `test_a_skill_is_measured_by_its_own_runs` pin what must stay `unused`.
3. **Windows with no `Sdlc-Skill` lines (R4).** A command with zero calls reads `UNRECORDED_WHY` in such a window. `test_a_window_without_skill_lines_measures_no_idle_command` was red before. The existing tests for the retire walk still pass.
4. **Keys and the retire walk (R5, R6).** A key whose readers are all unmeasured now takes `UNRECORDED_WHY` if any reader has it, then `IDLE_CALLER_WHY`, then `UNSEEN_READ_WHY`. `_retire()` needed only a docstring change, because it already passes over every `unmeasured` window. `test_a_key_read_only_by_idle_commands_is_passed_over` and `test_an_idle_window_is_passed_over_in_the_retire_walk` were both red before.
5. **Reference (R9).** The `surface` paragraph in `docs/REFERENCE.md` now quotes all five whys word for word and explains the side-file call site, the idle-caller rule and the window with no skill lines. `test_the_reference_quotes_every_surface_why` was red before.

**On this repo's own history** (a read-only in-process check): `groups`, `mark-spec` and `write-spec` are now `unmeasured` and off the retire list. `sdlc:spec`, `sdlc-factory:spec`, `findings` and `next` stay on it. `lookup` also stays on it, which is the default decision below.

Nothing left in `notes.md`.

- DECISION: [default] Keep `sdlc.py:lookup` on the retire list while a by-hand `/sdlc:intent` runs recorded, as the spec's Design says. Going ahead unless told otherwise.
  - OPTION: keep it, per the spec — the rule stays "a recorded caller ran"; but `/sdlc:intent` calls `lookup` only when `docs.project.fields` names fields, and this repo names none, so here the call could never have happened
  - OPTION: also count the caller as idle when its call depends on config that's off — `lookup` would leave the list here, but it needs a per-call-site condition, which the spec rejected as an alternative
  - WHY: R1–R7 settle the rule, and the Design names this exact outcome for `lookup` as the person's call
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_surface.py tests/test_feature_map.py
$ uv run --group dev ruff check scripts/retro.py tests/test_surface.py && uv run --group dev ruff format --check scripts/retro.py tests/test_surface.py
