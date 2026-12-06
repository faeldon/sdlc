# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fc644be4-3d72-473e-aaf4-ebdcdb6bec91
Task: review

### Call 1

Command:
    cd .sdlc/work/287-board-shows-the-register && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md; cat decisions.md 2>/dev/null | head -30; cat build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: cf1f17a45a6f7458
    Exit: 0
    Seconds: 315.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/287-board-shows-the-register && grep -n "R[0-9]*\b" .sdlc/work/287-board-shows-the-register/spec.md | head -40; git status --short | head -20; ls scripts/board.py
Exit: 0
Output:
    207:  them, and a behaviour test pins `seed_ids()` and `_seed_draft()` (R7). AGENTS.md's list of what
    214:  stays green (R9).
    258:- The new tests in R1–R9 are listed as passed.
     M AGENTS.md
     M README.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_modules.py
     M tests/test_sdlc.py
    ?? .sdlc/work/287-board-shows-the-register/
    ?? tests/fixtures/board/changes/inbox.md
    ?? tests/fixtures/board/changes/seed-entry.md
    ?? tests/fixtures/board/changes/seed-intent.md
    scripts/board.py

### Call 3

Command:
    uv run --group dev pytest tests/test_board.py tests/test_modules.py -q -k "register or seed" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed, 460 deselected in 39.32s

### Call 4

Command:
    grep -n "def main\|add_argument\|--state\|--json" scripts/board.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py board --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py board [-h] [--port PORT]

    options:
      -h, --help   show this help message and exit
      --port PORT

### Call 6

Command:
    (uv run --quiet --script scripts/sdlc.py board --port 5391 >/tmp/b287.log 2>&1 & echo $! >/tmp/b287.pid); for i in $(seq 20); do curl -s localhost:5391/state.json >/tmp/s287.json && break; sleep 1; done; python3 -I -c "
    import json;d=json.load(open('/tmp/s287.json'));print(d.get('register',{}).keys() if d.get('register') else None, d['register'].get('count') if d.get('register') else '', d.get('seed_drafts'))"; kill $(cat /tmp/b287.pid)
Exit: 0
Output:
    dict_keys(['count', 'groups', 'next']) 77 []

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py status --all 2>&1 | grep -ci "open seeds\|seeds" ; uv run --quiet --script scripts/sdlc.py status --all 2>&1 | head -12
Exit: 0
Output:
    4
    <path-to-clone>/.claude/worktrees/287-board-shows-the-register/.sdlc/work — 1 open, 2 total   today: 2026-12-07

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 1
        287  T2 build      1d  board-shows-the-register     intent plan spec  · behind main by 3: /sdlc:ship brings it up to date  · touched 1m ago
                                  287 — The board shows the register and the seeds being drafted

    ■ Ready: 0

## Run 2

Session: e8f62dda-d811-4797-8918-e698ce76b175
Task: mend

### Call 1

Command:
    cat .sdlc/work/287-board-shows-the-register/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/287-board-shows-the-register/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/287-board-shows-the-register/intent.md; ls .sdlc/work/287-board-shows-the-register; cat .sdlc/work/287-board-shows-the-register/checks.md
Exit: 1
Output:
    ## Constraints

    - One ranking: the board shows `status`'s, never its own.
    - Read-only: no write, and no file outside the seed folder and the register read.
    - A seed folder's text is untrusted (the person's draft, an agent's output): shown as text, never
      HTML.

    ## Open questions

    - ~~A seed card in the Designing column, or a band of its own above the columns?~~ Resolved: in
      Designing (spec R9).
    - ~~Does the seeds view replace the columns while open, or slide over them?~~ Resolved: it opens
      in the existing drawer, over the columns (spec R9).
    build
    intent.md
    plan.md
    reviews
    runs
    spec.md
    [31m[bat error][0m: '.sdlc/work/287-board-shows-the-register/checks.md': No such file or directory (os error 2)

### Call 3

Command:
    cat .sdlc/work/287-board-shows-the-register/spec.md; git status --short | head -30; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
     M tests/test_board_browser.py
     M tests/test_modules.py
     M tests/test_sdlc.py
    ?? .sdlc/work/287-board-shows-the-register/
    ?? tests/fixtures/board/changes/inbox.md
    ?? tests/fixtures/board/changes/seed-entry.md
    ?? tests/fixtures/board/changes/seed-intent.md
     AGENTS.md                     |  18 +--
     README.md                     |   2 +-
     docs/REFERENCE.md             |  14 ++-
     scripts/board.html            | 120 ++++++++++++++++++-
     scripts/board.py              |  26 ++++-
     scripts/factory_records.py    | 116 +++++++++++++++++-
     scripts/sdlc.py               |  18 ++-
     tests/fixtures/board/build.sh |  15 +++
     tests/test_board.py           | 266 +++++++++++++++++++++++++++++++++++++++++-
     tests/test_board_browser.py   |  34 ++++++
     tests/test_modules.py         |  94 +++++++++++++++
     tests/test_sdlc.py            |  28 +++++
     12 files changed, 726 insertions(+), 25 deletions(-)

### Call 4

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_modules.py tests/test_sdlc.py -k "register or seed or shared_name or carry_their_entry or writes_nothing or never_leaves or seeds_view" -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .......................................                                  [100%]
    39 passed in 14.57s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py status --all | head -30
Exit: 0
Output:
    ■ Ready: 0

    ■ Landing: 1
        265  autopilot-hands-back-held    → /sdlc:close 265

    ■ Unreleased: 49
        since v1.12.0 → 1.13.0 (minor)  /sdlc:release
        234  autopilot-first-run          none
        235  tests-robustness-nits        patch
        237  share-the-machine            minor
        239  subprocess-gates-skip-memory none
        238  retire-flag                  minor
        240  spec-failure-metrics         minor
        241  requirements-the-factory-checks minor
        242  recover-items-as-written     patch
        243  stage-only-own-edits         patch
        244  evidence-from-transcript     patch
        245  board-shows-what-runs        minor
        249  cited-part-of-a-command      patch

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import json,sys; d=json.load(sys.stdin); print(list(d)[:12])"
Exit: 0
Output:
    ['next_up', 'direction', 'outcomes']

### Call 7

Command:
    uv run --group dev pytest -q tests/test_board.py -k "page or state" -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...........ss.................s...................s..................... [ 32%]
    ...s........................ss.....sss...s...........s...s..ss.s...ss..s [ 65%]
    ....s.......ss......................s.s........s.ss.ss.................. [ 98%]
    ...                                                                      [100%]
    190 passed, 29 skipped in 6.95s

