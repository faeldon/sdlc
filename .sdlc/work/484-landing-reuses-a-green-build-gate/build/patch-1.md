Every landing gate now runs the leak scan over the change folders first, including a reused gate or a `land_rest` one, and a hit makes the gate red. I reran the two tests without a pipe this time: 4 and 1 passed. The full suite passes through `factory.py check 484`: 7364 passed, 69 skipped, with lint, format and both plugin validates passing.

**What a landing does now**
- **Before anything else:** `gate --land` (not the slow `--build`) scans the change's folder first. In a train, it also scans the folder of every change stacked under it, each read in its own worktree.
- **The scan:** it reuses the factory's existing `forbidden_lines()`, which is also the approver's folder check and `defuse`'s. It looks for home paths, a change cited by its bare number, and the terms in the main checkout's `.sdlc/terms.local`. A test keeps its shapes in step with `tests/test_nothing_local.py`.
- **A hit:** the gate is red without running any check or taking a slot. The record says `GATE: FAIL` and `Exit: leak`, and names each `<change>/<path>:<line>`, never the text itself. It also says `factory.py defuse <id>` can rewrite them. It doesn't look for a reuse or `land_rest` either, so the record has no `Scope:` or `Reused:` line.
- **In a train:** a reusable gate is never reused while a leak is present; the gate step is named instead and comes back red. That red is read like any other, so the train bisects and ejects the change holding the leak. Close only runs after a green gate, so this is always before close pushes.
- **Code:** the new function is `leak_lines()` in `landing.py`, added to the module pin in `tests/test_modules.py`. The run block in `_gate_step()` is only re-indented under the new branch.

**Tests** (in `tests/test_train.py`)
- `test_a_leak_in_the_folder_is_a_red_landing_gate`, run three ways: a landing that would reuse its round gate, one that would run `land_rest`, and one that runs `check`. In each, a home path is added to the change's `notes.md` after its round gate. The gate is red with `Exit: leak`, the check didn't run, the record names `notes.md:1` without the text, no reuse is reported, and the change is ejected, never closed.
- `test_a_leak_under_the_tip_ejects_the_change_that_holds_it`: in a train of two, a leak in the first change's folder turns the tip red, the bisection ejects the first change, and the second lands.
- All four failed before the code went in, with no ejection. The git-call budget test for a train of three still passes.

**Docs:** the factory README's gate paragraph, the landing gate paragraph in `docs/REFERENCE.md`, and the land skill's gate step each now say this. `plan.md` has a new "Patch round 1" section.

**Not covered** (also in `plan.md`):
- A host with no `[commands] check` has no landing gate, so nothing is scanned there.
- Text written after the gate and before close isn't scanned. The landing's own records are already scrubbed as they are written, so this only matters for something a person writes in that window.

- BUILT: D6: every landing gate (`gate --land`), a reused or `land_rest` one included, scans the change's folder and, in a train, each stacked change's folder for the leak scan's shapes and `.sdlc/terms.local` terms before anything runs; a hit is a red gate (`Exit: leak`, files and lines named, nothing run), so the train ejects the change before close pushes, and `_train_gate()` never reuses a gate while a leak is present.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak_in_the_folder or leak_under_the_tip"
$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "green_train_of_three_gates_once"
$ uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_train.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_train.py tests/test_modules.py
$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak or reusable_gate or round_gate or round_scope or land_rest or gate_was_reused or commit_fails_the_check or green_train_of_three or no_check_says"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_skills.py tests/test_nothing_local.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 484
```
