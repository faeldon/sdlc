# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9f8ca434-a22d-4eeb-8ea8-c6eaee9f6e6d
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject; ls .sdlc/work/691-*; cat .sdlc/work/691-*/intent.md; cat .sdlc/work/691-*/build/land-1.md | head -60; git diff --stat f8bda9bc022461c0d46c7c69132c728d0d5860bd...HEAD | tail -30
Exit: 0
Stages: 0 0
Output:
     tests/test_close_lock.py                           |   760 ++
     tests/test_factory_agent.py                        |     2 +-
     tests/test_land.py                                 |  8241 +-------------
     tests/test_land_base.py                            |  2505 +++++
     tests/test_land_checks.py                          |  2584 +++++
     tests/test_land_question.py                        |  2342 ++++
     tests/test_patch_round.py                          |     5 +-
     tests/test_records_ledger.py                       |     4 +-
     tests/test_round_gate.py                           |    49 +-
     tests/test_skills.py                               |    10 +-
     tests/test_train.py                                | 10767 ++-----------------
     tests/test_train_gate.py                           |  2103 ++++
     tests/test_train_lifecycle.py                      |     6 +-
     tests/test_train_loop.py                           |  2009 ++++
     tests/test_train_marshal.py                        |  1959 ++++
     tests/test_train_patch.py                          |   975 ++
     tests/test_train_resolve.py                        |   979 ++
     tests/train_driver.py                              |     2 +-
     tests/train_helpers.py                             |   516 +
     90 files changed, 23656 insertions(+), 17714 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject; git status --short | head; git log --oneline -5; ls .sdlc/work/691-*/build; grep -n "review_build" tests/test_train_gate.py | head; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 "tests/test_train_gate.py" "tests/test_land.py" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    patch-2.evidence.md
    patch-2.gate.md
    patch-2.md
    patch-2.snapshot
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    765:            read = factory.patch_round.review_build(tree, _folder(tree))
    771:                    factory.patch_round.record_review_build(tree, _folder(tree), reply, read)
    >       assert code == 0 and out["state"] == "begun", out
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AssertionError: {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}

    tests/train_helpers.py:184: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    1 failed, 173 passed in 111.17s (0:01:51)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject; head -30 .sdlc/work/691-*/build/land-1.gate.md; env | grep SDLC_FACTORY
Exit: 0
Stages: 0 0
Output:
    Seconds: 788.9
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

                        code, out = _run(capsys, factory.cmd_start, tree, num, "build")
                        assert code == 0 and out["patch"]["kept"], out
                        assert _run(capsys, factory.patch_round.cmd_patch, tree, num, None)[0] == 0
                    (tree / fixed).parent.mkdir(parents=True, exist_ok=True)
                    (tree / fixed).write_text(text, encoding="utf-8", newline="\n")
                    report = factory.patch_path(_folder(tree), 1, "report")
                    report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
                    code, out = _run(capsys, factory.cmd_gate, tree, num, False, False, True)
                    assert code == 0, out
                    code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
                    if out["next"] == "review":  # due on a sensitive path: every reviewer passes
                        where = factory.patch_path(_folder(tree), 1, "reviews")
                        where.mkdir(parents=True, exist_ok=True)
    SDLC_FACTORY_AGENT_SESSION=1

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject; grep -n "^## Attempt\|^Verdict\|^Scope" .sdlc/work/691-*/build/land-1.gate.md; env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_train_gate.py -k "put_back_change_takes_its_patch" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    3:## Attempt 1
    5:Verdict: FAIL
    99:## Attempt 2
    101:Verdict: PASS
    .                                                                        [100%]
    1 passed, 96 deselected in 5.30s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject; cat .sdlc/work/691-*/checks.md; wc -l tests/test_*.py | sort -n | tail -12; git grep -n "test_train\.py\|test_land\.py" -- . ':!tests/test_train.py' ':!tests/test_land.py' ':!.sdlc/work' | head -20
Exit: 0
Stages: 141 0
Output:
    .sdlc/DIRECTION.md:73:  `factory.py` to 17,046. `tests/test_train.py` is 10,328 lines and 29% of the suite's time.
    .sdlc/retros/2026-11-20.md:78:- Evidence: process.underneath.changed.models is true. The window records claude-opus-5-5 and claude-sonnet-5-5 on 28 of 44 changes, and the previous window recorded none of its 86. The escape rate is 0.2 per c
    .sdlc/retros/2026-12-11.md:79:- Evidence: Changed underneath: Claude Code went from five versions (2.1.323 to 2.1.332) to 2.1.332 alone (n 46), and the plugin went from 1.12.0 (n 51) to 1.13.0 and 1.14.x (42 + 2 + 2); the models stayed the
    .sdlc/retros/2026-12-11.md:80:- Recommendation: Move `factory.py`'s hold and wait code (from 291, 294, 302 and 303) into its own module, loaded and bound as `parking.py` and `evidence.py` are. Then split the hold cases out of `test_train.py
    .sdlc/retros/2026-12-30.md:82:- Evidence: Claude Code, model and plugin versions all moved (`underneath.changed` all true), so the escape rate's fall from 0.12 (n 59) to 0.07 (n 142) is not attributable to the process. Hotspots over the las
    .sdlc/retros/2026-12-30.md:83:- Recommendation: File one seed for a structure change in this order: (1) move each landing way in `scripts/closing.py` (local merge, pull request, direct, and the release and record proposals) behind one inter
    .sdlc/retros/2026-12-30.md:661:| Seconds: tests/test_train.py | 1903.544 | — | — |
    .sdlc/retros/2026-12-30.md:662:| Share: tests/test_train.py | 0.289 | — | — |
    .sdlc/retros/2026-12-30.md:663:| Seconds: tests/test_land.py | 417.63 | — | — |
    .sdlc/retros/2026-12-30.md:664:| Share: tests/test_land.py | 0.063 | — | — |
    docs/CONTRIBUTING.md:128:`test_train_lifecycle.py`), the landing's (`tests/test_land.py`, `test_land_question.py`,
    plugins/factory/scripts/factory.py:13182:# The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    tests/fixtures/evidence-560-behaviour.evidence.md:33:     tests/test_train.py                     |   2 +
    tests/in_process.py:8:the two. The train's test files (`tests/test_close_lock.py`, `test_train.py`, `test_train_gate.py`,
    tests/in_process.py:10:the landing's (`test_land.py`, `test_land_question.py`, `test_land_checks.py` and
    tests/in_process.py:50:        "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
    tests/in_process.py:53:        "test_land.py::test_in_process_sdlc_answers_as_the_script_does",
    tests/round_gate.py:76:    "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
    tests/test_indicators.py:557:    """200: the code a test helper loads is the test's, as the helper is: `test_train.py` loads
    tests/test_indicators.py:561:        "tests/test_train.py": 'from train_driver import drive_train\nOTHER = "test_other.py"\n',

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject; sed -n 13180,13184p plugins/factory/scripts/factory.py; grep -ln "IMPACTS" tests/test_train*.py tests/test_land*.py; wc -l tests/test_land.py tests/test_train.py tests/*helpers.py | tail -8
Exit: 0
Stages: 0 0
Output:
    UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)
    # What the approver proposes as the change's release impact, read by land.
    # The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    # person may give a change at the landing (`train --begin --impact`, 275).
    IMPACTS = ("breaking", "minor", "patch", "none")
    tests/test_train.py
    tests/test_land_question.py
        2079 tests/test_land.py
        1566 tests/test_train.py
         519 tests/factory_helpers.py
         370 tests/land_helpers.py
         516 tests/train_helpers.py
        5050 total

