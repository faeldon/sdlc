I've built 511 and left it uncommitted on its branch. Every check now gets `SDLC_BASE`, the commit the change's own work sits on, and as stacked in a train that is the commit of the change below. The full gate passed (7588 passed, 69 skipped). Since then I've made one rename, and the landing and module tests pass after it (183 passed).

**What was built, one slice at a time**
1. **`sdlc.py accept` sets `SDLC_BASE` (R1–R3).** By default it is the merge base of the base branch and `HEAD`, and it replaces any value already in the environment. When no base can be found, the variable is removed. `--base <commit>` is accepted only for an ancestor of `HEAD`; anything else is refused before any check runs. Accept's JSON now carries `base` and `warnings`.
2. **The `merge-base` warning (R6).** `acceptance()` returns `warnings`, one line per check whose command names `merge-base` as a word. A warning is never a problem, so `checks`, `accept`, `preflight` and `vet` behave as before apart from the new field.
3. **The train passes its `on` (R4, R5).** `accept_base()` in `factory.py` returns the train's `on` while the change is live with no stack under way, else nothing. `_accept_attempt()` passes it as `--base`, so `accept` and `precheck` both carry it.
4. **The landing shows the warning (R7).** Each check in `land_parts()` gets a `warning`. The line goes under the check's command and into the `checks` signal, never as an exclusion.
   - The spec says the batch's "details" show it, but the question's `details` text lists no commands. The `Acceptance checks` list is `land_shown()` (the batch's `shown`), so the warning goes there. `plan.md` records this.
5. **The approver is told (R8).** The approve prompt gets a new `checks-base` part, built from `sdlc.py checks`. It is left out when there is no `checks.md`, no warning, or the call fails.
6. **The docs (R9–R11).** I added prose to `builder.md`, the reference paragraph and ship's Step 1, plus two lines in the factory README. `checks.md` has a section for each of R9–R11, and all three pass.
   - Ship's `SKILL.md` has a line budget, so I squeezed Step 1 onto its existing long line. It now says less than I first wrote: the warning text itself gives the reason.

**What I broke to see each test fail** (each red on its assertion, code put back, test green again)
- R1: removed the line that sets `SDLC_BASE`; `test_accept_sets_sdlc_base_to_the_merge_base` failed (the check saw `unset`).
- R2: let the inherited value through; `test_accept_with_no_base_unsets_sdlc_base` failed (it saw `bogus`).
- R3: skipped the ancestor check; `test_accept_base_flag_names_an_ancestor_or_is_refused` failed (exit 0, not 1).
- R4: ignored `stacking`; `test_accept_base_is_the_trains_on_only_while_settled[mid-stack]` failed.
- R5: passed no `--base`; `test_a_check_on_sdlc_base_passes_as_stacked` failed, change 2 ejected for failed checks. The `merge-base` version, `test_a_check_on_merge_base_fails_as_stacked`, fails as stacked as the spec says.
- R6: dropped the warning; `test_merge_base_checks_are_warned_never_refused` failed.
- R7: dropped the signal line; `test_a_merge_base_check_is_warned_at_the_landing` failed (I first changed a `KeyError` in that test into an assertion).
- R8: made `check_warnings()` return nothing; `test_the_approver_is_told_of_merge_base_checks_only_when_warned` failed. The new recorded copy is `approve-checks-base.txt`, and every existing `approve*.txt` matches unchanged.
- R9–R11 are proved by `checks.md`. R12 is the gate run cited below.

**Changes to existing tests:** some tests compared exact dictionaries, so they now expect the new keys: two in `test_acceptance.py` (`base`, `warnings`) and two in `test_land.py` (`warning: None`).

**Other notes**
- Several runs, including a bare `python3` call, were refused when the machine had no free slot. My first full gate run failed twice, on an unused fixture and ship's line budget; both are fixed and the second run passed.
- On `accept 511` in this worktree, `base` is the merge base and `warnings` is `[]`. My own checks first named `merge-base` inside their grep patterns and were warned, so I rewrote them.
- `plan.md` now gives the final function names, the `land_shown()` point above, and the factory README edit. Nothing is left in `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 511
$ uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_skills.py::test_ship_s_skill_stays_under_its_budget
$ uv run --quiet --script scripts/sdlc.py accept 511
$ git grep -n "SDLC_BASE" -- README.md docs plugins/factory/README.md plugins/factory/agents/builder.md skills/ship/SKILL.md plugins/factory/prompts
$ uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py && uv run --group dev pytest -q tests/test_land.py::test_a_merge_base_check_is_warned_at_the_landing tests/test_land.py::test_land_question_says_checks_passed tests/test_modules.py
```
