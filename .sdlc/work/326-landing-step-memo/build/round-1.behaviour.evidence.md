# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c5a25ae1-39e1-4f2c-80fd-1fd141f50929
Task: review

### Call 1

Command:
    cd .sdlc/work/326-landing-step-memo && ls -R . && git -C ../../.. log --oneline -5 && git status --short
Exit: 0
Output:
    costs.jsonl
    held.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen
    0404297f Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    c098e006 Close 321-fast-round-gate
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/scripts/landing.py
     M ../../../tests/test_train.py
    ?? ./

### Call 2

Command:
    git diff HEAD -- ../../../plugins ../../../tests; git diff main...HEAD --stat; ls checks.md decisions.md 2>&1
Exit: 1
Output:
    +        real = getattr(owner, name)
    +
    +        def step(*args, **kwargs):
    +            start = len(calls)
    +            try:
    +                return real(*args, **kwargs)
    +            finally:
    +                counted.append(len(calls) - start)
    +
    +        monkeypatch.setattr(owner, name, step)
    +
    +    wrap(factory.landing, "cmd_land")
    +    wrap(factory.landing, "cmd_land_close")
    +    wrap(factory, "cmd_gate")
    +    readings = drive_train(factory, root, capsys, strict=True)
    +    assert readings[-1]["next"] == "done", readings[-1]
    +    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    +
    +
     # -----------------------------------------------------

### Call 3

Command:
    git diff HEAD -- ../../../plugins/factory/scripts/landing.py; cat notes.md
Exit: 0
Output:
    # Notes

    ## Git calls of a driven train's steps

    The git processes `land`, `gate --land` and `land --close` start in process over a train of
    three (`_three(tmp_path, check="true")`) driven strict to `done`, seven steps in all, counted by
    `test_a_driven_trains_steps_read_git_within_their_bound` (R6):

    - with `factory.git_memo` stood out by `contextlib.nullcontext`: 395
    - with the step memos: 149

    `STEP_GIT_BOUND` is 175. The "before" figure stands the memo out everywhere, `load_config()`'s
    own included, so it is a little above what the steps started before this change. The git calls of
    `sdlc.py ship` and `close`, which run as subprocesses, are not counted either way.

    ## Beyond the nit's list

    `_relanded_by_person()`'s and `_say_fixed()`'s `commit --amend` go through `_git_run()` too: R2
    holds every direct git call in `landing.py` to it, though the nit named only the four kinds of
    write.

### Call 4

Command:
    git diff HEAD -- ../../../plugins/factory/scripts/factory.py | tail -60
Exit: 0
Output:
    +def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    +    """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
    +    add the attempt to `build/round-<N>.gate.md`; with `land`, on the change as a landing rebased
    +    it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
    +    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    +    first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
    +    `check`'s place when the base branch names both (`_round_command()`, 321), its attempt marked
    +    `Scope: round`, and the output names the `scope` (and `why`, when the round fell back to
    +    `check`). PASS only on exit 0, within `GATE_TIMEOUT`, with
    +    the tree as it found it. Writes only that file, its copy of the output holding no path of
    +    this machine's (`_placeholders()`): the record is committed with the change. With `land`,
    +    git's answers are kept for this call alone (`git_memo()`, 326)."""
    +    with git_memo() if land else nullcontext():
    +        return _gate_step(root, ident, land, build)
    +
    +
     @command(
         "gate",
         "run the base branch's gate on the newest build",

### Call 5

Command:
    uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"
Exit: 5
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `<path-to-clone>/.claude/worktrees/326-landing-step-memo/.venv` and will be ignor
    bringing up nodes...
    bringing up nodes...


    no tests ran in 18.47s

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/326-landing-step-memo && uv run --group dev pytest tests/test_train.py -q -n auto -k "memo or git or step"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 26.49s

### Call 7

Command:
    uv run --group dev pytest tests/test_train.py::test_a_landing_gate_keeps_nothing_across_its_slot_wait tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound -v
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.12, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/326-landing-step-memo/.venv/bin/python
    cachedir: .pytest_cache
    rootdir: <path-to-clone>/.claude/worktrees/326-landing-step-memo
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 3 items

    tests/test_train.py::test_a_landing_gate_keeps_nothing_across_its_slot_wait PASSED [ 33%]
    tests/test_train.py::test_the_step_memos_change_no_step PASSED           [ 66%]
    tests/test_train.py::test_a_driven_trains_steps_read_git_within_their_bound PASSED [100%]

    ============================== 3 passed in 32.62s ==============================

### Call 8

Command:
    uv run --group dev pytest -q -m portable tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..................s..................................................... [ 56%]
    ........................................................                 [100%]
    127 passed, 1 skipped, 136 deselected in 4.04s

### Call 9

Command:
    grep -nE "^def test_.*(run|close|eject|bisect)" tests/test_train.py | head -50
Exit: 0
Output:
    2586:def test_train_run_stops_at_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    2622:def test_train_run_stops_at_a_refused_push(tmp_path, capsys, monkeypatch) -> None:
    2642:def test_train_run_stops_when_nothing_moves(tmp_path, capsys, monkeypatch) -> None:
    2662:def test_train_run_ejects_a_gate_fault_and_lands_the_rest(tmp_path, capsys, monkeypatch) -> None:
    2687:def test_a_second_train_run_refuses_while_one_runs(tmp_path, capsys, monkeypatch) -> None:
    2723:def test_train_run_cancels_between_steps(tmp_path, capsys, monkeypatch) -> None:
    2751:def test_train_run_makes_the_stored_fix_once(tmp_path, capsys, monkeypatch) -> None:
    2986:def test_train_run_starts_a_rounds_reviewers_together(tmp_path, capsys, monkeypatch) -> None:
    3013:def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
    3119:def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
    3133:def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
    3156:def test_an_ejection_is_recorded_and_amended_in(tmp_path, capsys) -> None:
    3234:def test_an_ejection_that_cant_be_recorded_still_ejects(tmp_path, capsys) -> None:
    3473:def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    3507:def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    3626:def test_the_loop_rechecks_before_it_runs_accept(tmp_path, capsys) -> None:
    3740:def test_gate_build_runs_the_bases_build_and_records_it(tmp_path, capsys) -> None:
    3802:def test_a_train_of_one_runs_the_build_before_it_lands(tmp_path, capsys, monkeypatch) -> None:
    3838:def test_no_build_runs_unless_a_change_calls_for_it(tmp_path, capsys, monkeypatch, build, when):
    3854:def test_a_build_rounds_gate_never_runs_the_build(tmp_path, capsys) -> None:

### Call 10

Command:
    uv run --group dev pytest -q -n auto tests/test_train.py::test_a_train_of_three_lands_as_three_closes tests/test_train.py::test_a_red_tip_ejects_the_change_at_fault tests/test_train.py::test_train_run_records_each_step tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest tests/test_train.py::test_train_run_skips_the_resolver_on_a_replay tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack tests/test_train.py::test_a_train_run_killed_at_its_gate_resumes tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 10.78s

### Call 11

Command:
    git diff HEAD --numstat -- tests; git status --short
Exit: 0
Output:
    257	0	tests/test_train.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/326-landing-step-memo/

### Call 12

Command:
    uv run --group dev pytest -m portable tests/test_train.py -k test_the_landings_git_writes_empty_the_memo -v
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.12, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/326-landing-step-memo/.venv/bin/python
    cachedir: .pytest_cache
    rootdir: <path-to-clone>/.claude/worktrees/326-landing-step-memo
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 264 items / 263 deselected / 1 selected

    tests/test_train.py::test_the_landings_git_writes_empty_the_memo PASSED  [100%]

    ====================== 1 passed, 263 deselected in 0.34s =======================

