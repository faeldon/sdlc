I've added the tests 334 asks for, and no script was changed. Each of the 15 ways I tried of dropping or emptying an override now fails the suite. Before this change, 6 of those 15 still passed. `tests/test_resolve.py` and `tests/test_train.py` pass (266 passed, 1 skipped), and so does the static test. I didn't run the full suite; the gate runs it next. Everything is left uncommitted.

**What I added**
- **A static test** in `tests/test_modules.py`, `test_each_override_is_passed_where_it_is_set`. It reads the code and holds a table of what each git call passes, function by function. It covers the landing's three rebases, core's `_go_on()` and its two callers, the push, the notes fetch, the update check, and `_base_tree()`. It fails when a call passes nothing, `{}`, or a different dict. When a call passes a variable, the test checks that it was set once to the dict 333's test expects and isn't changed or reused anywhere else. That catches `env.clear()` or a later `env = {}`. Because of that, the patched-`subprocess.run` test in Approach step 2 wasn't needed.
- **A failing editor** in `tests/test_resolve.py` and `tests/test_train.py`: every test in those files now runs with `GIT_EDITOR=false`. A rebase that loses its own `GIT_EDITOR=true` fails there instead of quietly using the shell's editor setting.

**Proving each test can fail.** I broke each override in turn with a throwaway script (kept outside the repo), ran the tests, and restored the file each time. All 15 went red under the new static test. Six of them passed 333's existing test: the two `_rebase_settling` drops, the three landing `cmd_resolve` cases, `_go_on(tree, {})`, and `_base_tree` resetting `env = {}` (that's seven cases; the last-id `_go_on(tree, {})` path is one of them). Under the failing editor:
- dropping the override on the `--continue` in `_rebase_settling` failed 3 train tests;
- emptying it on the `--continue` in landing `cmd_resolve` failed 18;
- dropping it inside `_go_on` failed 2 resolve tests.

The full table is in `notes.md`. I didn't cite those mutation runs below because they were chained with `;`.

**Two places only the static test covers:**
- **The landing close step's `rebase --onto`:** with no conflict, git never opens an editor, so `GIT_EDITOR=false` can't show the loss.
- **The `.sdlc/last-id` path of sdlc's `cmd_resolve`:** `test_resolve.py` never takes that path.

**Plan:** I wrote a short `plan.md` because the change touches three files. The one change from the Approach is that step 2 was dropped, since the static test already follows values passed through a variable.

Nothing is left for later in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_modules.py::test_each_override_is_passed_where_it_is_set tests/test_modules.py::test_each_git_call_keeps_its_overrides
$ uv run --group dev ruff format --check tests/test_modules.py tests/test_resolve.py tests/test_train.py && uv run --group dev ruff check tests/test_modules.py tests/test_resolve.py tests/test_train.py
$ uv run --group dev pytest -q -n 4 tests/test_resolve.py tests/test_train.py
$ uv run --group dev pytest -q tests/test_modules.py tests/test_suite_shape.py tests/test_nothing_local.py
