# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5c2fc515-973b-4137-a17f-7c80457ecbee
Task: review

### Call 1

Command:
    cd .sdlc/work/733-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md; cat decisions.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    the first round wrote, and one a stopped round wrote; an edit after a passing review, and none.
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c2e50e6a6ec0023f2b28533f2a435feceed7b9ed
    Changed: 16eeaa9b0408e4f6c829630c7913bc21c1df2bf8eb3efc753759a29f871abaf4
    Build: fe63ebc00638ced9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 460.9s, ended 2026-12-30T16:52:17Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/733-*/ && git log --oneline -3 && git diff --stat $(git merge-base HEAD main) | tail -15; grep -rln "patch_unamended\|_reply_current" plugins/factory/tests tests 2>/dev/null
Exit: 2
Output:
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked
     plugins/factory/README.md              |  11 +++-
     plugins/factory/scripts/factory.py     |   4 +-
     plugins/factory/scripts/landing.py     |  37 +++++++++--
     plugins/factory/scripts/patch_round.py |  48 ++++++++++-----
     tests/test_land.py                     | 109 +++++++++++++++++++++++++++++++++
     tests/test_patch_lifecycle.py          |   6 +-
     tests/test_patch_round.py              |  52 +++++++++++++---
     tests/test_train.py                    |   7 ++-
     8 files changed, 237 insertions(+), 37 deletions(-)
    tests/test_train.py
    tests/test_land.py
    tests/test_modules.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/733-*/ && git diff $(git merge-base HEAD main) -- tests/test_land.py tests/test_patch_round.py | grep '^+def test\|^+    def test\|^[-+]def test'; export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_patch_round.py tests/test_patch_lifecycle.py -k "patch or amend or stray or review" 2>&1 | tail -8
Exit: 0
Output:
    +def test_a_stray_there_as_a_patch_round_opened_is_refused(tmp_path, capsys, when) -> None:
    +def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
    +def test_a_refused_amend_is_made_by_the_next_landing(
    +def test_a_persons_round_reviews_again_only_after_an_edit(
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 60%]
    ................................................                         [100%]
    120 passed in 43.61s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/733-*/ && uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_patch_round.py -k "stray_there_as or earlier_patch_round_wrote or refused_amend or reviews_again" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 4.34s

