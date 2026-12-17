# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: da7a6ea4-9b42-4d72-9caa-1f88c31fc8d5
Task: review

### Call 1

Command:
    git status --short; git log --oneline | head -15; ls .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/build .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/reviews/*
Exit: 0
Output:
    runs

    .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

### Call 2

Command:
    ls .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/checks.md; cat .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/decisions.md; grep -n "moved_undo\|_landing_commit" plugins/factory/scripts/landing.py; grep -n "moved_undo" tests/test_land.py
Exit: 0
Output:
    ls: .sdlc/work/422-landing-robustness-undo-first-ignored-digest-checks-proof/checks.md: No such file or directory
    # Decisions

    - [ ] D1 (builder round 1, default): When a far-behind change had no landing commit before its move (the usual case: fast-forwarded with its work uncommitted), an ejection or stop puts it back at its landing commit on the base it was moved
      - OPTION: keep the change at its landing commit and show the move's undo — no work is put at risk; the branch stays on the newer base
      - OPTION: always reset to the commit from before the move — matches the intent's wording, but a `reset --keep` back to the old commit would take the landing commit's work out of the tree
      - WHY: before its move, such a change had no commit holding its work, so the reset the intent describes would drop that work from the tree
    3157:def _landing_commit(tree: Path, name: str) -> str | None:
    3340:                          "relanded": _landing_commit(Path(r["worktree"]), r["change"]) is not None,
    3571:        head = _landing_commit(tree, name)
    3962:        committed = mine.get("pre") or _landing_commit(tree, name) is not None
    3964:            entry["moved_undo"] = moved["undo"]
    4607:    assert code == 0 and out["put_back"][0]["moved_undo"] == moved["undo"], out
    4637:    assert "moved_undo" not in out["put_back"][0], "the move is undone: no undo to offer"
    4656:    assert "moved_undo" not in out["put_back"][0], out

### Call 3

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit tests/test_land.py::test_a_put_back_returns_a_moved_change_to_before_its_move tests/test_land.py::test_a_begin_killed_after_a_move_leaves_its_undo tests/test_land.py::test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 7.59s

