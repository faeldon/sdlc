# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f295b070-aea9-493f-a82b-4261252d7b50
Task: review

### Call 1

Command:
    ls -R .sdlc/work/312-split-sdlc-py; git log --oneline -8; git status --short; git merge-base HEAD main; git diff --stat $(git merge-base HEAD main)
Exit: 0
Output:
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/312-split-sdlc-py/
    ?? scripts/ci_reading.py
    ?? scripts/updates.py
    ?? scripts/upstream.py
    b7b6a5cc24af5b63a069587d893ac5983530b6ab
     AGENTS.md                 |  16 +-
     docs/CONTRIBUTING.md      |   3 +
     scripts/sdlc.py           | 872 ++++------------------------------------------
     tests/test_base_ci.py     |  52 +--
     tests/test_modules.py     | 156 ++++++++-
     tests/test_sdlc.py        |  25 +-
     tests/test_update.py      |  57 +--
     tests/test_upstream.py    | 106 +++---
     tests/test_windows.py     |  11 +
     tests/test_work_folder.py |   3 +
     10 files changed, 386 insertions(+), 915 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; ls .sdlc/work/312-split-sdlc-py/decisions.md; git diff --numstat main -- scripts/sdlc.py
Exit: 0
Output:
    ls: .sdlc/work/312-split-sdlc-py/decisions.md: No such file or directory
    76	822	scripts/sdlc.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py/.sdlc/work/312-split-sdlc-py; diff build/round-1.files build/round-2.files; head -20 build/round-1.files; grep -n "Build:\|Verdict" build/round-1.gate.md; cat notes.md; cat build/round-1.behaviour.evidence.md | head -80; cd ../../..; ls -lT scripts/*.py .sdlc/work/312-split-sdlc-py/reviews/round-1/ ; ls /tmp/beh312
Exit: 0
Output:
    .sdlc/work/312-split-sdlc-py/reviews/round-1/:
    total 40
    -rw-r--r--@ 1 <term>  staff  2252  8 Dec 09:53:11 2026 behaviour.md
    -rw-r--r--@ 1 <term>  staff  1681  8 Dec 09:48:29 2026 code.md
    -rw-r--r--@ 1 <term>  staff  1618  8 Dec 09:47:05 2026 docs.md
    -rw-r--r--@ 1 <term>  staff  2432  8 Dec 09:48:44 2026 test.md
    -rw-r--r--@ 1 <term>  staff   953  8 Dec 09:53:31 2026 verified.md
    bin
    clone
    e2e.sh
    gh.calls
    gitconfig
    host
    names.py
    new
    old
    out
    own.sh
    rel

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py; grep -n -A14 "numstat\|wc -l" .sdlc/work/312-split-sdlc-py/build/round-1.behaviour.evidence.md | grep -n "sdlc.py"; awk '{print $1"  "$2}' .sdlc/work/312-split-sdlc-py/build/round-2.files | shasum -a 256 -c; wc -l scripts/sdlc.py; git show main:scripts/sdlc.py | wc -l; git rev-parse main HEAD; git diff --numstat --diff-algorithm=histogram main -- scripts/sdlc.py; git diff --numstat --diff-algorithm=myers main -- scripts/sdlc.py; git config --get diff.algorithm
Exit: 1
Output:
    41:559-    24	1	tests/test_sdlc.py
    AGENTS.md: OK
    docs/CONTRIBUTING.md: OK
    scripts/ci_reading.py: OK
    scripts/sdlc.py: OK
    scripts/updates.py: OK
    scripts/upstream.py: OK
    tests/test_base_ci.py: OK
    tests/test_modules.py: OK
    tests/test_sdlc.py: OK
    tests/test_update.py: OK
    tests/test_upstream.py: OK
    tests/test_windows.py: OK
    tests/test_work_folder.py: OK
       11889 scripts/sdlc.py
       12635
    9397daea90d59ffe4ddc2407bd6e30a265a8ffa6
    b7b6a5cc24af5b63a069587d893ac5983530b6ab
    76	822	scripts/sdlc.py
    76	822	scripts/sdlc.py

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py update --installed
Exit: 0
Output:
    {
      "running": "1.13.0",
      "installed": null,
      "scope": null,
      "restart_first": null,
      "reason": "the plugin is read in place from a clone: its version is whatever the checkout holds"
    }

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py upstream
Exit: 0
Output:
    {
      "available": false,
      "why": "this is the plugin's own repo: file the bug here, with /sdlc:bug",
      "own_repo": true,
      "repo": "faeldon/sdlc",
      "login": null,
      "input": "<path-to-clone>/.git/sdlc-upstream-input.md",
      "new_issue_url": "https://github.com/faeldon/sdlc/issues/new"
    }

### Call 7

Command:
    git diff --numstat b7b6a5cc
Exit: 0
Output:
    9	7	AGENTS.md
    3	0	docs/CONTRIBUTING.md
    65	807	scripts/sdlc.py
    28	24	tests/test_base_ci.py
    155	1	tests/test_modules.py
    24	1	tests/test_sdlc.py
    30	27	tests/test_update.py
    58	48	tests/test_upstream.py
    11	0	tests/test_windows.py
    3	0	tests/test_work_folder.py

### Call 8

Command:
    git status --porcelain
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M scripts/sdlc.py
     M tests/test_base_ci.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/312-split-sdlc-py/
    ?? scripts/ci_reading.py
    ?? scripts/updates.py
    ?? scripts/upstream.py

### Call 9

Command:
    git log --stat --oneline b7b6a5cc..main
Exit: 0
Output:
     plugins/factory/agents/builder.md                  |   5 +-
     plugins/factory/scripts/landing.py                 |   9 +-
     skills/ship/factory.md                             |   8 +-
     templates/checks.md                                |   5 +-
     42 files changed, 2180 insertions(+), 32 deletions(-)
    57b8b385 File 2026-12-08-17
     .sdlc/work/inbox.md | 15 +++++++++++++++
     1 file changed, 15 insertions(+)
    dd9537a6 Retire 2026-11-22-47
     .sdlc/work/inbox.md | 6 ------
     1 file changed, 6 deletions(-)
    d7c9a45a Retire 2026-11-20-37
     .sdlc/work/inbox.md | 10 ----------
     1 file changed, 10 deletions(-)
    5dde159b Retire 2026-11-18-99
     .sdlc/work/inbox.md | 7 -------
     1 file changed, 7 deletions(-)
    c7f40854 File 2026-12-08-12
     .sdlc/work/inbox.md | 16 ++++++++++++++++
     1 file changed, 16 insertions(+)

### Call 10

Command:
    git diff -U1 b7b6a5cc main -- scripts/sdlc.py scripts/closing.py scripts/board.py
Exit: 0
Output:
    -            held = _take_place(fds, place)
    -            if held is not None and _short_of_memory():
    -                _slot_unlock(fds[held])
    -                held = None
    +            held, free = _take_place(fds, place)
    +            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
    +                time.sleep(SLOT_GRACE_POLL)
    +                continue
    +            # Behind the head, a free slot means memory is read too (317), as `gate_slot()` does.
    +            if (held is not None or free) and _short_of_memory():
    +                if held is not None:
    +                    _slot_unlock(fds[held])
    +                    held = None
                     if time.monotonic() - start >= wait:
    @@ -3748,5 +3755,2 @@ def _hand_slot(
                     continue
    -            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
    -                time.sleep(SLOT_GRACE_POLL)
    -                continue
                 if held is None:

