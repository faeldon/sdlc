# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6f807b1c-c860-48e4-af98-6c1076f76928
Task: review

### Call 1

Command:
    cd .sdlc/work/455-board-reads-at-a-glance && ls && cat intent.md && ls build reviews 2>/dev/null; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    ## opened_at lives beside OPENED_FORMAT

    The move of one function from `closing.py` into `sdlc.py` (455 R9): only moving it back fails it.

    ```sh
    grep -q '^def opened_at(text: str) -> datetime | None:' scripts/sdlc.py && ! grep -q '^def opened_at' scripts/closing.py && grep -q 'sdlc\.opened_at(text)' scripts/closing.py
    ```

    ## The docs say the board's new words

    The reference's board paragraphs and the feature map's Landing line (455 R31): only putting the old
    words back fails it.

    ```sh
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'its base branch and the live status line' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '8 of 10 slots in use (gate 7' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep
    ```
    c34bb15e Update 2026-12-19-9, 2026-12-19-10, 2026-12-19-11, 2026-12-19-12
    2482880b Update 2026-12-19-7, 2026-12-19-8, 2026-12-19-12
    81109921 File 2026-12-19-5, 2026-12-19-6, 2026-12-19-7, 2026-12-19-8, 2026-12-19-9, 2026-12-19-10, 2026-12-19-11, 2026-12-19-12, 2026-12-19-13

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/455-board-reads-at-a-glance && cat .sdlc/work/455-board-reads-at-a-glance/build/round-1.directed.md; grep -n "paused\|lands after\|depends_on" scripts/board.html | head -30; grep -n "R1\b\|^R1\|^1\." .sdlc/work/455-board-reads-at-a-glance/spec.md | head
Exit: 0
Output:
    DIRECTED: R1
    285:.step.paused { border-color: var(--stop); border-style: dashed; color: var(--stop); }
    745:const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ", todo: "" };
    1249:// when they land, any other hold asks then, and a change kept only by its `depends_on:` lands after.
    1251:  if (!(c.held && c.held.length)) return "lands after";
    1252:  return c.held_approves ? "paused · starts when they land" : "paused · asks when they land";
    28:1. R1. `next_up()` returns `startable`. It counts the ideas and bugs whose state is `ready`, plus the open nits of any cost, leaving out every id in its `taken_ids` (a seed draft's ids, and a nit an open change takes in). It never counts
    198:- **The register is one `next_up()` call, reshaped and never ranked again.** The narrower count is computed inside `next_up()` (R1), so `register()` still only reshapes. `status`'s Themes line and the drawer still show every entry.

### Call 3

Command:
    sed -n 1240,1300p scripts/board.html; grep -n "waitTag\|\"held\"\|'held'" scripts/board.html | head; grep -rn "starts when they land\|lands after" tests docs | head
Exit: 0
Output:
    let lastInstructions = "";
    let changes = [];
    let shown = null;
    function render(st) {
      shown = st;
      $("repo").textContent = st.repo;
      document.title = `${st.repo} · board`;
      // The collapse switch is this repo's, read once its id is known.
      if (collapseKey === null) {
        collapseKey = `${COLLAPSE_KEY}${st.repo_id || ""}`;
        collapsedAll = stored(collapseKey) === "1";
    tests/test_board.py:5235:                                        "019 waits on 005, 007 lands after"]  # fmt: skip
    tests/test_board.py:5520:        "018 waits on 005 lands after 3d", "019 waits on 005 lands after 2m"
    tests/test_board.py:5529:    or `depends_on`: a hold whose yes approved the run starts when they land, any other hold
    tests/test_board.py:5530:    asks, and a change waiting only on its `depends_on:` lands after them."""
    tests/test_board.py:5541:        "018 waits on 005 paused · starts when they land 2h 5m",
    tests/test_board.py:5543:        "020 waits on 005, 007 lands after",
    tests/test_land.py:4881:    """270 R5: an `inbox-commit` lands after the train's check and before close's merge, so close
    docs/REFERENCE.md:1261:waits on 005`, then why in plain words (`paused · starts when they land` for a build held on an
    docs/REFERENCE.md:1262:approving yes, `paused · asks when they land` for any other hold, `lands after` for a

### Call 4

Command:
    uv run --group dev pytest tests/test_board.py -q -n 2 -k "wait" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...ssss.ssssssss.........s.s......                                       [100%]
    20 passed, 14 skipped in 2.66s

### Call 5

Command:
    grep -q '^def opened_at(text: str) -> datetime | None:' scripts/sdlc.py && ! grep -q '^def opened_at' scripts/closing.py && grep -q 'sdlc\.opened_at(text)' scripts/closing.py; echo $?
Exit: 0
Output:
    0

### Call 6

Command:
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'its base branch and the live status line' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '8 of 10 slots in use (gate 7' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'every ready or waiting idea and bug' && grep -F -- '- **`Landing`**:' docs/FEATURES.md | grep -qF 'being shipped'; echo $?
Exit: 0
Output:
    0

