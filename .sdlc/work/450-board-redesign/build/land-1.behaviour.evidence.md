# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f2f81940-22e7-4853-8dc6-8535fe6ab79a
Task: land-review

### Call 1

Command:
    ls .sdlc/work/450-board-redesign .sdlc/work/450-board-redesign/build; git diff --stat fabe36cbcc94db96a4e235951947a5ba2282c7aa...HEAD | tail -20
Exit: 0
Output:
     docs/FEATURES.md                                   |    4 +-
     docs/REFERENCE.md                                  |   56 +-
     plugins/factory/MACHINE.md                         |   30 +-
     plugins/factory/README.md                          |   19 +-
     scripts/board.html                                 |  698 ++++-
     scripts/board.py                                   |   52 +-
     scripts/factory_records.py                         |  105 +
     tests/fixtures/board/build.sh                      |   21 +-
     .../board/changes/005-draft-sharing/plan.md        |   29 +
     .../changes/014-draft-notify/build/round-1.gate.md |   22 +
     .../board/changes/017-draft-sort/build/round-1.md  |    1 +
     .../board/changes/017-draft-sort/intent.md         |   29 +
     .../changes/017-draft-sort/runs/builder.sessions   |    1 +
     .../board/changes/017-draft-sort/runs/owed.md      |    5 +
     .../board/changes/018-draft-undo/intent.md         |   29 +
     .../board/changes/018-draft-undo/runs/held.md      |    2 +
     tests/test_board.py                                |  329 ++-
     tests/test_board_browser.py                        |  250 +-
     tests/test_modules.py                              |   22 +
     65 files changed, 6384 insertions(+), 189 deletions(-)

### Call 2

Command:
    uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_board_browser.py tests/test_modules.py 2>&1 | tail -8
Exit: 0
Output:
    s.....sss..s....sss..s...sss..s..sss..s..ss..s..s....................... [ 40%]
    ........................................................................ [ 50%]
    .............................................................sss........ [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    ....................................................................     [100%]
    648 passed, 68 skipped in 122.75s (0:02:02)

### Call 3

Command:
    git grep -c '^<<<<<<<\|^>>>>>>>' HEAD -- scripts docs tests plugins | head; uv run --quiet --script scripts/sdlc.py board --help 2>&1 | head -15; grep -n "skip" tests/test_board_browser.py | head -5
Exit: 0
Output:
    usage: sdlc.py board [-h] [--port PORT]

    options:
      -h, --help   show this help message and exit
      --port PORT
    6:imports it. Without the library or its Chromium the test skips, saying which, so
    63:    sync_api = pytest.importorskip(
    73:            pytest.skip(f"Chromium isn't installed: {INSTALL}")
    316:    ).stdout.strip())  # fmt: skip

### Call 4

Command:
    which node && python3 -c "
    import re;s=open('scripts/board.html').read();m=re.findall(r'<script>(.*?)</script>',s,re.S);open('/tmp/b450.js','w').write(m[-1])" && node --check /tmp/b450.js && echo ok
Exit: 0
Output:
    <home>/.nvm/versions/node/v20.0.0/bin/node
    ok

### Call 5

Command:
    grep -n -i -o 'attention band\|machine strip\|collapse switch\|theme switch\|files are grouped\|FAIL→PASS\|waiting on others\|gate queue · n\|last column' docs/REFERENCE.md plugins/factory/MACHINE.md plugins/factory/README.md docs/FEATURES.md | sort | uniq -c | head -40
Exit: 0
Output:
       1 docs/FEATURES.md:172:attention band
       1 docs/FEATURES.md:173:Machine strip
       1 docs/FEATURES.md:173:waiting on others
       1 docs/REFERENCE.md:1033:attention band
       1 docs/REFERENCE.md:1037:collapse switch
       1 docs/REFERENCE.md:1040:theme switch
       1 docs/REFERENCE.md:1041:collapse switch
       1 docs/REFERENCE.md:1157:files are grouped
       1 docs/REFERENCE.md:1161:FAIL→PASS
       1 docs/REFERENCE.md:1225:Machine strip
       1 docs/REFERENCE.md:1232:Waiting on others
       1 docs/REFERENCE.md:978:attention band
       1 plugins/factory/MACHINE.md:119:Gate queue · N
       1 plugins/factory/MACHINE.md:124:Waiting on others
       1 plugins/factory/MACHINE.md:97:Machine strip
       1 plugins/factory/README.md:358:machine strip
       1 plugins/factory/README.md:473:Machine strip
       1 plugins/factory/README.md:484:Waiting on others

