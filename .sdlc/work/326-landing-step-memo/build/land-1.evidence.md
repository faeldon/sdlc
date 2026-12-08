# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ed9bd86e-685a-4929-9eda-fbac30b4d947
Task: train-resolve

### Call 1

Command:
    git show e124290dd77d46570f9184f81900e919c33e9669 --stat && git show fcd99ebc01b42403115a43900c00b13241de285b --stat
Exit: 0
Output:
     .../326-landing-step-memo/reviews/round-1/test.md  |   27 +
     .../326-landing-step-memo/runs/approver.sessions   |    1 +
     .../326-landing-step-memo/runs/builder.sessions    |    1 +
     .sdlc/work/326-landing-step-memo/runs/costs.jsonl  |    8 +
     .sdlc/work/326-landing-step-memo/runs/held.md      |    6 +
     .sdlc/work/326-landing-step-memo/runs/land-step.md |    6 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../work/326-landing-step-memo/runs/spec-draft.md  |  117 +++
     .../326-landing-step-memo/runs/spec-questions.md   |   11 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/326-landing-step-memo/runs/step.md      |    6 +
     .sdlc/work/326-landing-step-memo/spec.md           |  117 +++
     plugins/factory/scripts/factory.py                 |   52 +-
     plugins/factory/scripts/landing.py                 |  101 +-
     tests/test_train.py                                |  257 +++++
     34 files changed, 2504 insertions(+), 52 deletions(-)

### Call 2

Command:
    grep -nE '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' plugins/factory/scripts/factory.py
Exit: 0
Output:
    5671:<<<<<<< HEAD
    5679:=======
    5688:>>>>>>> 31b140d9 (Each landing step asks git each fact once)

### Call 3

Command:
    git show fcd99ebc01b42403115a43900c00b13241de285b -- plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    +    done = _git_run(root, ["rebase", "--continue"], env=env)
         if named is not None:
             named[1].pop("conflict", None)
             named[1].pop("replayed", None)
    @@ -4092,7 +4118,14 @@ def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
         change, a mendable problem beside one of those, or one still there after its mend and its
         reask, which names `/sdlc:ship`.
         It writes nothing but with `record`, which the land skill passes: then a `stop` is written to
    -    `runs/land-step.md` with its problems, for the board."""
    +    `runs/land-step.md` with its problems, for the board. git's answers are kept for this call
    +    alone (`factory.git_memo()`, 326)."""
    +    with factory.git_memo():
    +        return _land_verdicts_step(root, ident, record)
    +
    +
    +def _land_verdicts_step(root: Path, ident: str, record: bool) -> int:
    +    """`cmd_land_verdicts()`'s body, under the memo it opens."""
         cfg, _ = factory.load_config(root)
         folder, refusal = factory.find_change(root, ident)
         if refusal:

### Call 4

Command:
    git log --oneline -8 HEAD && git log -8 --format='%h %s' HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    24172628 A host's cases scope and runner run from the base branch's own tree
    10083026 Close 323-checks-rerun-docs
    482ce153 Who runs a host's command and who reruns a change's checks, said truly everywhere
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen
    0404297f Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    c098e006 Close 321-fast-round-gate
    482ce153 Who runs a host's command and who reruns a change's checks, said truly everywhere
    7a7fcc71 A build round's gate runs only what the round's diff can affect
    e7ff3ab0 Only a landing's accept that stopped the person counts as a stop, and a rerun after a refused commit runs unpassed checks
    db51e3c0 The evidence check stops no change for a command that did run
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    5dac8ed9 A symlinked checkout path is marked by its leading part, a park's notes drop control characters, and a tampered note stays unvouched
    cffb48cd The gate queue's leftovers: a real POSIX unlock, its grace tested, and memory read by every waiter
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready

### Call 5

Command:
    git show fcd99ebc01b42403115a43900c00b13241de285b:.sdlc/work/326-landing-step-memo/spec.md
Exit: 0
Output:
      - Every caller passes literal keywords, so the AST checks still see every call.
    - **Never name `main` in a git call** (`test_no_git_call_names_main_itself`). The runner takes the args it's given and names no branch.
    - **`[review] sensitive`.** `landing.py` is a sensitive path, so ship's fresh review runs. No contract needs to change.

    ## Alternatives rejected

    - **Route the writes through `_git_call()`** (the intent's first open question, second option). `_git_call()` returns `(code, stdout)` and keys answers by `(root, kind, args)`. The landing's writes need `input=` (the commit), `env=` (the re
    - **A bare `factory._git_forget()` beside each direct call** (the nit's first option). It fixes today's six calls, but the next direct write someone adds reads stale with nothing to catch it. One runner plus R2's AST test makes it a rule th
    - **One memo across the train loop** (`train --run`). Its steps are subprocesses, and a memo can't cross processes. A loop-wide memo in the parent would also outlive steps that move refs.
    - **A cache on disk shared between processes.** It would outlive the call, which is the contract 310 set, and goes stale as other worktrees land.
    - **Opening the memo in the `cli_*` wrappers.** `drive_train()`, the autopilot tests and `_run_loop()`'s children reach the `cmd_*` functions, and the call that should own the memo is the `cmd_*` function.
    - **A memo for a build round's gate, `resolve --onto` and `accept` too.** The intent names four steps. Each of these is a harmless addition that a later change can weigh with its own count.
    - **Routing `factory.py`'s and `autopilot.py`'s direct git reads through a runner.** They are reads, they never move a ref, and the nit names `landing.py` alone.

    ## Verification

    - `uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"` runs R1–R6's tests and 310's memo tests, all passing.
    - `uv run --group dev pytest -q -m portable tests/test_train.py` includes R1's test, passing. That is CI's Windows job's share.
    - `./check.sh` is green: ruff, format, the full suite, `claude plugin validate --strict`. Every existing test in `tests/test_train.py`, `tests/test_factory*.py` and `tests/test_autopilot.py` passes as it stood before the change. The diff ed
    - Healthy output for R6: the test passes with its count well under the count with the memo stood out. `notes.md` and the `STEP_GIT_BOUND` comment give both counts. No check here only a person runs: the change touches no skill and runs no ca

### Call 6

Command:
    git show 482ce153 -- plugins/factory/scripts/factory.py tests
Exit: 0
Output:
    @@ -5663,12 +5663,13 @@ def _run_check(
         root: Path, command: str, capture: bool, jobs: int, extra: dict[str, str] | None = None
     ) -> subprocess.CompletedProcess:
         """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with the share of
    -    `jobs` in `SDLC_CPUS`: the one place this script runs a host's command, for `gate` (`capture`,
    -    its output into the record) and `check` (its output straight through to the caller); and
    -    `[commands] build` the same way for `gate --land --build`, once at a landing train's tip, and
    -    `[commands] round_check` for a build round's `gate` (321). Its environment is
    -    `child_env(jobs)`, with `extra` over it: a round check's `ROUND_ENV`, given by `gate` alone.
    -    Raises what `subprocess.run` raises."""
    +    `jobs` in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    +    (`capture`, its output into the record) and `check` (its output straight through to the
    +    caller); and `[commands] build` the same way for `gate --land --build`, once at a landing
    +    train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    +    commands are `open-seed`'s worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and
    +    `[ui] shoot`. A check's environment is `child_env(jobs)`, with `extra` over it: a round check's
    +    `ROUND_ENV`, given by `gate` alone. Raises what `subprocess.run` raises."""
         if capture:
             return subprocess.run(
                 _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",

### Call 7

Command:
    git grep -n "_run_check\|one place this script\|one function that runs" -- plugins tests/test_modules.py tests/test_skills.py tests/test_windows.py tests/test_defaults.py tests/test_train.py
Exit: 0
Output:
    plugins/factory/README.md:961:through one function (`_run_check()`), the only places it runs a host's command (but for
    plugins/factory/scripts/factory.py:570:    by `_git_call()` before a write, `_sdlc()`, `_run_check()` before a host's command,
    plugins/factory/scripts/factory.py:5659:    `_run_check()` sets, for a round check (321 R5)."""
    plugins/factory/scripts/factory.py:5667:def _run_check(
    plugins/factory/scripts/factory.py:5672:    `jobs` in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    plugins/factory/scripts/factory.py:5680:    `jobs` in `SDLC_CPUS`: the one place this script runs a host's command, for `gate` (`capture`,
    plugins/factory/scripts/factory.py:5767:                done = _run_check(root, command, catch, cfg["gate_jobs"])
    plugins/factory/scripts/factory.py:5851:                done = _run_check(root, command, True, cfg["gate_jobs"], extra)
    plugins/factory/scripts/factory.py:9885:    command, after build's yes alone, kept apart from `_run_check()`, whose slots, CPU share and
    plugins/factory/scripts/landing.py:14:included, the one place the factory runs `claude`), `gate` and `check` (`_run_check()`, the one
    tests/test_modules.py:810:SHARED_CHILDREN = {"_run_check", "_claude"}
    tests/test_train.py:4353:    """326 R4: `_run_check()` empties an open memo before the host's command runs, which may move
    tests/test_train.py:4360:        assert factory._run_check(root, "true", True, 1).returncode == 0
    tests/test_train.py:4373:    real_slot, real_check = factory.gate_slot, factory._run_check
    tests/test_train.py:4389:    monkeypatch.setattr(factory, "_run_check", check)

### Call 8

Command:
    ! grep -nE '^(<<<<<<<|=======$|>>>>>>>)' plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 10

Command:
    uv run --group dev pytest -q -n auto tests/test_train.py -k "memo or git or step" tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ......................................                                   [100%]
    38 passed in 25.22s

### Call 11

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 59%]
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    363 passed in 2.73s

