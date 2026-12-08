# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 707521ab-e66a-44d9-9afc-4dfc805236d9
Task: land-review

### Call 1

Command:
    ls .sdlc/work/326-landing-step-memo .sdlc/work/326-landing-step-memo/build .sdlc/work/326-landing-step-memo/reviews .sdlc/work/326-landing-step-memo/reviews/*; git log --oneline 2417262856187d400d6369d05d9717ef4beefc17..HEAD; git diff --stat 2417262856187d400d6369d05d9717ef4beefc17...HEAD
Exit: 0
Output:
     .sdlc/work/326-landing-step-memo/runs/held.md      |    6 +
     .../326-landing-step-memo/runs/land-resolution     |    2 +
     .../work/326-landing-step-memo/runs/land-resolved  |    2 +
     .sdlc/work/326-landing-step-memo/runs/land-step.md |    6 +
     .../326-landing-step-memo/runs/land-times.jsonl    |    3 +
     .../326-landing-step-memo/runs/resolver.sessions   |    1 +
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
     40 files changed, 2758 insertions(+), 52 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/326-landing-step-memo/.sdlc/work/326-landing-step-memo && cat intent.md spec.md; cat build/land-1.md build/land-1.gate.md; cat reviews/round-1/behaviour.md; ls checks.md decisions.md 2>&1
Exit: 1
Output:
    ## Notes

    - **`checks.md`:** the change has none, so there were no acceptance checks to read. It has no `decisions.md` either.
    - **Spec's Verification filter:** `-k "memo or git or step"` does not select `test_a_landing_gate_keeps_nothing_across_its_slot_wait`, one of R4's two tests, although the spec says the command runs R1–R6's tests. I ran that test by name and
    - **Git counts:** `notes.md` and the constant's comment give 395 without the memos and 149 with them, against a bound of 175. I confirmed the bound holds but did not re-measure either figure.
    - **Existing tests:** the diff to `tests/test_train.py` is 257 lines added and none removed.
    - **Suite:** I did not rerun it. The round's gate record, `build/round-1.gate.md`, is a PASS with `Scope: round`.
    - **First test run:** my first `-k` run started from the change folder and collected no tests. I reran it from the worktree root, and that run is the one cited.

    ## Evidence

    $ cd <path-to-clone>/.claude/worktrees/326-landing-step-memo && uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"
    $ uv run --group dev pytest tests/test_train.py::test_a_landing_gate_keeps_nothing_across_its_slot_wait tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound -v
    $ uv run --group dev pytest -q -m portable tests/test_train.py
    $ uv run --group dev pytest -m portable tests/test_train.py -k test_the_landings_git_writes_empty_the_memo -v
    $ uv run --group dev pytest -q -n auto tests/test_train.py::test_a_train_of_three_lands_as_three_closes tests/test_train.py::test_a_red_tip_ejects_the_change_at_fault tests/test_train.py::test_train_run_records_each_step tests/test_train.py
    $ git diff HEAD --numstat -- tests; git status --short
    ls: checks.md: No such file or directory
    ls: decisions.md: No such file or directory

### Call 3

Command:
    git diff 2417262856187d400d6369d05d9717ef4beefc17...HEAD -- plugins tests
Exit: 0
Output:
     _GIT_MEMO: dict | None = None
     # The git verbs whose answer depends on refs and objects alone, which a reading keeps
     # (`_git_class()`); and those that read the working tree or the index, which it never keeps.
    @@ -523,9 +524,11 @@ _GIT_PASSED = frozenset({"status", "ls-files"})
     @contextmanager
     def git_memo():
         """A memo of git's answers for one question's span (310): opened by `landing.cmd_train()`'s
    -    plain reading and by one `load_config()` call, emptied on its way out, an exception included,
    -    so nothing outlives the call that opened it. Opened again inside one already open, it is the
    -    same memo."""
    +    plain reading, by one `load_config()` call, and by each landing step for its own call (326):
    +    `landing.cmd_land()`, `cmd_gate()` with `land`, `landing.cmd_land_verdicts()` and
    +    `landing.cmd_land_close()`. Emptied on its way out, an exception included, so nothing
    +    outlives the call that opened it. Opened again inside one already open, it is the same
    +    memo."""
         global _GIT_MEMO
         if _GIT_MEMO is not None:
             yield
    ...
    </persisted-output>

### Call 4

Command:
    uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 50.81s

### Call 5

Command:
    uv run --group dev pytest tests/test_train.py::test_a_landing_gate_keeps_nothing_across_its_slot_wait tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call -v
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.12, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/326-landing-step-memo/.venv/bin/python
    cachedir: .pytest_cache
    rootdir: <path-to-clone>/.claude/worktrees/326-landing-step-memo
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 4 items

    tests/test_train.py::test_a_landing_gate_keeps_nothing_across_its_slot_wait PASSED [ 25%]
    tests/test_train.py::test_the_step_memos_change_no_step PASSED           [ 50%]
    tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound PASSED [ 75%]
    tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call PASSED [100%]

    ============================== 4 passed in 54.19s ==============================

### Call 6

Command:
    uv run --group dev pytest -q -m portable tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..................s..................................................... [ 56%]
    ........................................................                 [100%]
    127 passed, 1 skipped, 136 deselected in 4.30s

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_train.py::test_a_train_of_three_lands_as_three_closes tests/test_train.py::test_a_red_tip_ejects_the_change_at_fault tests/test_train.py::test_train_run_records_each_step tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_train_run_skips_the_resolver_on_a_replay tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 12.48s

### Call 8

Command:
    git diff 2417262856187d400d6369d05d9717ef4beefc17...HEAD --numstat -- tests plugins
Exit: 0
Output:
    34	18	plugins/factory/scripts/factory.py
    67	34	plugins/factory/scripts/landing.py
    257	0	tests/test_train.py

### Call 9

Command:
    grep -n -A14 "^def _run_check" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5667:def _run_check(
    5668-    root: Path, command: str, capture: bool, jobs: int, extra: dict[str, str] | None = None
    5669-) -> subprocess.CompletedProcess:
    5670-    """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with the share of
    5671-    `jobs` in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    5672-    (`capture`, its output into the record) and `check` (its output straight through to the
    5673-    caller); and `[commands] build` the same way for `gate --land --build`, once at a landing
    5674-    train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    5675-    commands are `open-seed`'s worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and
    5676-    `[ui] shoot`. A check's environment is `child_env(jobs)`, with `extra` over it: a round check's
    5677-    `ROUND_ENV`, given by `gate` alone. An open memo is emptied first: the host's command, or a
    5678-    git hook it fires, may move a ref (326). Raises what `subprocess.run` raises."""
    5679-    _git_forget()
    5680-    if capture:
    5681-        return subprocess.run(

### Call 10

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/326-landing-step-memo/runs/costs.jsonl
     M .sdlc/work/326-landing-step-memo/runs/land-step.md
     M .sdlc/work/326-landing-step-memo/runs/land-times.jsonl
     M .sdlc/work/326-landing-step-memo/runs/reviewer-behaviour.sessions
     M .sdlc/work/326-landing-step-memo/runs/reviewer-code.sessions
     M .sdlc/work/326-landing-step-memo/runs/reviewer-docs.sessions
     M .sdlc/work/326-landing-step-memo/runs/reviewer-security.sessions
     M .sdlc/work/326-landing-step-memo/runs/reviewer-test.sessions
    ?? .sdlc/work/326-landing-step-memo/build/land-1.gate.md
    ?? .sdlc/work/326-landing-step-memo/reviews/land-1/

