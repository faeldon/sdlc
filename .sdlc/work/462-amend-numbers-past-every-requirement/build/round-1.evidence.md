# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4ccb6075-0b99-42e0-9313-eac754c9d354
Task: build

### Call 1

Command:
    ls .sdlc/work/462-*/ && cat .sdlc/work/462-*/intent.md .sdlc/work/462-*/spec.md .sdlc/work/462-*/plan.md; ls .sdlc/work/462-*/* 
Exit: 0
Output:
    intent.md
    runs
    (eval):1: no matches found: .sdlc/work/462-*/spec.md
    .sdlc/work/462-amend-numbers-past-every-requirement/intent.md

    .sdlc/work/462-amend-numbers-past-every-requirement/runs:
    builder.sessions
    machine-waits.jsonl
    session-start.jsonl

### Call 2

Command:
    cat .sdlc/work/462-*/intent.md; git log --oneline -3; git status --short
Exit: 0
Output:
    ## Adds or removes

    Adds nothing new: it widens the one count `amend_spec()` makes. Nothing underneath can be removed
    instead, since `requirement_items()` keeps its shape for `move_spec()` and `run_state.py`, which
    read only the items an agent or `move` writes.

    ## Approach

    In `amend_spec()`, take `k` from every `R(\d+)` id at the start of an item line in the
    `## Requirements` section (a list marker and bold allowed before it, any of `.`, `:`, `)` or a
    space after it), not only from `requirement_items()`; keep `requirement_items()` for where the new
    line goes and its prefix. Leave `REQ_ITEM_RE` and `requirement_items()` as they are, so `move`,
    `run_state.py`'s readers and the reviewers' requirement checks don't change. Add the tests beside
    the existing amend tests in `tests/test_factory_loop.py`. A rerun of `amend` still finds the line
    it added and adds nothing.
    36bcaa1c File 2026-12-19-19
    a36a09a6 Close 458-timed-out-checks-end-their-whole-tree
    1b4014ba A timed-out check ends its whole process tree, and no test waits on real memory
    ?? .sdlc/work/462-amend-numbers-past-every-requirement/

### Call 3

Command:
    grep -n "def amend_spec\|def requirement_items\|REQ_ITEM_RE\b" plugins/factory/scripts/*.py | head; grep -n "amend_spec\|def test.*amend" tests/test_factory_loop.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:427:REQ_ITEM_RE = re.compile(r"^(\s*(?:\d+\.\s+|[-*]\s+)?(\*\*)?(R\d+)\.(?(2)\*\*)?)\s*(.*)$")
    plugins/factory/scripts/factory.py:3313:def amend_spec(text: str, words: str, decision: str) -> tuple[str, str] | None:
    plugins/factory/scripts/factory.py:3336:def requirement_items(text: str) -> list[dict]:
    plugins/factory/scripts/factory.py:3348:        m = REQ_ITEM_RE.match(lines[i].rstrip("\r\n"))
    2586:def test_only_the_persons_answer_amends_the_spec(tmp_path, ledger, amends) -> None:
    2596:def test_a_decided_amendment_names_the_amend_step(tmp_path, capsys) -> None:
    2622:def test_amend_adds_one_numbered_requirement_and_nothing_else(tmp_path, capsys) -> None:
    2650:def test_amend_rerun_adds_nothing(tmp_path, capsys) -> None:
    2661:def test_amend_refuses_autopilots_line_and_tier_1(tmp_path, capsys) -> None:

### Call 4

Command:
    sed -n 420,432p plugins/factory/scripts/factory.py; sed -n 3290,3380p plugins/factory/scripts/factory.py; sed -n 2540,2700p tests/test_factory_loop.py
Exit: 0
Output:
        [
            ("- PERSON: [before build] run the admin deploy, the maintainer",
             "run the admin deploy, the maintainer", True),
            ("- PERSON: [Before Build] R4: create the tables, the admin",
             "R4: create the tables, the admin", True),
            ("- PERSON: [ before   build ] make the tables, the admin",
             "make the tables, the admin", True),
            ("- PERSON: `[before build]` R4: make the tables, the admin",
             "R4: make the tables, the admin", True),
            ("- PERSON: [BEFORE BUILD]  upload the key, the person",
             "upload the key, the person", True),
            ("- PERSON: R4: make the tables [before build], the admin",
             "R4: make the tables [before build], the admin", False),
            ("- PERSON: R4: upload the logo, the person", "R4: upload the logo, the person", False),
        ],
    )  # fmt: skip
    def test_the_before_build_marker_is_read_right_after_person(line, step, before) -> None:
        """448 R15: `[before build]` right after `- PERSON:`, any case, any run of spaces inside, with
        or without one pair of backticks, marks the step; anywhere else it is the step's own text."""
        assert factory.person_step(line) == (step, before)

### Call 5

Command:
    grep -n "^MOVE_SPEC" -A 25 tests/test_factory_loop.py
Exit: 0
Output:
    1748-    "## Design\n\nA table.\n\n## Verification\n\n```bash\n./check.sh\n```\n\n"
    1749-    "## Alternatives rejected\n\nNone.\n"
    1750-)
    1751-MOVED_SPEC = (
    1752-    "---\nid: 008\nkind: spec\n---\n\n# 008 — keep drafts · spec\n\n## Requirements\n\n"
    1753-    "R1. Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.\n\n"
    1754-    "R2. Moved to Verification by D1: the person checks it, not the factory.\n"
    1755-    "R3. A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.\n\n"
    1756-    "## Design\n\nA table.\n\n## Verification\n\n```bash\n./check.sh\n```\n\n"
    1757-    "- R2 (moved by D1), the person's to check: The drafts list reads well on a phone, judged by "
    1758-    "eye at 375 pixels wide.\n\n"
    1759-    "## Alternatives rejected\n\nNone.\n"
    1760-)
    1761-
    1762-
    1763-@pytest.mark.portable
    1764-def test_a_requirement_ends_at_a_heading() -> None:
    1765-    """Nit 2026-12-04-6: an item ends at a heading line of any level, as `requirement_items()`
    1766-    says, even with no blank line before it; a `#` that opens no heading is the item's text."""
    1767-    spec = MOVE_SPEC.replace(

### Call 6

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k amend_numbers_past 2>&1 | tail -8
Exit: 0
Output:
    tests/test_factory_loop.py:2667: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_amend_numbers_past_every_requirement[bold]
    FAILED tests/test_factory_loop.py::test_amend_numbers_past_every_requirement[colon]
    FAILED tests/test_factory_loop.py::test_amend_numbers_past_every_requirement[parenthesised]
    FAILED tests/test_factory_loop.py::test_amend_numbers_past_every_requirement[every-shape]
    FAILED tests/test_factory_loop.py::test_amend_numbers_past_every_requirement[highest-not-last]
    5 failed, 180 deselected in 1.29s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "amend_numbers_past and bold" 2>&1 | grep -E "^E" | head -5
Exit: 75
Output:
    462-amend-numbers-past-every-requirement: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 8

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "amend_numbers_past and bold" 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       AssertionError: ('---
    E         id: 008
    E         kind: spec
    E         ---
    E

### Call 9

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "amend or move or requirement"
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed, 147 deselected in 7.59s

### Call 10

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_loop.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_loop.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 11

Command:
    grep -rn "REQ_ITEM_RE\|HEADING_LINE_RE" --include=*.py . | grep -v "^./plugins/factory/scripts/factory.py" | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:427:REQ_ITEM_RE = re.compile(r"^(\s*(?:\d+\.\s+|[-*]\s+)?(\*\*)?(R\d+)\.(?(2)\*\*)?)\s*(.*)$")
    plugins/factory/scripts/factory.py:431:HEADING_LINE_RE = re.compile(r"^ {0,3}#{1,6}(?:\s|$)")
    plugins/factory/scripts/factory.py:3333:    while at < end and lines[at].strip() and not HEADING_LINE_RE.match(lines[at]):
    plugins/factory/scripts/factory.py:3353:        m = REQ_ITEM_RE.match(lines[i].rstrip("\r\n"))
    plugins/factory/scripts/factory.py:3361:            and not (ITEM_START_RE.match(lines[j]) or HEADING_LINE_RE.match(lines[j]))
    scripts/metrics.py:2127:REQ_ITEM_RE = re.compile(r"^\s*(?:[-*+]\s+)?(?:\*\*)?R(\d+)[.:)]")
    scripts/metrics.py:2162:    return items(REQ_ITEM_RE) or items(REQ_PLAIN_RE)

### Call 12

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "amend or move or requirement"
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed, 147 deselected in 8.11s

