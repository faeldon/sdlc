# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ba10873-fad6-408b-8dd3-aede8bc8a4c8
Task: review

### Call 1

Command:
    git diff 3dcb5903b4bad5e2e994d041aab681a998d7e85d -- docs/REFERENCE.md plugins/factory/README.md | head -150; ls .sdlc/work/835-landing-takes-only-what-was-asked; cat .sdlc/work/835-landing-takes-only-what-was-asked/build/round-*.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 368.6s, ended 2027-01-01T16:50:47Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c96d77f323e6f39a52a3b0d2ca973ae159eea4c1
    Changed: 4685a35ec192b38dc9d3e96f3b2268c11f2a09e045782a49e65417019a3a3150
    Weighed: round_check 495.0s here, round_remote 54.8s overhead, so remote
    Remote: round_remote
    Build: c147521597475029

### Call 2

Command:
    sed -n 1,60p .sdlc/work/835-landing-takes-only-what-was-asked/intent.md; git diff 3dcb5903 --stat | tail -8; grep -n "def test.*\(asked\|unasked\|didnt\|not_asked\)" plugins/factory/tests/*.py tests/*.py | head
Exit: 0
Stages: 1 0
Output:
    ## Adds or removes

    It adds one refusal, and widens one rewrite that is already there. Filtering only the recorded
    signals by batch would be smaller, but the uncovered change would still land and its findings would
    still be ticked. With the refusal, no filter is needed.

    ## Affected

    - **Area:** the factory's landing.
    - **Files & components:** `plugins/factory/scripts/train.py` (`_train_begin()`, `way_refusal()`),
     tests/test_land_pr.py                |  4 +-
     tests/test_land_question.py          | 11 +++++-
     tests/test_train.py                  | 76 +++++++++++++++++++++++++++++++-----
     tests/test_train_gate.py             |  4 +-
     tests/test_train_lifecycle.py        |  5 ++-
     tests/test_train_loop.py             | 32 +++++++--------
     tests/train_driver.py                | 28 +++++++++++++
     13 files changed, 184 insertions(+), 42 deletions(-)
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 3

Command:
    git diff 3dcb5903 -- tests/test_train.py | grep "^+def test\|^+.*def test"; timeout 600 uv run --group dev pytest tests/test_train.py -q -n 2 -k "asked or covered or question or record" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    +def test_begin_by_person_refuses_a_change_its_question_didnt_cover(
    +def test_begin_by_person_takes_part_of_its_questions_batch(tmp_path, capsys) -> None:
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 10.32s

