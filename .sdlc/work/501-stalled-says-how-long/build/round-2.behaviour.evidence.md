# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 69a2a6ae-7670-4271-9fde-16df9b23ee5f
Task: review

### Call 1

Command:
    git grep -n -i "stalled" -- skills/status/SKILL.md; git grep -n "since HH:MM" 
Exit: 0
Output:
    skills/status/SKILL.md:3:description: Report the current state of this repo's change pipeline (.sdlc/work/ — what's open, at what stage, what's stalled) and recommend the single next action with the command to run. Use when the human asks w
    skills/status/SKILL.md:59:**`■ Stalled`, when it shows, sits just above it**: each factory change left idle at a step its
    skills/status/SKILL.md:60:supervisor owes, with nothing running on it, and under it `stalled at <step> for <n> minutes:
    skills/status/SKILL.md:141:**Required artifacts by tier** — a change missing one of these is stalled, whatever its stage says:
    docs/REFERENCE.md:1044:for a park past its deadline, and `stopped: mending the <role> since HH:MM with no reply: rerun

### Call 2

Command:
    ls .sdlc/work/501-stalled-says-how-long; cat .sdlc/work/501-stalled-says-how-long/checks.md 2>/dev/null
Exit: 1
Output:
    build
    intent.md
    plan.md
    reviews
    runs

### Call 3

Command:
    sed -n 55,66p skills/status/SKILL.md; git grep -n "for {.*} minutes\|minutes: " scripts/sdlc.py | head; grep -n "stalled" tests/*.py | head -20
Exit: 0
Output:
    tests/test_board_browser.py:65:        "playwright.sync_api", reason="playwright isn't installed: uv sync --group dev"
    tests/test_board_browser.py:74:            pytest.skip(f"Chromium isn't installed: {INSTALL}")
    tests/test_board_browser.py:361:KEYS = ["needs-you", "stalled", "planned", "designing", "building", "ready", "landing"]
    tests/test_board_browser.py:404:    assert all(counts[key] for key in ("needs-you", "stalled")), counts
    tests/test_board_browser.py:426:            f"Needs you {needing} · Stalled {counts['stalled']}"
    tests/test_board_browser.py:431:        assert classes == sorted(classes, key=lambda c: "stalled" in c), "Needs you, then Stalled"
    tests/test_board_browser.py:432:        assert sum("stalled" in c for c in classes) == counts["stalled"], classes
    tests/test_board_browser.py:439:        flow = sum(n for key, n in counts.items() if key not in ("needs-you", "stalled"))
    tests/test_board_browser.py:451:    """455 R10, R13: with nothing needing the person and nothing stalled, the band is its heading
    tests/test_board_browser.py:458:      st.changes = st.changes.filter((c) => c.column !== "needs-you" && c.column !== "stalled"
    tests/test_board.py:1374:def test_needs_you_and_stalled_lead_at_every_width() -> None:
    tests/test_board.py:1378:    Needs you's cards, then Stalled's, quiet when both are 0; no `col-stalled`, and both header
    tests/test_board.py:1384:    assert 'const ATTENTION = ["needs-you", "stalled"];' in script, "Needs you, then Stalled"
    tests/test_board.py:1391:    assert 'id: "col-needs-you"' in render and "col-stalled" not in script
    tests/test_board.py:1392:    assert "`Needs you ${needing.length} · Stalled ${stalled.length}`" in render
    tests/test_board.py:1394:    assert f"{gallery}...stalled.map(card)]" in render
    tests/test_board.py:1973:    assert columns == {"planned", "designing", "building", "ready", "landing", "stalled",
    tests/test_board.py:2296:        # 435 R11: whether it is stalled at a step its supervisor owes.
    tests/test_board.py:2297:        gained = {"needs", "answered", "column", "mend_running", "stalled"}
    tests/test_board.py:2317:    stalled or `next:` line, no problems fold and no `escalated: answered` badge, and their CSS

### Call 4

Command:
    git grep -n "stalled at" -- scripts plugins | head
Exit: 0
Output:
    scripts/board.py:796:        *([f"stalled at {stall['step']} for {idle}"] if stall else []),
    scripts/sdlc.py:14224:                f"{indent}stalled at {st['step']} for {idle_for(st['since'], a.get('now'))}: "

### Call 5

Command:
    grep -n "def idle_for" -A12 scripts/sdlc.py | head -30
Exit: 0
Output:
    6923:def idle_for(since: str | None, now: str | None) -> str:
    6924-    """How long a stall has sat (501), from its `since` to the reading's `now`, both stamps as
    6925-    `stalled_of()` reads them: `25 minutes`, `2 hours` past the hour, `3 days` past the day,
    6926-    singular at one; `an unknown time` when either won't read. `status`'s Stalled line and the
    6927-    board's `yours()` both say it, so the two read one answer. It reads no clock."""
    6928-    fmt = "%Y-%m-%dT%H:%M:%SZ"
    6929-    try:
    6930-        seconds = (datetime.strptime(now, fmt) - datetime.strptime(since, fmt)).total_seconds()
    6931-    except (TypeError, ValueError):
    6932-        return "an unknown time"
    6933-    minutes = max(int(seconds // 60), 0)
    6934-    count, unit = (
    6935-        (minutes, "minute")

