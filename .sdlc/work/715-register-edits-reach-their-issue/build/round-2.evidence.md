# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 99663535-cbda-4f55-b510-4a556f2708db
Task: rework

### Call 1

Command:
    sed -n 1506,1514p docs/REFERENCE.md
Exit: 0
Output:
    opened if there is none. An idea or a bug whose `Issue:` line's first issue someone filed (open,
    carrying none of the register's labels, `sdlc` or `landed`, and holding no entry) is held on that
    issue itself instead: labelled first, then its entry posted, so no second issue is opened. An edit
    edits the comment in place, and the labels follow; an idea or a bug left under another title or
    kind has its issue's title and summary rewritten too, but on an issue someone filed or a change
    has taken, whose words are theirs. Retiring marks the comment retired, takes the
    seed label off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no
    nit). Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired
    or closed one's included; an id a teammate filed at the same moment is renamed to the next free

### Call 2

Command:
    sed -n 1508,1516p docs/REFERENCE.md | awk '{print length($0) ": " $0}'; git diff --stat
Exit: 0
Output:
    98: issue itself instead: labelled first, then its entry posted, so no second issue is opened. An edit
    95: edits the comment in place, and the labels follow; an idea or a bug left under another title or
    95: kind has its issue's title and summary rewritten too, except on an issue someone filed or one a
    98: change has taken, whose words are theirs. Retiring marks the comment retired, takes the seed label
    95: off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no nit).
    96: Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired or
    92: closed one's included; an id a teammate filed at the same moment is renamed to the next free
    96: one, and the report's `renamed` says so. Close files and retires a change's entries on GitHub in
    94: its `Close` step, which then holds no register path, and `/sdlc:intent <id>` (or the factory's
     docs/CONTRIBUTING.md          |   5 +-
     docs/REFERENCE.md             |  19 ++--
     scripts/register_github.py    |  81 ++++++++++++++--
     scripts/trackers/github.py    |   7 +-
     tests/test_register_github.py | 219 ++++++++++++++++++++++++++++++++++++++++++
     tests/test_register_move.py   |   3 +-
     6 files changed, 315 insertions(+), 19 deletions(-)

