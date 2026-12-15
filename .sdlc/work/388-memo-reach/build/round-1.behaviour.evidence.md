# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 16caf0d8-a9bd-443c-a643-1c4d60c3ed9c
Task: review

### Call 1

Command:
    cd .sdlc/work/388-memo-reach && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
    **The thread rule.**
    - `git_memo()` checks `threading.current_thread() is threading.main_thread()`. On any other thread it yields without touching `_GIT_MEMO`.
    - `_git_call()` decides whether a read is `keep`-class only on the main thread. Elsewhere it runs git every time, but still empties the memo before a `write`.
    - This makes 385 R4's "steps run on threads that would share one dict" hold by construction, for the new per-command memo and for `load_config()`'s existing one alike. Autopilot's workers reach `load_config()` and `_base_factory()` directly

    **Edge cases.**
    - A command called inside the loops' `git_memo_off()` opens a memo that ends with its call (R3). In production the loops' steps are subprocesses anyway.
    - A test that stands in `factory._git` (`tests/test_prompts.py`) never reaches the `show` cache's real git. The cache is keyed on a common dir under that test's `tmp_path`, so its stand-in answers can't leak into another test.

    ## Contracts touched

    - **Modules loaded by path** (AGENTS.md *Architecture*): shared reads are called as `factory.<name>` through a live binding, so a test's stand-in reaches them. The decorator looks up `git_memo` in `factory`'s globals at each call. The loade
    - **`factory.py` never imports `sdlc.py`**: untouched. `sdlc.py` is not edited.
    - **`[review] sensitive`**: `landing.py` and `autopilot.py` are sensitive, and the binding wraps their commands, so the change gets the deep review. Their source is barely edited: at most the redundant memo blocks and docstrings.
    - **385 R1–R4, the memo's emptying rules**: unchanged. Every `_git_forget()` call site stays, and `test_every_child_process_empties_the_memo` and `test_a_lock_or_a_wait_empties_the_memo` still hold them. Wherever the memo now opens, those r
    - **The scripts run on Windows** (`tests/test_windows.py`): no new subprocess, no platform module, and `threading` is portable. The new tests are marked `portable` except R4's gate half and R9, which use `uv` the way their neighbours do.
    - **No policy invariant needs to change.**

    ## Alternatives rejected

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/388-memo-reach && cat .sdlc/work/388-memo-reach/checks.md; head -40 .sdlc/work/388-memo-reach/build/round-1.gate.md; cat .sdlc/work/388-memo-reach/notes.md | head -60
Exit: 0
Output:
    R9's figures, each taken by running the bound's own test with the bound set to 0 so its
    assertion prints the count (`uv run --group dev pytest -q tests/test_train.py -k
    "test_a_driven_train_of_two_starts_few_git_processes or
    test_a_driven_trains_steps_read_git_within_their_bound"`), on this worktree before any code
    change and again after it, 2026-12-15:

    | Count | Before 388 | With 388 | Bound |
    | --- | --- | --- | --- |
    | Git processes a driven train of two starts (`TRAIN_GIT_BOUND`) | 527 | 508 | 588 → 559 |
    | Git calls the steps of a driven train of three start (`STEP_GIT_BOUND`) | 146 | 142 | 175 → 156 |

    Each bound is the figure with 388 plus 10%. The train's fall is modest: the driver already ran
    every landing step under its own memo (326), the plain reading under one (310) and every
    in-process step through `main()`'s (385), so what is left to save there is the few direct calls
    that opened none and `_base_factory()`'s repeated `show` across steps.

    The suite-wide re-profile (231,968 git processes, 14,498 `rev-parse --verify` for `_base()`,
    8,898 `show …:.sdlc/factory.toml` for `_base_factory()` before) is the person's, in the spec's
    Verification; its figures go here when taken.

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_git_reads.py tests/test_train.py -k "memo or base_factory or worker_thread or driven" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................                                                  [100%]
    23 passed in 29.78s

