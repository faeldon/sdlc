# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f1cb6f83-9d4e-4f5a-9dc3-eb63c2e2fd9b
Task: review

### Call 1

Command:
    cd .sdlc/work/741-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 475b3a86ea0e4e8ec433ef4ee6a2e09d76d7d0c9
    Changed: 4aa5849f44892078d4f5a63e1004ef055a9fcbb3fd287b0f6583b7be2c0d135c
    Build: 0651b935b157f8ea
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 350.7s, ended 2026-12-30T16:22:07Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, default): The board's gate rule also applies to a finished track (a decision at `test`, or `handback`). With no round known, or no vouched `PASS` for the last round, its gate shows `gate –` rather than a tick. Goi
      - OPTION: apply it to every build track — the tick is never shown without its record; a finished run with a missing record shows `gate –`
      - OPTION: only the round under way — finished tracks stay all done; a finished run with no gate record still shows a green tick
      - WHY: the intent says an unvouched gate never reads green, and a finished run's last round passed its gate, so a vouched record should be there.
      - REASON: spec

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/741-*/ && git diff --stat $(git merge-base HEAD main)..HEAD | tail -20; git status --short | head; grep -n "def test.*\(delet\|reviewed\|unreadable\|tick\|gate_\)" tests/*.py | grep -i "741\|resolve\|docs_review\|board\|tick\|unread" | head -30
Exit: 0
Output:
    tests/test_board.py:4048:def test_a_hand_gate_record_is_no_land_gate_sample(repo) -> None:
    tests/test_board.py:4116:def test_a_hand_change_is_ready_by_review_or_a_green_gate_never_a_red_one(repo, capsys) -> None:
    tests/test_board.py:4666:def test_the_gate_badge_names_its_command_and_result(repo, capsys, command, verdict, summary):
    tests/test_board.py:4722:def test_an_old_gate_record_shows_the_badge_alone(repo) -> None:
    tests/test_board.py:4755:def test_a_parked_card_sits_at_the_gate_and_moves_to_needs_you_past_its_deadline(repo) -> None:
    tests/test_board.py:5296:def test_an_unreadable_autopilot_state_is_the_bands_problem(repo, case) -> None:
    tests/test_board.py:5947:def test_the_board_shows_the_gate_queue(repo) -> None:
    tests/test_board.py:6938:def test_card_reading_reads_each_rounds_gate_and_the_landing_rounds(repo) -> None:
    tests/test_board.py:9010:def test_the_gate_of_the_round_under_way_is_ticked_only_on_its_vouched_pass(
    tests/test_bugs.py:1820:def test_an_unreadable_github_is_said_never_zeroed(tmp_path: Path, gh, monkeypatch) -> None:
    tests/test_config_resolution.py:417:def test_docs_reviewed_is_a_list_of_paths(tmp_path: Path, capsys):
    tests/test_direct_landing.py:430:def test_an_unreadable_remote_after_a_failed_push_keeps_the_record(
    tests/test_factory_decisions.py:584:def test_a_tick_keeps_the_reason_under_its_line(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_decisions.py:1527:def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:2183:def test_a_backticked_look_line_is_a_reason(tmp_path, capsys, line) -> None:
    tests/test_factory_decisions.py:2202:def test_a_backticked_escalated_default_is_weighed(tmp_path, line) -> None:
    tests/test_factory_decisions.py:2282:def test_only_the_person_ticks_a_look_line(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:3243:def test_tell_ticks_an_open_finding_and_refuses_any_other_line(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:818:def test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone(tmp_path, capsys) -> None:
    tests/test_factory_spike.py:347:def test_status_shows_a_spikes_ticket(tmp_path, capsys) -> None:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/741-*/ && git diff --stat | tail -12; grep -n "resolve" tests/test_readiness.py | grep "def test" | head; grep -n "def cmd_resolve" scripts/sdlc.py
Exit: 0
Output:
     docs/REFERENCE.md       |   4 +-
     scripts/board.py        |  29 +++++++++++-
     scripts/run_records.py  |  51 +++++++++++++++++---
     scripts/sdlc.py         |  75 ++++++++++++++++++++++++------
     skills/ship/SKILL.md    |   2 +-
     skills/ship/conflict.md |   4 +-
     skills/ship/docs.md     |   4 +-
     tests/test_board.py     | 121 ++++++++++++++++++++++++++++++++++++++++++++++--
     tests/test_preflight.py |  47 +++++++++++++++++++
     tests/test_readiness.py |  11 +++++
     tests/test_resolve.py   |  74 +++++++++++++++++++++++++++++
     11 files changed, 390 insertions(+), 32 deletions(-)
    8903:def cmd_resolve(root: Path, ident: str | None, mode: str = "start") -> int:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/741-*/ && grep -n "def test.*\(deleted\|deletion\|both_sides\|cuts\|reviewed\|unreadable\|broken\|folder\)" tests/test_readiness.py tests/test_preflight.py tests/test_board.py | tail -20
Exit: 0
Stages: 0 0
Output:
    tests/test_readiness.py:572:def test_each_task_file_is_read_once_under_the_name_the_folder_holds(tmp_path: Path) -> None:
    tests/test_board.py:209:def test_a_blocking_decision_or_an_unreadable_reply_needs_the_person(repo) -> None:
    tests/test_board.py:454:def test_an_unreadable_stop_record_is_a_stop_as_in_status(repo) -> None:
    tests/test_board.py:688:def test_file_never_leaves_an_open_change_s_folder(served) -> None:
    tests/test_board.py:5296:def test_an_unreadable_autopilot_state_is_the_bands_problem(repo, case) -> None:
    tests/test_board.py:5728:def test_a_seed_folder_shows_a_card_until_it_opens(served) -> None:

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/741-*/ && git diff --name-only | grep tests | head -0; git diff -U0 tests | grep -E "^\+def test" ; uv run --group dev pytest -q tests/test_resolve.py -x 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    head: illegal line count -- 0
    +def test_a_file_the_board_can_t_open_is_named_on_its_own_card(repo, rel: str, how: str) -> None:
    +def test_a_run_record_the_card_reading_misses_still_leaves_every_card(repo) -> None:
    +def test_the_gate_of_the_round_under_way_is_ticked_only_on_its_vouched_pass(
    +def test_ship_s_docs_review_keeps_the_base_branch_s_lists(
    +def test_each_task_file_is_read_once_under_the_name_the_folder_holds(tmp_path: Path) -> None:
    +def test_a_conflicted_file_one_side_deleted_resolves_by_deleting_it(
    +def test_a_conflicted_file_both_sides_kept_is_never_resolved_by_deleting_it(
    .......                                                                  [100%]
    7 passed in 6.64s

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/741-*/ && uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_preflight.py tests/test_readiness.py -k "board_can_t_open or card_reading_misses or ticked_only or docs_review_keeps or read_once" 2>&1 | tail -5; git stash list | head -0; sed -n 8903,9010p scripts/sdlc.py
Exit: 0
Output:
            marked = [
                f for f in files
                if f not in gone and CONFLICT_MARKER_RE.search(
                    (tree / f).read_text(encoding="utf-8", errors="replace"))
            ]  # fmt: skip
            if marked:
                report["conflicted"] = files
                return refuse(f"conflict markers left in: {', '.join(marked)}")
            kept = [f for f in gone if {"2", "3"} <= _unmerged_stages(tree, f)]
            if kept:
                report["conflicted"] = files
                listed = ", ".join(kept)
                return refuse(
                    f"deleted {listed}, which both sides kept: write it again with the answer, then "
                    f"resolve --continue, or resolve --abort"
                )
            # Read before any `git add` changes the index it is read against.
            outside = _unstaged(tree)
            for f in files:
                if f in gone:

