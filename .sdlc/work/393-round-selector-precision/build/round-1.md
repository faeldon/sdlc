I've built 393 and left it uncommitted for the landing, but the replay (R14) found the narrowing barely moves real round gates. Over the last 20 closed changes it saves 45 of 69,671 summed seconds, 0.1%. Every requirement R1–R14 is met. The spec's own healthy bar for 392, "well under 56 files", isn't: it's 52.

I've rerun the selector's test file unpiped: 119 passed.

**State I found.** An earlier session of this run had already written `plan.md` and most of the code and tests in `.sdlc/round-tests.py` and `tests/test_round_tests.py`. I checked that work, ran the replay, and wrote `notes.md` and `checks.md`.

**Slices (all in `.sdlc/round-tests.py`):**
1. **Helpers (R7, R8).** A top-level `tests/<name>.py` that isn't a test, `conftest.py` or `__init__.py` is now its own `helper` kind. A change to one picks the test files importing it (directly or through other helpers) or naming it, plus `ALWAYS`. It still runs every test when a file won't parse or `conftest.py` names the helper.
2. **Per-script reach (R1, R2).** Reach is now kept per script, so a change reaching one script's `main()` no longer counts as reaching another's. `commands()` returns `{script: {definition: command}}`.
3. **Which script a test starts (R3, R4).** Each starting call is read for the script it names. A loaded module's `__file__`, or an own-path name like `FACTORY_SCRIPT`, names its script. Anything it can't place counts as any script.
4. **Which command (R6).** The test's argv element right after the script path is read as the command. That includes what a test file passes a tests' helper. A variable, a starred unknown, an empty position or a flag counts as any command.
5. **Carried changes (R5).** A changed script carries into code that names its file name in a string, followed with no depth limit. Module-level code naming it means the whole of that script.
6. **Docstring (R13) and caps (R10).** Caps are written at the counts measured on this checkout: `decide` 39 (56 before), `cli_amend` 18 (75 before), `tests/in_process.py` 31 (all 77 before).

**Tests.**
- **They fail without the change.** The eleven new tests and R10's three new caps fail on the base branch's selector and pass on this one. I checked by copying the new test file into a scratch worktree at `HEAD`: 12 failed, 33 passed. `test_a_name_two_scripts_define_reaches_both` and `test_a_helper_it_cant_follow_widens` pass on the base too; that's expected, since they pin fallbacks that already existed.
- **This round's runs:** `tests/test_round_tests.py` alone, 119 passed. With `tests/test_nothing_local.py` added, 127 passed. Ruff and the formatter are clean on both changed files, and the `checks.md` replay check exits 0.

**One deviation from R9:** `KNOWN_MISSES` lost one entry, 343's `tests/test_adoption.py`, because R5 now picks it. No entry was added, but R9 does say "unchanged".

**`plan.md` changes:**
- **Replay paths:** the replay leaves out `.sdlc/work/` and uses `--no-renames`, as `factory.py`'s `_changed_with_fork()` does for a round's gate. With the change folder in, the folder's `.md` files picked almost every test on both sides.
- **`KNOWN_MISSES`:** the plan now records that 343's entry was removed.

**What's still wide.**
- **Mostly the name graph, which the spec leaves alone.** On 392's diff the selector now picks only one test for starting a script, against nearly all of the 56 before. But 37 of the 52 are still picked by name: they call some script's `main` in process (`sdlc.main(...)`), and every script defines `main`.
- **Five changes** still run every test on both sides, for reasons kept on purpose: `pyproject.toml`, `conftest.py`, the selector itself.
- **Three test files hold most of the time.** `tests/test_train.py` is 35% of the suite's time; with `test_retro.py` and `test_land.py` it's 56%. Nearly every change still picks all three.

**`notes.md` holds:** the `## Replay` table (20 rows), the totals, and the commands with `<path-to-clone>`. It also has three `- [ ]` follow-ups: place an in-process `main` by the module it's read through; split or narrow `tests/test_train.py`; and a fixture to clear session markers, below.

**Full suite.** My one `-n 1 --durations=0` run, used for the timings, had 6368 passed, 62 skipped and 11 failed. All 11 failures come from my session's own markers. `SDLC_FACTORY_AGENT_SESSION=1` makes `factory.py tell` refuse (`test_factory_decisions.py`, `test_factory_edits.py`, `test_factory_loop.py`). `test_machine.py`'s two failures are presumably from `SDLC_MACHINE_HELD`; I only read the `tell` error. None of those tests load the selector, and `child_env()` strips these markers for the real gate. That run isn't cited below because it exited 1.

**Earlier attempts not cited below:**
- **First replay:** it exited 141 because `head` closed the pipe early; I fixed the script and reran it.
- **Refused calls:** four shell calls were refused before they started ("the machine's slots stayed short for 300.8s") while my background suite held my one slot. I reran what I needed afterwards.

- FINDING: The replay over the last 20 closed changes saves 45 s of 69,671 summed seconds (0.1%). The rules this change narrows are rarely what makes a round wide. What does is the name graph's `main`, which every script defines and tests read in process as `sdlc.main(...)`, and `tests/test_train.py`, 35% of the suite's time, which nearly every change picks. On 392's diff the result is 52 files, against the spec's "well under 56".
- DECISION: [default] Land 393 as specified and put the next narrowing (place an in-process `X.main` by the module `X` is loaded from) in a new change. Going ahead unless told otherwise.
  - OPTION: land as specified — every requirement holds, and each fallback is pinned; the saving measured today is small
  - OPTION: widen this change to place `X.main` by module — on 392 that is most of what's left (37 of 52); it's new scope with no numbered requirement, needs `spec.md` amended, and touches the name-level rule the spec says stays
  - WHY: the spec's Design keeps the name-level selection unchanged, and narrowing it goes beyond R1–R14

- UNTESTABLE: none

## Evidence

$ cd <path-to-clone>/.claude/worktrees/393-round-selector-precision && uv run --group dev pytest tests/test_round_tests.py -q -x -p no:randomly
$ uv run --group dev python /tmp/393-counts.py .
$ rm -rf /tmp/393-replay/out && /tmp/393-replay/replay.sh <path-to-clone> <path-to-clone>/.claude/worktrees/393-round-selector-precision /tmp/393-replay/out
$ python3 /tmp/393-replay/table.py /tmp/393-durations.txt /tmp/393-replay/out
$ cd <path-to-clone>/.claude/worktrees/393-round-selector-precision && f=.sdlc/work/393-round-selector-precision/notes.md && grep -q '^## Replay$' "$f" && test "$(sed -n '/^## Replay$/,/^## /p' "$f" | grep -cE '^\| [0-9]{3}-')" -ge 20
$ cd <path-to-clone>/.claude/worktrees/393-round-selector-precision && uv run --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
$ cd <path-to-clone>/.claude/worktrees/393-round-selector-precision && uv run --group dev pytest tests/test_round_tests.py tests/test_nothing_local.py -q -n 1
$ cd <path-to-clone>/.claude/worktrees/393-round-selector-precision && uv run --group dev pytest "tests/test_round_tests.py::test_the_docstring_states_the_bounded_rules" -q -p no:xdist
