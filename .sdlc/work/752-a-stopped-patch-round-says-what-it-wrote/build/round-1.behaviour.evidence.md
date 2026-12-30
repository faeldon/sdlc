# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2549e84b-5908-48f8-b271-855d52ec6831
Task: review

### Call 1

Command:
    cd .sdlc/work/752-*; ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    From: check, 472.4s, ended 2026-12-30T19:03:56Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    47596687 Close 691-landing-tests-split-by-subject
    94be1645 The train's and the landing's tests are in files by subject, each under 2,600 lines
    e4467302 Close 739-a-held-entry-whose-id-is-taken-lands-once
     plugins/factory/README.md              |  6 ++-
     plugins/factory/scripts/factory.py     | 38 +++------------
     plugins/factory/scripts/landing.py     | 34 +++++++++----
     plugins/factory/scripts/patch_round.py | 25 ++++++++--
     scripts/register_github.py             | 18 ++++---
     scripts/run_records.py                 | 41 ++++++++++------
     scripts/trackers/github.py             |  6 ++-
     tests/test_board.py                    | 33 +++++++++++++
     tests/test_land.py                     | 88 ++++++++++++++++++++++++++++++++--
     tests/test_register_github.py          | 19 +++++++-
     10 files changed, 232 insertions(+), 76 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote; git diff HEAD~0 --stat | tail -1; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/landing.py plugins/factory/scripts/patch_round.py; git diff $(git merge-base HEAD main) --stat -- tests | tail -5
Exit: 0
Output:
         return None


    +def _stop_hashes(root: Path, base: str) -> dict[str, str] | None:
    +    """A stopped round's snapshot (`_landing_hashes()`), or None when a file can't be read, so the
    +    stop is recorded alone and the landing refuses rather than guesses (752). A git call that
    +    fails names fewer paths, which the landing refuses as unwritten too."""
    +    try:
    +        return factory._landing_hashes(root, base)
    +    except OSError:
    +        return None
    +
    +
     def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
         """Print the patch round's next step (`patch_verdicts()`); with `record`, write its end on
         `done` or `stop` (`_record_patch_end()`), never under autopilot (R23), and with a `done` it
     tests/test_board.py           | 33 ++++++++++++++++
     tests/test_land.py            | 88 +++++++++++++++++++++++++++++++++++++++++--
     tests/test_register_github.py | 19 +++++++++-
     3 files changed, 135 insertions(+), 5 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote; git diff $(git merge-base HEAD main) -- tests | grep -E '^\+def test|^-def test'; 
Exit: 0
Output:
    +def test_the_costs_file_is_parsed_in_one_place(repo, monkeypatch) -> None:
    +def test_a_file_added_after_a_round_ended_unfinished_is_refused(tmp_path, capsys, first) -> None:
    +def test_a_stopped_round_with_no_snapshot_wrote_nothing(tmp_path, capsys) -> None:
    +def test_a_stopped_rounds_snapshot_makes_it_no_done_round(tmp_path, first) -> None:
    +def test_a_stop_with_no_base_branch_is_recorded_alone(tmp_path, monkeypatch) -> None:
    +def test_newest_and_view_order_comments_alike() -> None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_land.py tests/test_register_github.py -k "parsed_in_one_place or ended_unfinished or no_snapshot_wrote or no_done_round or no_base_branch_is_recorded or order_comments_alike or stopped_notes" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 2.11s

