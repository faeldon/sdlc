# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 428aee7d-2d62-476a-88f1-01ba044018a9
Task: review

### Call 1

Command:
    cd .sdlc/work/457-one-action-row-and-drawer-head && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
    Verdict: FAIL
    Command: ./check.sh --round
    Scope: round
    Build: cf2dd6b10801c1dd
    Exit: 1
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 267.9
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 35%]
        ........................................................................ [ 36%]
        ........................................................................ [ 37%]
        ........................................................................ [ 38%]
    7ab5f3ff Close 456-answers-built-before-landing
    6b74a86a Answers are built before landing, and the landing never edits code
    d09130b2 File 2026-12-19-16

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/457-one-action-row-and-drawer-head && grep -n "^## Attempt\|^Verdict\|^Scope" .sdlc/work/457-one-action-row-and-drawer-head/build/round-1.gate.md; git status --short | head -20; sed -n 80,140p .sdlc/work/457-one-action-row-and-drawer-head/spec.md; grep -c "actionRow\|yoursSection" scripts/board.html; grep -n "def yours" scripts/board.py
Exit: 0
Output:
    `openDrawer()` only places what `drawerHead(c)` and `yoursSection(c)` return: the number and pills in `#d-meta`, the title in `#d-title`, the row with the size line and foot under it, and the issue link in `#d-links` with Raw's class. `#d-n

    `dur()` (R15) gains a day unit above 24 hours: `${d}d ${h}h`, dropping minutes as hours drop seconds. `age()` is untouched.

    **Edge cases.**
    - A card whose `intent.md` won't read: its problems put it in Needs you, the row reads `fix its N problems`, and Yours lists them.
    - A mend under way, a running patch round, a landing in flight or a ship under way short of its question: the column is not one of the three, so there is no row.
    - Ship at its question: Needs you, `answer ship's question`.
    - A train with no loop running: Needs you, with `needs_of()`'s own words.
    - A hand-built card with a red gate stays in Building, so no row. Its `gate red` badge stays.

    **Boundaries.** The change always derives the row from fields `_entry()` already read, and builds every node with `h()`/`svgEl()`. It would ask first before changing `needs_of()`, `column()`, `answered()`, `next_action()`'s commands or `sta

    ## Contracts touched

    - **The board writes nothing and serves `127.0.0.1` alone** (AGENTS.md, *The board*). No route, write or lock is added. `yours()` reads the card dict only.
    - **Every node is built with `textContent`, never from a string of HTML** (AGENTS.md; `board.html`'s header comment). The row, section, head and link are built by `h()`, and their icons by `icon()`/`svgEl()` from fixed `ICONS` strings. R9's
    - **`column()`, `needs_of()` and `answered()` are the one rule the board and `status` share** (AGENTS.md, *The board*). They are read and not changed, and `sdlc.py` is not edited (R7). `status` prints `needs_of()`'s words as it does today.
    5
    717:def yours(entry: dict) -> dict | None:

### Call 3

Command:
    uv run --group dev pytest tests/test_board.py -q -n 2 -k "row or yours or drawer or action or says_what or long_duration or path_badge or hover" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................                                     [100%]
    36 passed in 28.67s

### Call 4

Command:
    grep -n "Yours section\|action row" docs/REFERENCE.md docs/FEATURES.md | head; grep -n "needs you:\` line\|escalated: answered\|\`next:\` line" docs/REFERENCE.md docs/FEATURES.md scripts/board.py | head
Exit: 0
Output:
    docs/REFERENCE.md:1040:A card that waits on the person (under Needs you, Stalled or Ready) says so in one action row
    docs/REFERENCE.md:1054:both read it. A click on the row opens the drawer at its Yours section: the row's needs in full,
    docs/REFERENCE.md:1068:its title, its action row and one line: a pill (its live step, else its first badge), then its
    docs/REFERENCE.md:1130:action row, its problems and its way on in the drawer's Yours section. Red is kept for what needs
    docs/REFERENCE.md:1152:(`landing stopped at <step>`), its reasons in the drawer's Yours section, and names the way
    docs/REFERENCE.md:1201:or `by hand` and its column (`needs you`), then its title, then the card's own action row, only
    docs/REFERENCE.md:1203:opens the change's issue in a new tab when it has one. Under the head come the Yours section and
    docs/FEATURES.md:174:- **`card`**: one change in its column, its state its left stripe: its size and when it was opened, and, while it waits on the person, one action row under its title, a state icon, what it waits on and an approval-path
    docs/FEATURES.md:176:- **`drawer`**: the panel a card opens, headed by the change's number, its mode and column as pills, its title and the card's own action row, size line and foot, with a button to its GitHub issue; then its Yours section
    docs/REFERENCE.md:987:line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. Each

### Call 5

Command:
    sed -n 983,989p docs/REFERENCE.md; sh -c 'echo' >/dev/null; grep -n "needs you:" scripts/board.html | head
Exit: 0
Output:
    read-only, writing nothing and running no `factory.py`.

    `status` ends with `■ Needs you`, which on the board leads the attention band at the top of the
    page: each change waiting on the person, its
    line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. Each
    open deploy comes first, a line of its own and not a change, in close's words for it
    (`land_deploy`, in *Configuration*), and counts in the section's total. The

### Call 6

Command:
    uv run --group dev pytest tests/test_board_browser.py -q -n 2 -k "yours or drawer or collapse or fold or stop" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 29.63s

