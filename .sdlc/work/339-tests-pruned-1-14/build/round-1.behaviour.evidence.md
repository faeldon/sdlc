# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e8100bd5-a791-426f-a69f-ce22fad38ad2
Task: review

### Call 1

Command:
    ls .sdlc/work/339-tests-pruned-1-14 .sdlc/work/339-tests-pruned-1-14/build; cat .sdlc/work/339-tests-pruned-1-14/intent.md; git log --oneline -3; git diff --stat HEAD~1 | tail -15
Exit: 0
Output:
    - ~~What line should a slow test sit under: 310's 30 s, the old 15 s, or a share of the suite?~~ Resolved: 10 s, run alone and serially (spec R1).
    - ~~336 (the round selector) and the hold module seed (2026-12-11-10) also touch `tests/test_round_tests.py` and `tests/test_factory.py`: should this change wait for them, or leave `test_factory.py` to the hold module's split?~~ Resolved: n
    - ~~Is `test_the_architecture_block_stays_small_however_large_the_repo` slow because it builds a large repo it needn't, or because `retro`'s architecture read is slow, which is code, not test?~~ Resolved: the test is the likelier cause; it
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named
     .sdlc/work/inbox.md          | 20 ++++++++++++++++++
     tests/factory_helpers.py     | 14 ++++++++-----
     tests/test_archive.py        | 48 +++++++++++++++++++++++-------------------
     tests/test_base_ci.py        |  9 +++++---
     tests/test_board_browser.py  |  9 +++++---
     tests/test_factory_depth.py  | 33 ++++++++++++++++++-----------
     tests/test_factory_seed.py   |  7 +++++--
     tests/test_findings.py       |  6 ++++--
     tests/test_records_ledger.py |  7 +++++--
     tests/test_retro.py          |  8 +++++--
     tests/test_train.py          | 50 ++++++++++++++++++++++++--------------------
     tests/test_work_folder.py    | 38 ++++++++++++++-------------------
     12 files changed, 151 insertions(+), 98 deletions(-)

### Call 2

Command:
    cd .sdlc/work/339-tests-pruned-1-14; cat spec.md | head -120; cat checks.md; cat build/round-1.gate.md | head -30; cat build/round-1.directed.md; cat build/round-1.files | head -30
Exit: 0
Output:
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    DIRECTED: R1
    acbfeaed2251ffb53bd85a5294b5d6e8117f634557973a9458a068cff8941f76  tests/factory_helpers.py
    6b68f84bf28e6dd8ab75decc19066709ab5c512c2d532a66147a6c8b207ff5b2  tests/test_archive.py
    a6b0dbda91782679cd1edb078fd7059cb7e71482c12f44f2ea8c92e449a34cba  tests/test_base_ci.py
    74b68e1b330124e621d99eb99256ded7c61d05fd8d4e6df39bfd59228f6f1d43  tests/test_board_browser.py
    e7e955927f330bdcda92b10b4268e28355f45e87e4dd45ebf4657f93cc7092db  tests/test_factory_depth.py
    c2eb77d5533f55ea2ba3b53fd53ed30f7db484e714328dcbce4c0e5361b6b269  tests/test_factory_seed.py
    768f00bc1087b857709e0d7d42a11e355954ca7bcf190a2a07e0628ce4251968  tests/test_findings.py
    e6f658c65589f23803cb0930e80d5d6eb1ba8083baec3976629a34325662d2ad  tests/test_records_ledger.py
    423b9af2bc36a0739fb2362a3d59c0332e0f68c0eb399bbe08cd13b97d643c2a  tests/test_retro.py
    6cc5bee6e01fcbc67e98226bf7253c0bcecf586db9abeaad691ebb2090f3de3b  tests/test_train.py
    34cb518b3dc05c123c4d28045cd9c83f907f5dcdeae1f2135f7f2f1b24cc6003  tests/test_work_folder.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14 && S=$(mktemp -d) && uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 --junitxml="$S/six.xml" tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | tail -20
Exit: 0
Output:
    ......                                                                   [100%]
    ============================== slowest durations ===============================
    10.70s call     tests/test_train.py::test_the_step_memos_change_no_step
    7.19s call     tests/test_train.py::test_train_run_cancels_between_steps
    5.48s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    5.04s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    2.65s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    2.47s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call

    (12 durations < 0.005s hidden.  Use -vv to show these durations.)
    6 passed in 33.75s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14 && git diff --name-only "$(git merge-base HEAD main)"; grep -n "Over the line" -A12 .sdlc/work/339-tests-pruned-1-14/notes.md | head -40
Exit: 0
Output:
    tests/test_factory_depth.py
    tests/test_factory_seed.py
    tests/test_findings.py
    tests/test_records_ledger.py
    tests/test_retro.py
    tests/test_train.py
    tests/test_work_folder.py
    28:## Over the line
    29-
    30-- `tests/test_train.py::test_the_step_memos_change_no_step`: 11.6 s alone (22.5 s at base; 65 s
    31-  under a load of ~40). Its claim (326 R5) is that a train driven with `git_memo` and without it
    32-  prints the same steps, so it drives two whole trains; two changes is the fewest that still
    33-  stacks, gates a red tip, bisects and ejects (one change has no bisect). The rest is the code's
    34-  own cost per step, which this change may not touch. Left out of *The six run under the line*.
    35-
    36-## Pruned
    37-
    38-No test is deleted or merged away: every test the nine files held still runs under its name.
    39-Two are rewritten in place, one helper call reused; the rest of each file's edit brings its
    40-docstrings up to date with the code. The mergers the reading found are listed as kept, with

### Call 5

Command:
    grep -n '^### ' .sdlc/work/339-tests-pruned-1-14/notes.md; grep -c '(portable)' .sdlc/work/339-tests-pruned-1-14/notes.md; git diff "$(git merge-base HEAD main)" -- tests | grep -E '^-\s*def test_' | head
Exit: 0
Output:
    44:### tests/test_findings.py
    57:### tests/test_factory_seed.py
    68:### tests/test_factory_depth.py
    81:### tests/test_board_browser.py
    91:### tests/factory_helpers.py
    102:### tests/test_archive.py
    123:### tests/test_records_ledger.py
    133:### tests/test_factory.py
    139:### tests/test_base_ci.py
    148:### tests/test_work_folder.py
    0
    -def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path, layout: str) -> None:

### Call 6

Command:
    git diff "$(git merge-base HEAD main)" -- tests/test_work_folder.py | head -60; grep -n "the_factory_finds_the_folder" -r tests .sdlc/work/339-tests-pruned-1-14/notes.md | head
Exit: 0
Output:
    @@ -153,14 +151,10 @@ def test_metrics_reads_a_change_s_own_files_under_either_folder(rel: str) -> Non
         assert metrics.artifact(absolute, "001-reopen-drafts") == "spec"


    -@pytest.mark.parametrize("layout", ["new", "old", "both"])
    -def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path, layout: str) -> None:
    -    root = _repo(tmp_path)
    -    if layout in ("old", "both"):
    -        _write(root, "work/inbox.md")
    -    if layout in ("new", "both"):
    -        _write(root, ".sdlc/work/inbox.md")
    -    assert factory.work_rel(root) == sdlc.work_rel(root)
    +def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path) -> None:
    +    """The factory's copy of `work_rel()`, kept since it never imports `sdlc.py`, says the same
    +    folder. Both are constants, so no layout on disk changes either."""
    +    assert factory.work_rel(tmp_path) == sdlc.work_rel(tmp_path) == ".sdlc/work"


    tests/test_work_folder.py:154:def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path) -> None:
    .sdlc/work/339-tests-pruned-1-14/notes.md:157:- `test_the_factory_finds_the_folder_sdlc_finds`: rewritten without its `layout` parametrize,

## Run 2

Session: 5e412483-76f4-4c53-a5d2-f1c735659779
Task: mend
Replaced: af143283ea6f1910

### Call 1

Command:
    ls .sdlc/work/339-tests-pruned-1-14 .sdlc/work/339-tests-pruned-1-14/build
Exit: 0
Output:
    .sdlc/work/339-tests-pruned-1-14:
    build
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/339-tests-pruned-1-14/build:
    round-1.behaviour.evidence.md
    round-1.directed.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    S=$(mktemp -d) && uv run --quiet --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 --junitxml="$S/six.xml" tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_the_step_memos_change_no_step
Exit: 0
Output:
    ......                                                                   [100%]
    ============================== slowest durations ===============================
    10.60s call     tests/test_train.py::test_the_step_memos_change_no_step
    7.03s call     tests/test_train.py::test_train_run_cancels_between_steps
    5.46s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    5.00s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    2.61s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    2.47s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call

    (12 durations < 0.005s hidden.  Use -vv to show these durations.)
    6 passed in 37.89s

### Call 3

Command:
    git diff --name-only "$(git merge-base HEAD main)"
Exit: 0
Output:
    tests/factory_helpers.py
    tests/test_archive.py
    tests/test_base_ci.py
    tests/test_board_browser.py
    tests/test_factory_depth.py
    tests/test_factory_seed.py
    tests/test_findings.py
    tests/test_records_ledger.py
    tests/test_retro.py
    tests/test_train.py
    tests/test_work_folder.py

### Call 4

Command:
    git diff "$(git merge-base HEAD main)" -- tests/test_work_folder.py
Exit: 0
Output:
    -        _write(root, "work/inbox.md")
    -    if layout in ("new", "both"):
    -        _write(root, ".sdlc/work/inbox.md")
    -    assert factory.work_rel(root) == sdlc.work_rel(root)
    +def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path) -> None:
    +    """The factory's copy of `work_rel()`, kept since it never imports `sdlc.py`, says the same
    +    folder. Both are constants, so no layout on disk changes either."""
    +    assert factory.work_rel(tmp_path) == sdlc.work_rel(tmp_path) == ".sdlc/work"


     # R7. Register ids never repeat across the move.
    @@ -193,7 +187,7 @@ TEXTS = sorted(
         }
     )
     # A line about the move names the old folder on purpose.
    -MOVE = re.compile(r"old `?work/|`work/` to `\.sdlc/work/`|move-work|Move work|before 1\.4\.0")
    +MOVE = re.compile(r"old `?work/|`work/` to `\.sdlc/work/`|Move work|before 1\.4\.0")


     @pytest.mark.parametrize("path", TEXTS, ids=lambda p: str(p.relative_to(ROOT)))

### Call 5

Command:
    grep -n -A6 "^## Over the line" .sdlc/work/339-tests-pruned-1-14/notes.md
Exit: 0
Output:
    28:## Over the line
    29-
    30-- `tests/test_train.py::test_the_step_memos_change_no_step`: 11.6 s alone (22.5 s at base; 65 s
    31-  under a load of ~40). Its claim (326 R5) is that a train driven with `git_memo` and without it
    32-  prints the same steps, so it drives two whole trains; two changes is the fewest that still
    33-  stacks, gates a red tip, bisects and ejects (one change has no bisect). The rest is the code's
    34-  own cost per step, which this change may not touch. Left out of *The six run under the line*.

