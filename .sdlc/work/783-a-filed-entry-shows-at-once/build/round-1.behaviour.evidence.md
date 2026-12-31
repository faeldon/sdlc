# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cbac570a-5101-4058-87dd-be5ed7d0f67e
Task: review

### Call 1

Command:
    cd .sdlc/work/783-a-filed-entry-shows-at-once && cat intent.md; ls; cat spec.md checks.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; git diff --stat 7c957bc1eb474b257a7b8b250bb5a2d45fa6c85c HEAD | tail -15
Exit: 0
Stages: 0 0
Output:
    intent.md
    runs
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 7507b294899b417beef2548ac84571444505be5e
    Changed: 15e5fccc7cfe703f8cdf5a65220723fab8c3b9f47af795f5e9da7e2a37f11081
    Build: 785d6d14c1ca7f84
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 343.2s, ended 2026-12-31T03:11:08Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/783-a-filed-entry-shows-at-once && git diff 7c957bc1eb474b257a7b8b250bb5a2d45fa6c85c HEAD --stat | tail; git status --short | head; git diff 7c957bc1eb474b257a7b8b250bb5a2d45fa6c85c -- scripts docs | head -300
Exit: 0
Stages: 0 0
Output:
             return f"#{number} holds no open seed"
         gone = {lb for lb in holder["labels"] if lb == CHANGE_LABEL or lb.startswith(CHANGE_GROUPS)}
    -    return tracker.edit_holder(number, remove=gone, body=_given_body(holder.get("body") or "",
    -                                                                     *found))  # fmt: skip
    +    if why := tracker.edit_holder(number, remove=gone, body=_given_body(holder.get("body") or "",
    +                                                                        *found)):  # fmt: skip
    +        return why
    +    _touched(home, number)
    +    with suppress(OSError):
    +        fresh(home)
    +    return None


     VERDICT_MARK = "<!-- sdlc:verdict -->"
    @@ -1579,6 +1631,7 @@ def _post_once(
         if why:
             return None, why
         _record(home, key, state="done", number=number, comment=comment, url=url)
    +    _touched(home, number)
         return url, None

### Call 3

Command:
    git diff -U0 tests/test_register_github.py | grep '^+def test' ; uv run --group dev pytest tests/test_register_github.py -q -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    +def test_a_filed_entry_is_read_at_once(tmp_path, gh, capsys, monkeypatch, text) -> None:
    +def test_an_edit_shows_its_new_text_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    +def test_a_retired_entry_is_gone_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    +def test_a_taken_seed_shows_its_change_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    +def test_a_seed_given_back_shows_as_the_seed_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
    +def test_an_issue_that_can_t_be_read_keeps_the_listing(tmp_path, gh, capsys, monkeypatch) -> None:
    +def test_nothing_written_lately_reads_no_issue(tmp_path, gh, wrote) -> None:
    +def test_a_failed_read_keeps_what_was_written(tmp_path, gh, capsys, monkeypatch) -> None:
    +def test_a_post_is_read_directly_and_a_strangers_issue_left_out(tmp_path, gh, monkeypatch) -> None:
    +def test_an_issue_just_opened_is_in_the_copy(tmp_path, gh, capsys, monkeypatch) -> None:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 39%]
    ........................................................................ [ 78%]
    ........................................                                 [100%]
    184 passed in 78.76s (0:01:18)

