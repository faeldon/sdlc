# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a3507482-5a46-4de1-95c5-57bdb3f18c9c
Task: review

### Call 1

Command:
    cd .sdlc/work/623-newest-notes-and-ready-at-begin && ls; cat intent.md; cat spec.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || git merge-base HEAD main) | tail -20
Exit: 0
Output:
    Build: 010ebdb2fa66ba01
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 589.2s, ended 2026-12-27T03:35:31Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    b8a3eb4e File 2026-12-27-9, 2026-12-27-10
    f3bc440a Close 604-marshal-adds-ready-changes
    21b2abf2 The marshal adds ready changes with no signal to a train under way
    dfa1b839 Close 621-setup-and-github-follow-ups
    9ed84aef Setup reads enough history to advise and offers to fix a refused base, and the GitHub posters resend what they didn't post
     .sdlc/work/inbox.md              | 18 ++++++++++++++++++
     plugins/factory/scripts/train.py |  2 +-
     scripts/register_github.py       | 21 +++++++++------------
     tests/test_register_github.py    | 16 ++++++++++++++++
     tests/test_train.py              | 10 ++++++++++
     5 files changed, 54 insertions(+), 13 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/623-newest-notes-and-ready-at-begin && git diff $(git merge-base HEAD main) -- plugins scripts tests; git status --short | head
Exit: 0
Output:
    +def test_a_join_check_reads_a_state_with_no_ready_at_begin(tmp_path) -> None:
    +    """623: `_join_refusal()` on a state with no `ready_at_begin` gives its own answer, here that
    +    the ready change may be checked, never a `TypeError`."""
    +    root = _repo(tmp_path, "true")
    +    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    +    ready = factory.parking.ready(root)
    +    r, why = factory.train._join_refusal({"order": []}, ready, [], "001")
    +    assert why is None and r["change"] == tree.name, (r, why)
    +
    +
     @needs_uv
     def test_an_addition_with_a_signal_is_proposed_for_the_next_landing(
         tmp_path, capsys, monkeypatch
     M plugins/factory/scripts/train.py
     M scripts/register_github.py
     M tests/test_register_github.py
     M tests/test_train.py
    ?? .sdlc/work/623-newest-notes-and-ready-at-begin/

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_register_github.py::test_stopped_notes_are_posted_over_older_ones tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed in 0.99s

