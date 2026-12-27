# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3c24cf17-854b-4174-b2fc-cf70b75dfca9
Task: review

### Call 1

Command:
    sed -n 1040,1060p docs/REFERENCE.md; cat .sdlc/work/603-setup-asks-about-pr-landing/checks.md; ls .sdlc/work/603-setup-asks-about-pr-landing/build; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
    round-1.panel.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
     docs/CONTRIBUTING.md          |   9 +-
     docs/PROCESS.md               |   2 +-
     docs/REFERENCE.md             |  37 +++++---
     scripts/closing.py            |  91 ++++++++++++++++++-
     scripts/sdlc.py               |  52 +++++++++--
     scripts/trackers/github.py    |  85 ++++++++++++++++-
     skills/setup/SKILL.md         |  19 ++--
     skills/setup/drafts.md        |  22 +++++
     tests/conftest.py             |  40 ++++++++
     tests/test_modules.py         |   2 +
     tests/test_pull_request.py    | 207 ++++++++++++++++++++++++++++++++++++++++++
     tests/test_readiness.py       |  45 +++++++++
     tests/test_setup_lifecycle.py |  33 +++++++
     tests/test_skills.py          |  11 ++-
     16 files changed, 618 insertions(+), 44 deletions(-)

### Call 2

Command:
    head -12 .sdlc/work/603-setup-asks-about-pr-landing/build/round-2.gate.md; grep -c "To switch,\*\* answer" docs/REFERENCE.md; grep -c "it also asks the landing question once" docs/REFERENCE.md; uv run --quiet --script scripts/sdlc.py readiness 2>&1 | head -20; uv run --quiet --script scripts/sdlc.py pr-check --setup 2>&1 | head -20; echo exit $?
Exit: 0
Output:
      "land": "local",
      "prerequisites": [
        {
          "name": "tracker",
          "state": "met"
        },
        {
          "name": "numbers",
          "state": "met"
        },
        {
          "name": "numbers above history",
          "state": "met"
        },
        {
          "name": "register",
          "state": "unmet",
          "do": "move the register to GitHub's issues: /sdlc:setup register"
        },
    exit 0

