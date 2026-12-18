# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 51641d6e-207b-4d71-8e66-48f889d4ffef
Task: land-review

### Call 1

Command:
    cd .sdlc/work/438-keep-the-memo-across-ref-reads && ls && cat intent.md | head -60 && cat checks.md 2>/dev/null; git diff --stat 84a3654e37cfa282c0ab9991718104824440fd34...HEAD
Exit: 0
Output:
     .../reviews/round-1/docs.md                        |   8 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  51 ++
     .../runs/machine-waits.jsonl                       |  29 +
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/factory.py                 |  80 ++-
     scripts/retro.py                                   |  19 +-
     scripts/sdlc.py                                    |  69 ++-
     tests/test_factory_edits.py                        |  19 +
     tests/test_factory_eval.py                         |  52 ++
     tests/test_retro.py                                |  40 ++
     tests/test_supervisor.py                           |  20 +
     31 files changed, 1629 insertions(+), 19 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/438-keep-the-memo-across-ref-reads && sed -n 60,103p .sdlc/work/438-keep-the-memo-across-ref-reads/intent.md; git diff 84a3654e37cfa282c0ab9991718104824440fd34...HEAD -- plugins/factory/scripts/factory.py scripts/retro.py
Exit: 75
Output:
    438-keep-the-memo-across-ref-reads: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/438-keep-the-memo-across-ref-reads && sed -n 60,103p .sdlc/work/438-keep-the-memo-across-ref-reads/intent.md; git diff 84a3654e37cfa282c0ab9991718104824440fd34...HEAD -- plugins/factory/scripts/factory.py scripts/retro.py
Exit: 0
Output:
    -def _lookback(home: Path, trunk: str) -> tuple[list[dict], list[tuple[str, list]], set | None]:
    +def _lookback(
    +    home: Path, trunk: str, sized: dict[str, list] | None = None
    +) -> tuple[list[dict], list[tuple[str, list]], set | None]:
         """The last `ARCH_LOOKBACK` closed changes, past the boundary, oldest first; each one's name
         and numstat rows; and every path on the base branch, None when the listing fails. Read once,
    -    for the architecture pass and the pruning pass both."""
    +    for the architecture pass and the pruning pass both. A change in `sized`, the window's own
    +    rows by name, takes them from there; only the rest are read (438)."""
    +    sized = sized or {}
         recent = sdlc.closed_changes(home, None, trunk, read=False)[-ARCH_LOOKBACK:]
    -    rows = [(rec["name"], _change_rows(home, rec)[1]) for rec in recent]
    +    rows = [
    +        (rec["name"], sized[rec["name"]] if rec["name"] in sized else _change_rows(home, rec)[1])
    +        for rec in recent
    +    ]
         # Quoted as numstat quotes its paths (git's default), so the two compare.
         listed = sdlc._git(home, "ls-tree", "-r", "--name-only", trunk)
         return recent, rows, None if listed is None else set(listed.splitlines())

### Call 4

Command:
    grep -n '"rows"' scripts/retro.py | head -20; grep -n "def _change_rows" -A12 scripts/retro.py | head -30
Exit: 0
Output:
    1169:            if c["rows"]
    2745:        if row["rows"] is not None:
    2751:                for r in row["rows"]
    2795:            for r in card["rows"]
    3190:        for x in r["rows"]
    3192:    chains = "".join(f"\n- {' → '.join(run)}" for run in c["rows"])
    3220:            for r in block["rows"]
    4934:def _change_rows(home: Path, rec: dict) -> tuple[str | None, list]:
    4935-    """A closed change's numstat rows: its whole branch from where it started, or, with no start,
    4936-    its last commit alone. The start comes first, None when it couldn't be found."""
    4937-    base = sdlc._change_base(home, rec["name"], rec["sha"], rec["close_sha"])
    4938-    if base:
    4939-        numstat = sdlc._git(home, "diff", "--numstat", "--no-renames", base, rec["sha"]) or ""
    4940-    else:
    4941-        numstat = (
    4942-            sdlc._git(home, "diff-tree", "--no-commit-id", "--numstat", "-r", rec["sha"]) or ""
    4943-        )
    4944-    return base, indicators.numstat_rows(numstat)
    4945-
    4946-

### Call 5

Command:
    sed -n 4835,4865p scripts/retro.py; grep -n "def report_figures" -A3 scripts/retro.py | head; grep -n '"rows":' scripts/retro.py | sed -n 1,40p | grep -n "36[0-9][0-9]\|37[0-9][0-9]"
Exit: 0
Output:
        a = sdlc.analyze(home, today)
        ideas = [
            i
            for i in sdlc.inbox_entries(home)
            if not (sdlc.is_building(i) or sdlc.is_nit(i) or sdlc.is_bug(i))
        ]
        direction = sdlc.direction_items(sdlc._direction_text(home, cfg))
        open_names = [f"{r['id']}-{r['slug']}" for r in a["open"]]
        direction["milestones"] = sdlc._milestone_verdicts(home, direction["items"], open_names, trunk)
        doc = sdlc.product_doc(home, cfg)
        product = (
            None if doc is None else _product(home, cfg, doc, changes, a["open"], direction, bases)
        )
        lookback = _lookback(home, trunk, f["rows"]) if trunk else None
    3636:def report_figures(home: Path, cfg: dict, today: date, *, surface: bool) -> dict:
    3637-    """The figures the report shows, and `retro()` gives, worked out once for the window since the
    3638-    last retrospective, so the two never disagree: each closed change's start (`bases`), its rows
    3639-    and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
    3:3620:    return {"rows": rows, "since": w["since"]}
    4:3686:        "since": since, "changes": changes, "dropped": dropped, "bases": bases, "rows": rows,

### Call 6

Command:
    sed -n 3640,3665p scripts/retro.py
Exit: 75
Output:
    438-keep-the-memo-across-ref-reads: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 7

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_factory_eval.py tests/test_retro.py tests/test_factory_edits.py tests/test_supervisor.py -k "git_class or memo or lookback or unlink or tell or instruct or repeat" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 53%]
    ...............................................................          [100%]
    135 passed in 55.35s

### Call 8

Command:
    sed -n 3640,3665p scripts/retro.py
Exit: 0
Output:
        its `problems`, which `retro()` pops; `problems` here are what the passes found. Read-only."""
        trunk = cfg["git"]["base"]
        since = sdlc.last_retrospective(home, trunk)
        changes = sdlc.closed_changes(home, since["sha"] if since else None, trunk)
        bases: dict[str, str | None] = {}
        rows: dict[str, list] = {}
        paths: dict[str, list[str]] = {}
        for rec in changes:
            # A change ships as one commit or several, and its size is all of them: its branch from
            # where it started. Without that start, the last commit still says what it touched.
            bases[rec["name"]], rows[rec["name"]] = _change_rows(home, rec)
            paths[rec["name"]] = [path for path, _, _ in rows[rec["name"]]]
            rec["days_open"] = sdlc._days_between(rec["created"], rec["close_date"])
        dropped = sdlc.dropped_changes(home, since["sha"] if since else None, trunk)
        autonomy, unread = _autonomy(home, changes)
        spec = spec_view(home, changes)
        previous = _previous_window(home, trunk, since)
        diffs = _diffs(home, changes, bases)
        rework, questions, unnamed = _rework(home, trunk, changes, bases, diffs)
        bugs = bugs_retro(home, cfg, since, changes, today)

## Run 2

Session: 80add323-dde6-4a6a-8e63-9775534bf5c4
Task: land-mend
Replaced: 5f5016b701fb20d1

### Call 1

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_factory_eval.py tests/test_retro.py tests/test_factory_edits.py tests/test_supervisor.py -k "git_class or memo or lookback or unlink or tell or instruct or repeat"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 53%]
    ...............................................................          [100%]
    135 passed in 18.90s

### Call 2

Command:
    git diff --stat 84a3654e37cfa282c0ab9991718104824440fd34...HEAD
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 3

Command:
    git diff --stat 84a3654e37cfa282c0ab9991718104824440fd34...HEAD
Exit: 0
Output:
     .../reviews/round-1/docs.md                        |   8 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  51 ++
     .../runs/machine-waits.jsonl                       |  29 +
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/factory.py                 |  80 ++-
     scripts/retro.py                                   |  19 +-
     scripts/sdlc.py                                    |  69 ++-
     tests/test_factory_edits.py                        |  19 +
     tests/test_factory_eval.py                         |  52 ++
     tests/test_retro.py                                |  40 ++
     tests/test_supervisor.py                           |  20 +
     31 files changed, 1629 insertions(+), 19 deletions(-)

