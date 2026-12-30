# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c10e933a-74b1-46fd-8700-82a1e47e09f2
Task: review

### Call 1

Command:
    cd .sdlc/work/747-*/ && ls && cat intent.md && ls build; cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 1 0
Output:
    R16: `panel_reading()` reads the floor from `cfg`, so the case for a run whose light panel lacks
    the base branch's floor can't be reached and is gone; only putting it back could fail this.

    ```sh
    grep -cF 'REFUSED_UNFLOORED' plugins/factory/scripts/factory.py | grep -qx 0
    ```

    ## The README names the new records

    R17: the factory README's records table names the moved record and the finished mark, its state
    files the decisions lock, and the ledger writers' docstrings no longer say they write with no
    lock; only a revert of the docs could fail this.

    ```sh
    grep -qF 'runs/moved.<session>.md' plugins/factory/README.md
    grep -qF 'build/round-<N>.finished' plugins/factory/README.md
    grep -qF 'sdlc-factory-decisions.lock' plugins/factory/README.md
    grep -cF 'rewrites the ledger with no lock' plugins/factory/scripts/factory.py | grep -qx 0
    grep -cF 'rewrites `decisions.md` with no lock' plugins/factory/scripts/factory.py | grep -qx 0
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/747-*/ && git status --short | head; grep -cF REFUSED_UNFLOORED plugins/factory/scripts/factory.py; grep -cF 'runs/moved.<session>.md' plugins/factory/README.md; grep -cF 'build/round-<N>.finished' plugins/factory/README.md; grep -cF sdlc-factory-decisions.lock plugins/factory/README.md; grep -cF 'rewrites the ledger with no lock' plugins/factory/scripts/factory.py; grep -cF 'rewrites `decisions.md` with no lock' plugins/factory/scripts/factory.py; sed -n 1,200p .sdlc/work/747-*/spec.md | grep -n '^- \*\*R\|^R[0-9]' | head -40; git log --oneline -3; git diff --stat main... 2>/dev/null | tail -15
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/README.md
     M plugins/factory/prompts/common.md
     M plugins/factory/scripts/factory.py
     M tests/prompts/arbitrate-directed.txt
     M tests/prompts/arbitrate.txt
     M tests/prompts/mend-arbiter.txt
     M tests/prompts/mend-behaviour.txt
     M tests/prompts/mend-no-change.txt
     M tests/prompts/mend-no-verdict.txt
     M tests/prompts/mend-unrun.txt
    0
    1
    1
    1
    0
    0
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/747-*/ && git status --short | sed -n 10,40p; grep -n 'R[0-9]*[:.]' .sdlc/work/747-*/spec.md | head -40; git diff --stat | tail -3; grep -n "^def test.*\(lock\|moved\|finished\|stash\|archive\|join\)" tests/test_factory*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_docs.py:209:def test_ship_and_the_factory_join_by_the_same_rule(tmp_path, docs, files, touched, joins) -> None:
    tests/test_factory_docs.py:354:def test_the_build_skill_says_docs_joins_on_its_own() -> None:
    tests/test_factory_docs.py:409:def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
    tests/test_factory_edits.py:240:def test_tell_keeps_its_row_when_the_words_file_cannot_be_removed(tmp_path, capsys, monkeypatch):
    tests/test_factory_edits.py:511:def test_a_reviewer_that_stashes_stops_the_run(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_edits.py:553:def test_the_moved_record_names_who_ran_and_its_undo_puts_it_back(
    tests/test_factory_edits.py:599:def test_a_moved_record_is_a_stop_until_the_person_clears_it(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_loop.py:2096:def test_an_untestable_line_for_a_moved_requirement_stops_nothing(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2459:def test_the_ui_reviewers_join_an_answer_round_by_its_delta(
    tests/test_factory_loop.py:2577:def test_a_blocking_reraise_resumes_the_builder_with_the_answer(tmp_path, capsys, monkeypatch):
    tests/test_factory_loop.py:3332:def test_a_before_build_step_is_filed_once_as_a_blocking_line(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:3669:def test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins(
    tests/test_factory_loop.py:3718:def test_a_finished_mark_never_narrows_a_review(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_park.py:263:def test_verdicts_reads_only_files_and_its_clock(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_park.py:298:def test_a_stale_park_is_passed_over_and_removed(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_seed.py:2453:def test_a_worktree_with_notes_is_removed_by_a_plain_remove(tmp_path) -> None:
    tests/test_factory_stop.py:473:def test_busy_sweeps_session_records_and_requests_whose_lock_is_gone(tmp_path, held) -> None:
    tests/test_factory_sweep.py:79:def test_a_running_step_holds_its_busy_lock(tmp_path, claude, monkeypatch) -> None:
    tests/test_factory_sweep.py:104:def test_busy_lock_roundtrip(tmp_path) -> None:
    tests/test_factory_ui.py:49:def test_the_ui_reviewers_join_on_a_ui_path_at_either_depth(tmp_path, capsys) -> None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/747-*/ && sed -n 320,335p .sdlc/work/747-*/spec.md; grep -n "^def test" tests/test_factory_edits.py | sed -n 1,80p | grep -i "stash\|moved\|archive\|worktree\|concurr\|process\|git_cmd\|index"; export SDLC_CPUS=2; timeout 800 uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py tests/test_factory_decisions.py::test_a_held_decisions_lock_refuses_and_keeps_the_words "tests/test_factory_loop.py::test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins" tests/test_factory_loop.py::test_a_finished_mark_never_narrows_a_review 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
      change's stash would stop this run. It is recorded as a fact only (R2).

    ## Verification

    - `uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_decisions.py
      tests/test_factory_loop.py tests/test_factory_depth.py tests/test_prompts.py`: all pass,
      including the new tests named in R1–R16. Before the fix, commit the failing tests of R1, R10 and
      R12 first: each fails on the base branch's code.
    - `uv run --group dev pytest -q -m portable`: passes, with R4's test marked `portable`.
    - `factory.py accept <id>` runs `checks.md`'s sections *No unreachable floor case* and *The README
      names the new records*: each exits 0.
    - `./check.sh`: green.
    - The person's: in the next real factory run with parallel reviewers, check that no round stopped
    240:def test_tell_keeps_its_row_when_the_words_file_cannot_be_removed(tmp_path, capsys, monkeypatch):
    511:def test_a_reviewer_that_stashes_stops_the_run(tmp_path, capsys, monkeypatch) -> None:
    553:def test_the_moved_record_names_who_ran_and_its_undo_puts_it_back(
    599:def test_a_moved_record_is_a_stop_until_the_person_clears_it(tmp_path, capsys, monkeypatch) -> None:
    728:def test_a_git_command_in_the_old_code_s_folder_leaves_the_worktree_alone(tmp_path) -> None:
    .................................                                        [100%]
    33 passed in 6.32s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/747-*/ && export SDLC_CPUS=2; grep -ln "Popen\|subprocess" tests/test_factory_decisions.py tests/test_factory_edits.py; timeout 800 uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_depth.py tests/test_prompts.py tests/test_factory_decisions.py -n 2 2>&1 | tail -5; git status --short | grep -v '^ M\|work/'
Exit: 0
Output:
    tests/test_factory_decisions.py
    tests/test_factory_edits.py
    ........................................................................ [ 63%]
    ........................................................................ [ 79%]
    ........................................................................ [ 95%]
    ...................                                                      [100%]
    451 passed in 30.61s

