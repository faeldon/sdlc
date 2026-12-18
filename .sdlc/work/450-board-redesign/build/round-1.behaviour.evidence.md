# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f6905e20-9ade-4dc3-91c8-b4f3d7fc2d9f
Task: review

### Call 1

Command:
    cd .sdlc/work/450-board-redesign && ls . build reviews 2>/dev/null; cat intent.md | head -80; cat checks.md
Exit: 0
Output:
    readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) &&
    features=$(tr -s '[:space:]' ' ' < docs/FEATURES.md) &&
    ! printf '%s' "$ref" | grep -qF "the board's last column" &&
    printf '%s' "$ref" | grep -qF 'attention band' &&
    printf '%s' "$ref" | grep -qF 'Machine strip' &&
    printf '%s' "$ref" | grep -qF 'collapse switch' &&
    printf '%s' "$ref" | grep -qF 'theme switch' &&
    printf '%s' "$ref" | grep -qF '`Ready to build`' &&
    printf '%s' "$ref" | grep -qF '`Needs a decision`' &&
    printf '%s' "$ref" | grep -qF 'Its files are grouped' &&
    printf '%s' "$ref" | grep -qF '`FAIL→PASS`' &&
    printf '%s' "$machine" | grep -qF "The board's Machine strip" &&
    printf '%s' "$machine" | grep -qF 'Waiting on others' &&
    printf '%s' "$machine" | grep -qF 'Gate queue · N' &&
    printf '%s' "$readme" | grep -qF 'Machine strip' &&
    printf '%s' "$readme" | grep -qF 'Waiting on others' &&
    ! printf '%s' "$readme" | grep -qF 'the board shows it as a strip' &&
    printf '%s' "$features" | grep -qF '**`attention band`**' &&
    printf '%s' "$features" | grep -qF '**`Machine strip`**'
    ```

### Call 2

Command:
    cd .sdlc/work/450-board-redesign && cat build/round-1.gate.md | head -30; git status --short | head; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    (eval):cd:1: no such file or directory: .sdlc/work/450-board-redesign
     M ../../../docs/FEATURES.md
     M ../../../docs/REFERENCE.md
     M ../../../plugins/factory/MACHINE.md
     M ../../../plugins/factory/README.md
     M ../../../scripts/board.html
     M ../../../scripts/board.py
     M ../../../scripts/factory_records.py
     M ../../../tests/fixtures/board/build.sh
     M ../../../tests/test_board.py
     M ../../../tests/test_board_browser.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/450-board-redesign && head -20 .sdlc/work/450-board-redesign/build/round-1.gate.md; grep -n "^## \|^- R[0-9]*\|^R[0-9]*" .sdlc/work/450-board-redesign/spec.md | head -60
Exit: 0
Output:
    Command: ./check.sh --round
    Scope: round
    Build: b754b0de623c428c
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 464.4
    Waited: 452.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    16:## Requirements
    121:## Design
    141:## Contracts touched
    152:## Alternatives rejected
    164:## Verification

### Call 4

Command:
    sed -n 1,60p .sdlc/work/450-board-redesign/spec.md; sed -n 164,200p .sdlc/work/450-board-redesign/spec.md; ls tests | grep -i board
Exit: 0
Output:
       Every column is a `section.col` with `id="col-<key>"`, which keeps `.col` on the page for the UI reviewers' screenshots. Check: a `tests/test_board_browser.py` test asserts the seven sections' `aria-label`s in that order at 1280px and at
    7. R7. **Machine strip.** `#gate-queue` is one row whenever `st.machine` is present. Each part is built by `h()`:
       - **Slots, memory and CPU** (`machineLine(m)`, kept under that name so change 449's edit has one place to land): a meter of `m.slots` cells. Each cell is filled by the kind holding it (`by_kind`), with a class that is not a column key. B
       - **Gate queue:** one row per ticket: place, change, kind, cause (`CAUSE_WORDS`) and waited. The weight, level and dependents go in the row's `title`.
       - **Waiting on others:** one row per card with a non-empty `waits_on` or a `held`: `<id> waits on <ids>`, then `depends_on`, or `held` when held. Its next step goes in the `title`. The section is absent when no card waits.

       Check: a `tests/test_board.py` node test runs `machineLine()` and `gateQueue()` on stand-in states with and without `load` and `cores`. It asserts `cpu 11.7/10` in the first and no `cpu` in the second, and checks the queue row's text and
    8. R8. **Cards.**
    ## Verification

    - `./check.sh` is green. It covers ruff, the formatter, the whole suite with the R1–R15 tests, and `claude plugin validate --strict`. The browser tests run there when Chromium is installed (`uv run --group dev playwright install --only-shel
    - `uv run --group dev pytest tests/test_board.py tests/test_board_browser.py tests/test_modules.py tests/test_stalled.py tests/test_feature_map.py -q` passes, with no browser test skipped on a machine with Chromium.
    - `sh -c "$(sed -n '/^## Board docs/,/^## /p' checks.md | sed -n '/^```sh/,/^```/p' | sed '1d;$d')"` exits 0, or `/sdlc:ship` and the landing's `accept` rerun the section.
    - The person's checks, which no requirement rests on:
      - The factory's `ui` and `ux` passes read the fixture's screenshots (`[ui] shoot`, waiting for `.col`). They should show the attention band with a stalled card, the strip with a Waiting on others row, a card with `plan:` and the clock, an
      - Serve the fixture (`tests/fixtures/board/serve.sh`) and look at it in light and dark, collapsed and expanded, at desktop and phone width. Check the seeds drawer's three pills, Copy, and the change drawer's folded rounds. Record what it
      - Once change 449 is on the base, the strip shows `cpu <load>/<cores>`. Whichever of 448, 449 and this change lands second carries the other's `board.html` lines over.

    test_board_browser.py
    test_board.py

### Call 5

Command:
    uv run --group dev pytest tests/test_board.py tests/test_board_browser.py tests/test_modules.py tests/test_stalled.py tests/test_feature_map.py -q -n 2 --dist worksteal 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ......................................................................ss [ 19%]
    s.........ss..................................s.sssssssss..s............ [ 29%]
    ............s......................................ss.........ss.....s.. [ 38%]
    .......ss..............ss......sssssssss..s................sssss.ss..s.. [ 48%]
    ....sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s.............. [ 58%]
    ........................................................................ [ 67%]
    ........................................................................ [ 77%]
    ........................................................................ [ 87%]
    ........................................................................ [ 96%]
    .......................                                                  [100%]
    675 passed, 68 skipped in 103.99s (0:01:43)

### Call 6

Command:
    for p in "attention band" "Machine strip" "collapse switch" "theme switch" '`Ready to build`' '`Needs a decision`' "Its files are grouped" '`FAIL→PASS`' "the board's last column"; do echo "$p: $(tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF -- "$p")"; done
    for p in "The board's Machine strip" "Waiting on others" "Gate queue · N"; do echo "M $p: $(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md | grep -cF -- "$p")"; done
    for p in "Machine strip" "Waiting on others" "the board shows it as a strip"; do echo "R $p: $(tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF -- "$p")"; done
    for p in '**`attention band`**' '**`Machine strip`**'; do echo "F $p: $(grep -cF -- "$p" docs/FEATURES.md)"; done; python3 -c "import playwright" 2>&1 | tail -1
Exit: 0
Output:
    attention band: 1
    Machine strip: 1
    collapse switch: 1
    theme switch: 1
    `Ready to build`: 1
    `Needs a decision`: 1
    Its files are grouped: 1
    `FAIL→PASS`: 1
    the board's last column: 0
    M The board's Machine strip: 1
    M Waiting on others: 1
    M Gate queue · N: 1
    R Machine strip: 1
    R Waiting on others: 1
    R the board shows it as a strip: 0
    F **`attention band`**: 1
    F **`Machine strip`**: 1
    ModuleNotFoundError: No module named 'playwright'

## Run 2

Session: f60820ad-0acd-47f5-bf43-16aa79410188
Task: mend
Replaced: 733d7b3421c5b4b1

### Call 1

Command:
    ls .sdlc/work/450-board-redesign .sdlc/work/450-board-redesign/build .sdlc/work/450-board-redesign/reviews 2>&1 | head -50; git log --oneline -3
Exit: 0
Output:
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/450-board-redesign/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/450-board-redesign/reviews:
    round-1
    324a348e File 2026-12-18-19
    4689c952 File 2026-12-18-18
    c434d591 File 2026-12-18-17

### Call 2

Command:
    ls tests/fixtures/board; sed -n 1,60p tests/test_board_browser.py; cat .sdlc/work/450-board-redesign/decisions.md | head -40
Exit: 0
Output:
            server.server_close()


    # Decisions

    - [ ] D1 (builder round 1, default): The footer clock reads `run <dur>` (`run 2h 14m`) rather than a bare duration. Going ahead with `run <dur>` unless told otherwise.
      - OPTION: `run <dur>` — says what the time measures beside the cost; four more characters
      - OPTION: bare `dur(run.elapsed)` — the spec's literal text; a lone `2h 14m` is ambiguous beside the step's own timing
      - WHY: the card already shows the current step's elapsed time, so an unlabelled duration reads as that
      - REASON: spec
    - [ ] D2 (builder round 1, default): A collapsed card with no needs, live step, badge, clock or cost shows an empty line under its title, rather than a stand-in pill. Going ahead with the empty line unless told otherwise.
      - OPTION: empty line — follows R8 ("the first of these the card has"); the top row and title still say what it is
      - OPTION: a stand-in pill (its stage) — never blank, but adds a pill source R8 doesn't list
      - WHY: R8 lists the pill's sources exhaustively
      - REASON: spec
    - [ ] D3 (builder round 1, default): The gate-ran text (`./check.sh: …, exit 0`) stays in the card's top row after the badges, where it was, rather than moving into the card's body. Going ahead unless told otherwise.
      - OPTION: top row after the badges — the badge's meaning stays beside the badge
      - OPTION: into the body — a shorter top row, but the badge and what it ran come apart
      - WHY: the comment on it says it is there so the gate badge never claims more than the gate ran
      - REASON: spec

### Call 3

Command:
    python3 -c "import playwright"
Exit: 1
Output:
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
    ModuleNotFoundError: No module named 'playwright'

### Call 4

Command:
    SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest tests/test_board_browser.py -q -rs -n 0
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 73.15s (0:01:13)

### Call 5

Command:
    cd /tmp && d=$(mktemp -d) && sh <path-to-clone>/.claude/worktrees/450-board-redesign/tests/fixtures/board/build.sh <path-to-clone>/.claude/worktrees/450-board-redesign/tests/fixtures/board/changes "$d/drafts" >/dev/null 2>&1; uv run --quiet --script <path-to-clone>/.claude/worktrees/450-board-redesign/scripts/sdlc.py --help >/dev/null 2>&1; echo $d; ls $d/drafts | head
Exit: 0
Output:
    <tmp>/tmp.VEZat7Drca
    README.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/450-board-redesign

### Call 6

Command:
    SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest tests/test_board.py tests/test_modules.py tests/test_stalled.py tests/test_feature_map.py -q -n 0
Exit: 0
Output:
    ........................................................................ [  9%]
    .....sss.........ss..................................s.sssssssss..s..... [ 19%]
    ..................s......................................ss.........ss.. [ 29%]
    ...s.........ss..............ss......sssssssss..s................sssss.s [ 39%]
    s..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s........ [ 49%]
    ........................................................................ [ 59%]
    ........................................................................ [ 69%]
    ........................................................................ [ 79%]
    ........................................................................ [ 89%]
    ........................................................................ [ 98%]
    ........                                                                 [100%]
    660 passed, 68 skipped in 122.32s (0:02:02)

### Call 7

Command:
    grep -c -e "attention band" -e "Machine strip" -e "collapse switch" -e "theme switch" -e "Its files are grouped" docs/REFERENCE.md; grep -c "Waiting on others" plugins/factory/MACHINE.md plugins/factory/README.md; grep -c -e "last column" docs/REFERENCE.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 8

Command:
    grep -c -e "attention band" -e "Machine strip" -e "collapse switch" -e "theme switch" -e "Its files are grouped" docs/REFERENCE.md
Exit: 0
Output:
    7

