# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6feb2485-4b1b-42f7-ac98-e7ff19abb11c
Task: review

### Call 1

Command:
    cd .sdlc/work/617-release-paths-stay-literal && ls -R . | head -50 && cat intent.md && cat build/round-1.gate.md | head -30 && cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 1 0
Output:
    (beside 593's at `:1191–1260`), `tests/test_release_pull_request.py`, and the close hand-off tests,
    each a scratch repo with a file named `*` (or a non-UTF-8 name) and an ignored file beside it.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: bbc8f0b1369fc158a8f9840afa806dbc8bcb3229
    Changed: 6e77b9abd4a95faf233c1333f0d8655708553d59fef752bb9c4958a2c67496c1
    Build: 74a27fb24b515908
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 557.7s, ended 2026-12-26T22:53:24Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    git log --oneline -3 && git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)..HEAD
Exit: 0
Output:
    ac13948a Update 2026-12-26-45, 2026-12-26-49; Groom register
    dfb879ab Retire 2026-12-27-1
    9ae08689 Close 613-comments-only-where-code-cant-say

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/617-release-paths-stay-literal && git status --short | head -20 && git diff HEAD --stat | tail -15 && git diff HEAD -- scripts
Exit: 0
Output:
             return
    -    _git_err(home, "reset", "-q", "HEAD", "--", *paths)
    -    if known := _git_paths(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths):
    -        _git_err(home, "checkout", "-q", "--", *known)
    +    _git_err(home, "--literal-pathspecs", "reset", "-q", "HEAD", "--", *paths)
    +    listed = ("--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths)
    +    if known := _git_paths(home, *listed):
    +        _git_err(home, "--literal-pathspecs", "checkout", "-q", "--", *known)


     def _lean(records: list[dict], metrics: bool) -> list[dict]:
    @@ -11069,7 +11071,7 @@ def cmd_release(
             return emit(1)

         def commit() -> str | None:
    -        err = _git_err(home, "add", "--", *report["files"]) or _git_err(
    +        err = _git_err(home, "--literal-pathspecs", "add", "--", *report["files"]) or _git_err(
                 home, "commit", "-q", "-m", rel.subject, "-m", report["notes"]
             )
             if err:

### Call 4

Command:
    git diff HEAD -- tests | grep -E '^\+def test_'; export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 $(git diff HEAD -- tests | grep -E '^\+def test_' | sed 's/+def \(test_[a-z0-9_]*\).*/-k \1/' | head -0) -k "literal or surrogate or glob or non_utf8 or handoff" tests/test_release.py tests/test_release_pull_request.py tests/test_train.py 2>&1 | tail -8
Exit: 0
Output:
    +def test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8(tmp_path) -> None:
    +def test_a_committed_name_that_isn_t_utf_8_is_never_unready(tmp_path, monkeypatch) -> None:
    +def test_a_file_named_as_a_glob_is_released_alone(tmp_path, capsys) -> None:
    +def test_putting_back_a_file_named_as_a_glob_leaves_the_rest(tmp_path) -> None:
    +def test_a_file_named_as_a_glob_is_proposed_alone(tmp_path, fake, remote, capsys) -> None:
    +def test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed(
    head: illegal line count -- 0
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 1.41s

