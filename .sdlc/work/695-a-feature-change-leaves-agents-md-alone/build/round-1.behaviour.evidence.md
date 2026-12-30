# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 44c332ba-fe41-435b-8f08-93df51d4b0aa
Task: review

### Call 1

Command:
    cd .sdlc/work/695-a-feature-change-leaves-agents-md-alone && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
        its output went to the session that ran the check
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked
     scripts/ci_reading.py                |   2 +
     scripts/closing.py                   |   3 +-
     scripts/land_change.py               |  14 +++
     scripts/pr_reading.py                |   2 +
     scripts/pull_review.py               |   2 +
     scripts/register_github.py           |   2 +
     scripts/retro.py                     |  12 +-
     scripts/sdlc.py                      |  21 ++--
     scripts/updates.py                   |   2 +
     scripts/upstream.py                  |   2 +
     tests/test_factory_docs.py           |  10 +-
     tests/test_factory_seed.py           |  10 +-
     tests/test_modules.py                | 157 ++++++++++++++++--------
     tests/test_skills.py                 |  20 +++-
     19 files changed, 298 insertions(+), 229 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/695-a-feature-change-leaves-agents-md-alone && wc -l AGENTS.md && git status --short | head; cat .sdlc/work/695-a-feature-change-leaves-agents-md-alone/notes.md | head -60; git grep -c "a write before its WAIT, by a named exception" | head -30; git grep -c "a write with no WAIT, state like the main lock" | head; uv run --group dev pytest -q tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    - *Writes before a WAIT* and *Updates* are now found by `git grep 'a write before its WAIT, by a
      named exception'` and `git grep 'a write with no WAIT, state like the main lock'`.
    plugins/factory/scripts/autopilot.py:1
    plugins/factory/scripts/factory.py:3
    scripts/closing.py:1
    scripts/pull_review.py:1
    scripts/sdlc.py:2
    tests/test_modules.py:1
    plugins/factory/scripts/landing.py:1
    scripts/ci_reading.py:1
    scripts/register_github.py:1
    scripts/retro.py:1
    scripts/sdlc.py:2
    scripts/updates.py:1
    tests/test_modules.py:1
    ........................................................................ [ 82%]
    ........................................................................ [ 89%]
    ........................................................................ [ 96%]
    ....................................                                     [100%]
    1044 passed in 10.79s

