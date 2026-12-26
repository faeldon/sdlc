# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 29a3f16a-41ba-4875-b854-5880d4d24265
Task: land-review

### Call 1

Command:
    ls .sdlc/work/595-pr-check-covers-a-switch .sdlc/work/595-pr-check-covers-a-switch/build; cat .sdlc/work/595-pr-check-covers-a-switch/intent.md; cat .sdlc/work/595-pr-check-covers-a-switch/checks.md; git diff 531a99dba168371ff992fb2b49b2a1f78deb383a...HEAD --stat
Exit: 0
Output:
     .../work/595-pr-check-covers-a-switch/runs/held.md |   6 +
     .../595-pr-check-covers-a-switch/runs/land-step.md |   6 +
     .../runs/machine-use.jsonl                         |  56 ++
     .../595-pr-check-covers-a-switch/runs/mend-causes  |   1 +
     .../work/595-pr-check-covers-a-switch/runs/mended  |   1 +
     .../work/595-pr-check-covers-a-switch/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../work/595-pr-check-covers-a-switch/runs/step.md |   6 +
     docs/REFERENCE.md                                  |  12 +-
     scripts/closing.py                                 |  24 +
     scripts/sdlc.py                                    |   3 +-
     tests/test_land_pr.py                              |  19 +-
     tests/test_pull_request.py                         |  98 +-
     36 files changed, 1786 insertions(+), 16 deletions(-)

### Call 2

Command:
    git diff 531a99dba168371ff992fb2b49b2a1f78deb383a...HEAD -- scripts docs; cat .sdlc/work/595-pr-check-covers-a-switch/build/round-1.gate.md | head -30; ls scripts/trackers; grep -n "highest\|def " scripts/trackers/github.py | head -50
Exit: 0
Stages: 0 0
Output:
    611:    def readiness(self) -> list[tuple[str, str, str]]:
    621:    def _labels(self, names: set[str]) -> None:
    631:    def _view(
    641:    def _labelled(issue: dict, name: str = ARCHIVE_LABEL) -> bool:
    644:    def _default_branch(self) -> tuple[str | None, str | None]:
    655:    def _change_issue(self, change: dict) -> dict | None:
    666:    def _dependency(self, n: int) -> str | None:
    674:    def next_guess(self) -> int | None:
    685:    def lookup(self, field: str) -> tuple[list[str] | None, str | None]:
    714:    def _create(self, title: str, labels: set[str], body: str) -> subprocess.CompletedProcess:
    722:    def claim(
    752:    def drop(self, url: str, why: str) -> str | None:
    774:    def _issues(self, *args: str, fields: str, limit: int) -> tuple[list[dict] | None, str | None]:
    786:    def _names(issue: dict) -> set[str]:
    790:    def _replied(issue: dict) -> bool:
    801:    def intake(self, limit: int = 200) -> tuple[list[dict] | None, bool, str | None]:
    842:    def _holder(cls, issue: dict) -> dict:
    861:    def holders(
    883:    def issue(self, number: int) -> tuple[dict | None, str | None]:
    892:    def verdict_comments(self, limit: int = 500) -> tuple[list[dict] | None, str | None]:

### Call 3

Command:
    sed -n 670,690p scripts/trackers/github.py; uv run --quiet --script scripts/sdlc.py pr-check; echo exit $?; uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check or numbers or register" -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
          "state": "unmet",
          "do": "turn it off in the repo's settings on GitHub: no release or retro counts a change merged that way"
        },
        {
          "name": "merged branches deleted",
          "state": "unmet",
          "do": "turn on \"Automatically delete head branches\" in the repo's settings on GitHub: close leaves them there"
        },
        {
          "name": "land_deploy",
          "state": "met"
        }
      ]
    }
    exit 1
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 4.06s

