# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7625a6e4-abfb-4f8f-ade2-374ca7ea8470
Task: review

### Call 1

Command:
    cd .sdlc/work/260-card-stop-one-line && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    ## Open questions

    - Should a stopped card's state line also link `runs/stopped.md`, or is the fold enough?
    - Is a parked card (waiting on a host's resource) neutral like mending, or does it need you once
      its deadline nears?
    # Decisions

    - [ ] D1 (builder round 1, default): A stopped card's one red line is the existing `needs you: stopped: <way>` from `needs_of()`, with the way-on sentence (`rerun /sdlc-factory:build NNN, …`) left on its `next:` line, rather than a second r
      - OPTION: keep the `needs you:` line as the one red line — one red line, the same words `status` prints; the rerun command is on `next:`, not on the red line
      - OPTION: replace that line's text on the board with `stopped.next` — the command sits in red, but the board and `status` then word the need differently
      - WHY: the intent asks for one red line, and `needs_of()` is the single rule both the board and `status` read
    - [ ] D2 (builder round 1, default): Open question 1: the fold is enough, with no link to `runs/stopped.md` on the card, since the drawer already lists that file. Going ahead unless told otherwise.
      - OPTION: fold only — no second clickable thing on the card
      - OPTION: add a link — one click to the record, but a second interactive control beside the card's button
      - WHY: the fold shows every problem word for word, and the record is one click away in the drawer
    - [ ] D3 (builder round 1, default): Open question 2: a park stays neutral until its deadline; past it, `needs_of()` already makes it a red `parked past its deadline` need. Going ahead unless told otherwise.
      - OPTION: as now — red only once the person can act
      - OPTION: red as the deadline nears — earlier warning, but red for something not yet the person's
      - WHY: the intent keeps red for what sits under Needs you

### Call 2

Command:
    git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)..HEAD | tail -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/260-card-stop-one-line && cat .sdlc/work/260-card-stop-one-line/build/round-1.gate.md | head -20; git status --short; git diff HEAD --stat; git log --oneline -3
Exit: 0
Output:
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
     M docs/REFERENCE.md
     M scripts/board.html
     M tests/fixtures/board/build.sh
     M tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/260-card-stop-one-line/
    ?? tests/fixtures/board/changes/013-draft-rename/
     docs/REFERENCE.md                                  |  8 ++-
     scripts/board.html                                 | 77 ++++++++++++++++++--
     tests/fixtures/board/build.sh                      |  8 ++-
     .../board/changes/006-draft-purge/runs/stopped.md  |  4 +-
     tests/test_board.py                                | 16 ++++-
     tests/test_board_browser.py                        | 84 ++++++++++++++++++++++
     6 files changed, 184 insertions(+), 13 deletions(-)
    b34d2ff File 2026-12-04-34
    e56491c Update 2026-12-04-4, 2026-12-04-5, 2026-12-04-20, 2026-12-04-21, 2026-12-04-22
    05f6478 File 2026-12-04-33

### Call 4

Command:
    git diff HEAD -- scripts/board.html; cat tests/fixtures/board/changes/013-draft-rename/runs/* 2>/dev/null | head -30
Exit: 0
Output:
    +    if (back) back.focus();
    +  }
       if (held && !open) {
         const back = document.querySelector(`[data-change="${CSS.escape(held)}"]`);
         if (back) back.focus();
    s-builder
    STEP: mend
    ROUND: 1
    LIMIT: 3
    REVIEWERS:
    SINCE: @NOW@
    ROLE: builder
    STOPPED: mend
    NEXT: rerun /sdlc-factory:build 013, or /sdlc:ship 013

    A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 013 asks an agent again, once, for the reply in its shape; if that reply still lacks it, ship it by hand with /sdlc:ship 013.

    - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_rename.py; uv run --group dev ruff check src/rename.py; uv run --group dev ruff format --check src/rename.py; git diff --stat`, whose last run in the session failed
    - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_rename.py; uv run --group dev ruff check src/rename.py; uv run --group dev ruff format --check src/rename.py; git diff --stat` again under its slice 2, with the same
    - PROBLEM: build/round-1.md has no ## Evidence line for `uv run --group dev pytest -q tests/test_drafts.py::test_a_long_name_is_kept`, which its report says passed

### Call 5

Command:
    uv run --group dev pytest tests/test_board.py tests/test_board_browser.py -q -k "stop or mend or fold or red" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........s..................s.......................................... [ 85%]
    ............                                                             [100%]
    82 passed, 2 skipped, 315 deselected in 78.45s (0:01:18)

### Call 6

Command:
    grep -n '"mending"\|mending' scripts/board.py | head; grep -n "skip" tests/test_board_browser.py | head -5
Exit: 0
Output:
    14:it, but for a `mend` stop its supervisor is mending (`factory_records.mending()`,
    105:    "mend": "mending",
    407:        entry["mending"] = (
    409:                 lambda: sdlc.factory_records.mending(folder), None)
    606:    after), labelled `mending <role>`, its time running since the mend started, with no typical
    615:         "label": f"mending {role}" if i == at else n}
    882:            # A stop its supervisor is mending (233): the person waits, unless its session ended.
    884:                f"the factory is mending the {mend['role']}: wait for it, or "
    3:script declares or imports it. Without the library or its Chromium the test skips, saying which, so
    60:    sync_api = pytest.importorskip(
    70:            pytest.skip(f"Chromium isn't installed: {INSTALL}")

