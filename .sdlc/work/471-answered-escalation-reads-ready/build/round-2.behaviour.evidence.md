# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e42ae43f-a1bf-4e81-b58d-a3829336446d
Task: review

### Call 1

Command:
    cd .sdlc/work/471-answered-escalation-reads-ready && ls . build reviews/* 2>/dev/null; cat intent.md | head -60; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
    ## Adds or removes

    Removes a false finding and a false Needs you. It adds no record, key or step: `reading()` keeps
    the `D<n>` it already parses, and `needs_of()` reads it.

    ## Approach

    In `raised_findings()`, skip a finding whose text, stripped of punctuation and case, is `none` or
    empty. In `factory_records.reading()`, keep the `D<n>` reasons it reads (today dropped as not a
     docs/REFERENCE.md                  |  4 +++-
     plugins/factory/README.md          |  3 ++-
     plugins/factory/agents/approver.md |  3 ++-
     plugins/factory/scripts/factory.py | 13 +++++++++++--
     scripts/factory_records.py         | 26 ++++++++++++++++++++++----
     scripts/sdlc.py                    | 18 ++++++++++++------
     tests/test_board.py                | 30 ++++++++++++++++++++++++++++++
     tests/test_factory_decisions.py    | 18 ++++++++++++++++++
     tests/test_sdlc.py                 | 15 +++++++++++++--
     9 files changed, 113 insertions(+), 17 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/471-answered-escalation-reads-ready && git diff main -- docs/REFERENCE.md plugins/factory/README.md; cat .sdlc/work/471-answered-escalation-reads-ready/build/round-2.gate.md | head -30; git diff --stat HEAD | tail -3
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
     tests/test_factory_decisions.py    | 18 ++++++++++++++++++
     tests/test_sdlc.py                 | 15 +++++++++++++--
     9 files changed, 113 insertions(+), 17 deletions(-)

### Call 3

Command:
    git diff main -- tests | grep -E '^\+def test_|^@@' | head -30
Exit: 0
Output:
    @@ -2086,6 +2086,36 @@ def test_an_answered_escalation_is_ready_to_ship(repo) -> None:
    +def test_an_escalation_on_answered_lines_is_ready(repo, monkeypatch, capsys) -> None:
    @@ -2913,6 +2913,24 @@ def test_findings_are_filed_once_in_every_shape(tmp_path, capsys) -> None:
    +def test_a_none_finding_files_nothing(tmp_path, capsys) -> None:
    @@ -3390,6 +3390,8 @@ LOOK = {"kind": "look", "text": "it reads oddly", "cleared": False, "filed": Tru
    @@ -3410,13 +3412,22 @@ LOOKS = [{"id": "D4", "text": "it reads oddly"}]

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_factory_decisions.py::test_a_none_finding_files_nothing tests/test_factory_decisions.py::test_findings_are_filed_once_in_every_shape tests/test_board.py::test_an_answered_escalation_is_ready_to_ship 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 3.29s

### Call 5

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A ledger line already ticked, a finding'"'"'s included, is answered: it is no reason to escalate'
Exit: 75
Output:
    471-answered-escalation-reads-ready: the machine's slots stayed short for 302s, so the command didn't run

### Call 6

Command:
    grep -n "already ticked" plugins/factory/agents/approver.md
Exit: 0
Output:
    51:approved. A ledger line already ticked, a finding's included, is answered: it is no reason to

