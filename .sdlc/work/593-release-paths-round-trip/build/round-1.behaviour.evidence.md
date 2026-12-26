# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 84abc980-419e-4312-abb5-b8198fb5794b
Task: review

### Call 1

Command:
    cd .sdlc/work/593-release-paths-round-trip && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 5b0920d0fb4c9a09934d6fbb2abf29650c34edac
    Changed: 747c1ac49d7075dd1dd20a36db1994f7f05defb386173bffc887e876c7fe7741
    Build: 57b9a92de542f8e1
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 400.8s, ended 2026-12-26T12:32:18Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register
    12d6cf93 Retro reads the issue register's history
    1e0e9aec Close 585-triage-adopts-the-filed-issue
    912a2297 Triage on the issue register adopts the filed issue, never copies it

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/593-release-paths-round-trip && git status --short | head -20; git diff --stat HEAD~0 | tail -5; git log --oneline -3; git diff d6f43f69 --stat | tail; cat .sdlc/work/593-release-paths-round-trip/build/round-1.md | head -40
Exit: 0
Stages: 0 0
Output:
    - `test_release_pull_request.py::test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken`: disk only.

    **This Mac can't run the disk forms.** Its filesystem refuses such names (errno 92), so those tests skip here and ran on the remote Linux gate. The index forms keep the file in git's index only, which works on any disk. In that form the fil

    **The two red gate runs**
    - Ubuntu's `/bin/sh` (dash) doesn't expand a glob in a redirect, so `>> caf*.lock` created a file literally named `caf*.lock`. The commands now build the name with `printf`.
    - The pull-request fixture releases 0.5.0, not 0.4.3. The test now reads the version from the report.

    **Prove it can fail** (each break made, the named test run, then the code restored and rerun green)
    - `_tracked_changes()` back on `_git()`: `test_a_tracked_name_that_isn_t_utf_8_is_released[index]` failed with `UnicodeDecodeError`.
    - `cmd_release`'s print back to plain `json.dumps`: the same test failed with `UnicodeEncodeError`, "surrogates not allowed".
    - `_put_back()`'s `ls-tree` back on `_git()`: `test_a_prepare_touching_…[index]` failed with `UnicodeDecodeError` in `_put_back`.
    - `_git_err()` without `errors="replace"`: the same prepare test failed with `UnicodeDecodeError` in `_git_err`.
    - `_restore_release()`'s `ls-tree` back on `_git()`: `…round_trips_through_a_proposal[after_bump-index]` failed with `UnicodeDecodeError` in `_restore_release`.
    - closing's `_emit()` back to plain `json.dumps`: the same test failed with `UnicodeEncodeError` in `_said_waiting`.
    - `_others()` without the change: not broken here. Its only test is the stray test, which needs a real file with such a name, so it skips on this Mac. It passed on the Linux gate, but I never ran it against the old code.

    **Docs:** `git grep` for the rules this changes found one hit, `docs/REFERENCE.md:150`. It describes host commands' output, which this change doesn't touch, so no doc changed.

    - DECISION: [default: spec] The intent's open question: does the commit message or changelog list file names? Neither does; the subject and notes come from the changes' titles. So only the JSON report shows a name, written as JSON's `\udcXX

### Call 3

Command:
    git diff scripts | head -250; uv run --group dev pytest -q -n 1 tests/test_release.py tests/test_release_pull_request.py -k "utf_8 or aren_t" -rs 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
    @@ -10990,7 +11009,7 @@ def cmd_release(
             report["leftover"] = r.leftover

         def emit(code: int) -> int:
    -        print(json.dumps(report, indent=2, ensure_ascii=False))
    +        print(_json_text(report))
             return code

         if refusals or not rel.picks:
    bringing up nodes...
    bringing up nodes...

    s.s.....s.s.s                                                            [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_release.py:1215: this filesystem refuses a name that isn't UTF-8: [Errno 92] Illegal byte sequence: '<tmp>/pytest-of-<user>/pytest-1137/popen-gw0/test_a_tracked_na
    SKIPPED [1] tests/test_release.py:1215: this filesystem refuses a name that isn't UTF-8: [Errno 92] Illegal byte sequence: '<tmp>/pytest-of-<user>/pytest-1137/popen-gw0/test_a_prepare_to
    SKIPPED [1] tests/test_release.py:1215: this filesystem refuses a name that isn't UTF-8: [Errno 92] Illegal byte sequence: '<tmp>/pytest-of-<user>/pytest-1137/popen-gw0/test_a_tracked_na
    SKIPPED [1] tests/test_release.py:1215: this filesystem refuses a name that isn't UTF-8: [Errno 92] Illegal byte sequence: '<tmp>/pytest-of-<user>/pytest-1137/popen-gw0/test_a_tracked_na
    SKIPPED [1] tests/test_release_pull_request.py:454: this filesystem refuses a name that isn't UTF-8: [Errno 92] Illegal byte sequence: '<tmp>/pytest-of-<user>/pytest-1137/popen-gw0/test_
    8 passed, 5 skipped in 7.81s

