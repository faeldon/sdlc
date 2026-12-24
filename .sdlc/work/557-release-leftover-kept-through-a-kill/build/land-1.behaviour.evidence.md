# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2f5050cc-d801-498d-b0f4-3ea9778b889b
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/557-release-leftover-kept-through-a-kill; git log --oneline eb1c46c31db1ee0dbf27c7da0362b0744af591a8..HEAD; git diff --stat eb1c46c31db1ee0dbf27c7da0362b0744af591a8...HEAD; git status --short | head
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 2

Command:
    git log --oneline eb1c46c31db1ee0dbf27c7da0362b0744af591a8..HEAD; git diff --stat eb1c46c31db1ee0dbf27c7da0362b0744af591a8...HEAD; ls -R .sdlc/work/557-release-leftover-kept-through-a-kill
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 3

Command:
    git diff eb1c46c31db1ee0dbf27c7da0362b0744af591a8...HEAD -- scripts tests docs README.md
Exit: 0
Output:
    +    code, out = _release(root, capsys)
    +    assert code == 0 and "commit" not in out["done"], out
    +    assert _branch(remote) == made == _git(root, "rev-parse", REF) and len(_open(fake)) == 1
    +
    +
    +@pytest.mark.parametrize("before", [True, False])
    +@pytest.mark.parametrize("stop", ["record", "ref"])
    +def test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused(
    +    tmp_path, fake, remote, capsys, monkeypatch, stop, before
    +) -> None:
    +    """557: whatever the stop left, a commit release never pushed is refused with its command."""
    +    root, _ = _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before)
    +    theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
    +    _refused(root, capsys, "A fixup", "never overwrites", "git push --force-with-lease")
    +    assert _branch(remote) == theirs and _open(fake) == []
    +
    +
     def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal(
         tmp_path, fake, remote, capsys
     ) -> None:

### Call 4

Command:
    ls -R .sdlc/work/557-release-leftover-kept-through-a-kill; echo "cpus=$SDLC_CPUS"; grep -nE "def _propose_release|def _make_release|def _save_release|def _release_foreign|def _forget_release|def _release_pr\b|def _release_unready|def _drop_release_branch|def _leave_proposal|def release_state|PROPOSED_REF \+" scripts/closing.py scripts/run_records.py
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 5

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -n "${SDLC_CPUS:-2}" -k "stopped_over_a_leftover or still_replaces or cant_be_moved or can_t_be_moved or over_a_leftover_after or leftover or ref_keeps or killed or stopped" 2>&1 | tail -30
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 6

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -n "${SDLC_CPUS:-2}" -k "leftover or ref_keeps or can_t_be_moved or stopped" 2>&1 | tail -30
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................                                        [100%]
    33 passed in 125.51s (0:02:05)

### Call 7

Command:
    ls -R .sdlc/work/557-release-leftover-kept-through-a-kill; grep -nE "PROPOSED_REF|def _release_pr\b|def _leave_proposal|def _forget_release|def _update_release|def _wait_release|def _finish_release|_propose_release\(" scripts/closing.py | head -50; grep -nE "def release_state" -A40 scripts/run_records.py
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: memory held outside the factory stayed short for 300.8s, so the command didn't run

### Call 8

Command:
    grep -nE "PROPOSED_REF|def _release_pr\b|def _leave_proposal|def _forget_release|def _propose_release|_propose_release\(|def _save_release|def _held_here|release_state" scripts/closing.py
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 301.6s, so the command didn't run

