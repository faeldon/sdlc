# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e6f83f92-0406-4cb6-b76b-4484cefe4691
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/778-tests-catch-what-they-miss-today/.sdlc/work/778-tests-catch-what-they-miss-today && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 1 0
Output:
    **The two lists.** In `tests/test_modules.py`, scan the plugin's scripts (`scripts/`, `scripts/trackers/`,
    `plugins/factory/scripts/`) with the helpers already there (`_tree()`, `_lines()`, `_said_of()`): each top-level
    function's docstring and each top-level constant's comment, spaces squeezed. Compare what carries each phrase with
    its list, both ways. A small made-up source holding an unlisted write proves that the scan finds one. Then correct
    AGENTS.md's two paragraphs.

    **The stranger's comment.** Beside `test_another_clone_finishes_a_renamed_entry_once`, the same finish with the filed
    comment's association set to `NONE`. The fresh id skips the one the comment names, since an id seen on GitHub is
    never given again. No existing assertion changes.

    **The retrospective's fill.** In `tests/test_bugs.py`, a fixture whose reworked change closed with a plugin version, its
    fix within 28 days, and a retrospective dated more than 28 days after that version's newest change, asserting the
    version's row counts the link.

    **`_git`.** `factory_helpers._git` names the encoding; the two helpers import it, so no test file changes its import.

    **The agent's session.** `made` clears the variable itself with `pytest.MonkeyPatch.context()`, as
    `tests/test_deploy_lifecycle.py` does. The put-back test undoes only the two stand-ins it set, in a context of its
    own. Check both with the variable set.

### Call 2

Command:
    git diff --stat c35f45073e02bda68616fdb5207ec6b668f1f811...HEAD | tail -30
Exit: 0
Stages: 0 0
Output:
     .../runs/machine-use.jsonl                         |   48 +
     .../runs/machine-waits.jsonl                       |    6 +
     .../runs/owed.md                                   |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/resolver.sessions                         |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    5 +
     .../runs/step.md                                   |    7 +
     .../runs/trial.md                                  |    2 +
     AGENTS.md                                          |   10 +-
     tests/factory_helpers.py                           |    2 +-
     tests/land_helpers.py                              |   10 +-
     tests/test_bugs.py                                 |   23 +
     tests/test_modules.py                              |   74 +-
     tests/test_register_github.py                      |   23 +
     tests/test_train_gate.py                           |   12 +-
     tests/test_train_lifecycle.py                      |    5 +-
     tests/train_helpers.py                             |   10 +-
     41 files changed, 1629 insertions(+), 31 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/778-tests-catch-what-they-miss-today && cat .sdlc/work/778-tests-catch-what-they-miss-today/build/land-1.md | head -40; tail -20 .sdlc/work/778-tests-catch-what-they-miss-today/build/round-1.gate.md; ls .sdlc/work/778-tests-catch-what-they-miss-today/build/; export SDLC_FACTORY_AGENT_SESSION=1; uv run --group dev pytest -q -n 2 tests/test_train_lifecycle.py tests/test_train_gate.py tests/test_modules.py tests/test_bugs.py tests/test_register_github.py 2>&1 | tail -8; unset SDLC_FACTORY_AGENT_SESSION; uv run --group dev pytest -q -n 2 tests/test_train_lifecycle.py tests/test_train_gate.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    land-1.evidence.md
    land-1.md
    round-1.evidence.md
    round-1.files
    round-1.finished
    round-1.gate.md
    round-1.md
    round-1.panel.md
    ........................................................................ [ 43%]
    ........................................................................ [ 54%]
    ........................................................................ [ 65%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 97%]
    ...............                                                          [100%]
    663 passed in 238.06s (0:03:58)

    ........................................................................ [ 51%]
    ....................................................................     [100%]
    140 passed in 124.27s (0:02:04)

