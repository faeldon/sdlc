# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 260cf067-8558-40fe-9afd-2baa2462d2a9
Task: build

### Call 1

Command:
    ls .sdlc/work/447-an-empty-serves-list-reads-as-no-line && cat .sdlc/work/447-an-empty-serves-list-reads-as-no-line/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    447-an-empty-serves-list-reads-as-no-line: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/447-an-empty-serves-list-reads-as-no-line
Exit: 0
Output:
    intent.md
    runs

### Call 3

Command:
    ls -R .sdlc/work/447-an-empty-serves-list-reads-as-no-line/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    ?? .sdlc/work/447-an-empty-serves-list-reads-as-no-line/
    c434d591 File 2026-12-18-17
    7c065437 File 2026-12-18-16
    37143e97 Close 444-scratch-repos-survive-a-busy-machine

### Call 4

Command:
    grep -n "serves" scripts/sdlc.py | head -80; echo ---; grep -n "serves" scripts/retro.py | head -40
Exit: 0
Output:
    8380:    rec["serves"] = frontmatter_list(text, "serves")
    9850:# with the outcomes it serves, `- G1. … (O1, O3)`; a milestone has a `Serves:` line beside its
    9925:                "serves": [],
    9928:                item["serves"] = _goal_cites(item["title"])
    9945:            goal[0]["serves"] = _goal_cites(goal[1])
    9961:            current["serves"] = SERVES_ID_RE.findall(s[1])
    10079:    one's `id`, `name`, `title` and `serves`, and a milestone's `seeds`, the register ids its
    10094:        row = {k: item[k] for k in ("id", "name", "title", "serves")}
    13903:        # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
    ---
    358:    (`unlinked`, no `serves:` line, kept apart from a deliberate `none`) or say `none`, and those
    359:    by their seeds' themes; the open outcomes nothing serves; the open changes still naming one a
    366:        for o in rec["serves"] or []:
    375:        for o in r.get("serves") or []:
    385:        "unlinked": [c["name"] for c in changes if c["serves"] is None],
    386:        "none": [c["name"] for c in changes if c["serves"] == ["none"]],
    411:        for ref in item["serves"]:
    414:                cited = goals[ref]["serves"] if ref in goals else []
    424:            "serves": item["serves"], "reaches": reaches, "why": why,
    449:        if rec["serves"] != ["none"]:

### Call 5

Command:
    sed -n 1540,1612p scripts/sdlc.py; echo ----; sed -n 1680,1715p scripts/sdlc.py; echo ---; sed -n 8340,8390p scripts/sdlc.py; echo ---; grep -n "def frontmatter_list" -A30 scripts/sdlc.py
Exit: 0
Output:
    1818-
    1819-
    1820-def reworks(text: str) -> list[str]:
    1821-    """The ids on an intent's `reworks:` line, the earlier changes it fixes, read as
    1822-    `depends_on:` is."""
    1823-    return frontmatter_list(text, "reworks") or []
    1824-
    1825-
    1826-def open_questions(body: str) -> int:
    1827-    """Bullets under `## Open questions` that aren't struck through. Closing a question means
    1828-    striking it and saying how it went (`- ~~Question?~~ Resolved: ...`), as the intent template
    1829-    prompts, so one closed in prose alone still counts: read the number as a ceiling."""
    1830-    count, inside = 0, False
    1831-    for line in body.splitlines():
    1832-        if line.startswith("## "):
    1833-            inside = line.startswith("## Open questions")
    1834-        elif inside and line.startswith("- ") and not line.startswith("- ~~"):
    1835-            count += 1
    1836-    return count
    1837-

### Call 6

Command:
    grep -rn '"serves"' scripts/board.py scripts/factory_records.py scripts/closing.py scripts/metrics.py scripts/indicators.py plugins/factory/scripts/*.py | head -30; echo ---; grep -n "def serving_clause" -A20 plugins/factory/scripts/factory.py; echo ---; sed -n 350,390p scripts/retro.py; sed -n 440,455p scripts/retro.py; echo ---; grep -n "def _frontmatter_entry" -A30 scripts/sdlc.py
Exit: 0
Output:
    1788-        rest = (rest[: cut[0]] if cut else rest).strip()
    1789-        if rest.startswith("["):
    1790-            inner = rest[1 : rest.rfind("]")] if "]" in rest else rest[1:]
    1791-            bounds = [-1, *_outside_quotes(inner, ","), len(inner)]
    1792-            parts = [_value(inner[a + 1 : b]) for a, b in zip(bounds, bounds[1:], strict=False)]
    1793-            return True, [p for p in parts if p]
    1794-        if rest:
    1795-            return False, [_value(rest)]
    1796-        items = []
    1797-        for following in lines[i + 1 :]:
    1798-            m = re.match(r"\s*-\s*(.*)$", following)
    1799-            if not m:
    1800-                break
    1801-            if value := _value(m.group(1)):
    1802-                items.append(value)
    1803-        return bool(items), items
    1804-    return None
    1805-
    1806-
    1807-def frontmatter_list(text: str, key: str) -> list[str] | None:

### Call 7

Command:
    grep -rn "serves: empty\|serves_errors\|serving_clause\|serves: \[\]\|serves: missing\|\"unlinked\"\|\[\"unlinked\"\]" tests/ | head -40
Exit: 0
Output:
    tests/test_retro.py:1637:    assert product["unlinked"] == ["002-b"] and product["none"] == ["003-c"]
    tests/test_sdlc.py:2392:        ("[]", "plan", "serves: empty"),
    tests/test_output_checks.py:132:    ("serves: [O1]\n", "", "serves", "serves: missing, and the repo has a product doc"),
    tests/test_output_checks.py:181:        "⚠  042-keep-drafts/intent.md: serves: missing, and the repo has a product doc. "
    tests/test_output_checks.py:304:    assert "serves: missing, and the repo has a product doc" in err
    tests/test_factory_seed.py:547:    serving = factory.serving_clause("[O3]", OUTCOMES)
    tests/test_factory_seed.py:575:    assert factory.serving_clause("none", OUTCOMES) == "serving no outcome"
    tests/test_factory_seed.py:576:    assert factory.serving_clause("", OUTCOMES) == "serving no outcome", "410 R4: no line is none"
    tests/test_factory_seed.py:577:    assert factory.serving_clause("[O1, O3]", OUTCOMES) == (
    tests/test_factory_seed.py:580:    assert factory.serving_clause("[O3]", None) is None, "no product doc: no clause"

### Call 8

Command:
    sed -n 2360,2440p tests/test_sdlc.py; echo ----; sed -n 110,200p tests/test_output_checks.py; echo ---; sed -n 1595,1640p tests/test_retro.py
Exit: 0
Output:
    def test_each_change_says_what_it_serves_and_what_should_move(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _product(root)
        _close(root, "001-a", intent=_serving("001-a", "[O1, O3]", "- **Moves O1, O3:** setups up\n"))
        _close(root, "002-b", intent=_serving("002-b", None))
        _close(root, "003-c", intent=_serving("003-c", "none"))
        out = _retro(root)
        a = out["changes"][0]
        assert a["serves"] == ["O1", "O3"]
        assert a["moves"] == [{"ids": ["O1", "O3"], "text": "setups up"}]
        product = out["product"]
        assert product["outcomes"]["O1"] == {
            "closed": [{"change": "001-a", "release": None, "moves": ["setups up"]}], "open": [],
        }  # fmt: skip
        assert "O2" not in product["outcomes"], "only open outcomes are scored"
        assert product["unlinked"] == ["002-b"] and product["none"] == ["003-c"]
        assert product["unserved"] == []
        assert product["next_ids"] == {"O": "O4"}

### Call 9

Command:
    sed -n 2440,2470p tests/test_sdlc.py; grep -n "^def _fm\b\|^def _fm(" -A15 tests/test_sdlc.py | head -30
Exit: 0
Output:
        register.write_text(ideas, encoding="utf-8")
        _git(root, "add", "--", ".sdlc/work/inbox.md")
        _git(root, "commit", "-q", "-m", "a register")
        d = _change(root, "001-reopen-drafts", _fm(stage="build", impact="patch", idea=idea))
    208:def _fm(**kw) -> str:
    209-    base = {
    210-        "id": "001",
    211-        "slug": "x",
    212-        "tier": 1,
    213-        "stage": "plan",
    214-        "created": "2026-10-01",
    215-        "updated": "2026-10-01",
    216-        "origin": "self",
    217-    }
    218-    base.update(kw)
    219-    lines = "\n".join(f"{k}: {v}" for k, v in base.items() if v is not None)
    220-    # A body the output checks (428) pass: written sections, a Tier 1's Approach included.
    221-    return (
    222-        f"---\n{lines}\n---\n\n# 001 — Written prose here, at length.\n\n## Problem\n\n"
    223-        "Body text.\n\n## Outcome\n\nIt holds.\n\n## Approach\n\nPlainly.\n"

### Call 10

Command:
    grep -n "^def _change" -A25 tests/test_output_checks.py | head -40
Exit: 0
Output:
    100-    text = INTENT.format(tier=tier, stage=stage) + (APPROACH if tier == 1 else "")
    101-    (folder / "intent.md").write_text(text, "utf-8", newline="\n")
    102-    if tier == 2:
    103-        (folder / "spec.md").write_text(SPEC, "utf-8", newline="\n")
    104-        (folder / "plan.md").write_text(PLAN, "utf-8", newline="\n")
    105-    return folder
    106-
    107-
    108-def _edit(folder: Path, name: str, old: str, new: str) -> None:
    109-    path = folder / name
    110-    text = path.read_text(encoding="utf-8")
    111-    assert old in text
    112-    path.write_text(text.replace(old, new, 1), "utf-8", newline="\n")
    113-
    114-
    115-def _gaps(folder: Path, at: str = "ship") -> list[tuple[str, str]]:
    116-    return [(g["field"], g["detail"]) for g in sdlc.artifact_gaps(folder, folder, at)]
    117-
    118-
    119-# ---------------------------------------------------------------- R1: the intent

### Call 11

Command:
    sed -n 570,582p tests/test_factory_seed.py
Exit: 0
Output:
            f"Open {IDEA} as Tier 1 change NNN-keep-drafts (NNN if still free when created), "
            "found in a host, in a new worktree and branch off main, and run the factory on it"
        ), q
        assert "GitHub" not in q and "spec" not in q.split("run the factory")[0]
        assert q.endswith("(yes / edit the intent / change the tier / no)")
        assert factory.serving_clause("none", OUTCOMES) == "serving no outcome"
        assert factory.serving_clause("", OUTCOMES) == "serving no outcome", "410 R4: no line is none"
        assert factory.serving_clause("[O1, O3]", OUTCOMES) == (
            "serving O1 (First closed change) and O3 (Few stops)"
        )
        assert factory.serving_clause("[O3]", None) is None, "no product doc: no clause"

### Call 12

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 13

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py -k "serves" tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py 2>&1 | tail -30
Exit: 0
Output:
            _close(root, "002-b", intent=_serving("002-b", ""))
            product = _retro(root)["product"]
    >       assert product["unlinked"] == ["001-a", "002-b"] and product["none"] == []
    E       AssertionError: assert ([] == ['001-a', '002-b']
    E
    E         Right contains 2 more items, first extra item: '001-a'
    E         Use -v to get more diff)

    tests/test_retro.py:1649: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_with_a_product_doc_every_open_change_says_what_it_serves[[]-plan-None]
    FAILED tests/test_sdlc.py::test_with_a_product_doc_every_open_change_says_what_it_serves[-plan-None]
    FAILED tests/test_sdlc.py::test_an_empty_serves_line_is_no_line_at_build[[]]
    FAILED tests/test_sdlc.py::test_an_empty_serves_line_is_no_line_at_build[] - ...
    FAILED tests/test_sdlc.py::test_an_empty_serves_line_with_no_product_doc_is_no_error[[]]
    FAILED tests/test_sdlc.py::test_an_empty_serves_line_with_no_product_doc_is_no_error[]
    FAILED tests/test_output_checks.py::test_an_empty_serves_line_is_the_missing_lines_gap[serves: []\n]
    FAILED tests/test_output_checks.py::test_an_empty_serves_line_is_the_missing_lines_gap[serves:\n]
    FAILED tests/test_retro.py::test_an_empty_serves_line_counts_as_unlinked - As...
    9 failed, 22 passed, 822 deselected in 42.21s

### Call 14

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_output_checks.py::test_an_empty_serves_line_is_the_missing_lines_gap" "tests/test_sdlc.py::test_an_empty_serves_line_is_no_line_at_build" 2>&1 | grep -E "^E " | head -12
Exit: 0
Output:
    E       AssertionError: assert [('serves', '...oc, or none')] == [('serves', '...product doc')]
    E
    E         At index 0 diff: ('serves', 'serves: empty; name the outcomes this serves from the product doc, or none') != ('serves', 'serves: missing, and the repo has a product doc')
    E         Use -v to get more diff
    E       AssertionError: assert [('serves', '...oc, or none')] == [('serves', '...product doc')]
    E
    E         At index 0 diff: ('serves', 'serves: empty; name the outcomes this serves from the product doc, or none') != ('serves', 'serves: missing, and the repo has a product doc')
    E         Use -v to get more diff
    E       AssertionError: ['serves: empty; name the outcomes this serves from the product doc, or none']
    E       assert ([] is None)
    E       AssertionError: ['serves: empty; name the outcomes this serves from the product doc, or none']
    E       assert ([] is None)

### Call 15

Command:
    grep -rn "serves: empty\|serves: \[\]" --include=*.md --include=*.py . | grep -v "^./.sdlc/work/447-an-empty-serves-list-reads-as-no-line" | head
Exit: 0
Output:
    tests/test_retro.py:1643:    """447: `serves: []` and a bare `serves:` name no outcome, as no line, and are never `none`."""
    tests/test_output_checks.py:168:@pytest.mark.parametrize("empty", ["serves: []\n", "serves:\n"])
    tests/test_sdlc.py:2443:    """447: `serves: []` or a bare `serves:` on a building change reads as no line: no `serves`
    .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md:17:# 447 — An empty `serves: []` list reads as no `serves:` line
    .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md:21:An intent whose `serves:` line is an empty list (`serves: []`, or a bare `serves:`) is read as a
    .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md:22:problem: `serves_errors()` (`scripts/sdlc.py`) returns `serves: empty; name the outcomes this
    .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md:26:a host: a change built by the factory, whose intent an agent drafted by hand with `serves: []` to
    .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md:39:Without a product doc, `serves: []` is also refused as `serves: set, but there is no product
    .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md:44:- An intent's `serves: []`, or a bare `serves:` with no value, is read everywhere exactly as an
    .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md:63:It removes a problem, the `serves: empty` error, rather than adding a special case. One reader

### Call 16

Command:
    grep -rn "no \`serves:\` line\|serves:\` line" docs/ skills/ README.md | head
Exit: 0
Output:
    skills/spec/SKILL.md:118:outcomes it serves, or what should move for users, show the intent's new `serves:` line (open ids
    skills/setup/drafts.md:190:  Say that from then on each new intent proposes a `serves:` line, and a change with none reads as
    skills/intent/SKILL.md:146:outcomes say what the work is for. Propose the `serves:` line yourself, `serves: [O1]` or
    skills/intent/SKILL.md:322:the approved issue fields' lines, the `serves:` line, the `origin:` line, any `proposed: [I<n>]`
    skills/retro/SKILL.md:221:  `serves:` line, `none` the ones that serve no outcome on purpose, `unserved` the open outcomes

### Call 17

Command:
    sed -n 186,194p skills/setup/drafts.md; sed -n 218,224p skills/retro/SKILL.md; grep -n "serves" docs/REFERENCE.md | head
Exit: 0
Output:
      Say that from then on each new intent proposes a `serves:` line, and a change with none reads as
      serving no outcome, and add the `retro.evidence` commands to `.sdlc/config.toml`.
    - **Lightweight**: no product or project doc. Everything else above and below is drafted as it
      would be for a product, and every gate stays.
    - **`AGENTS.md` and `CLAUDE.md`**: when the repo has neither, write the guide as `AGENTS.md`, which
    - `product`: null with no product doc. Otherwise its outcomes by id (`items`, `problems`,
      `next_ids`), and `outcomes`: for each open one, the changes closed since `since` that serve it
      (with `release` and `moves`) and the open changes that do. `unlinked` are closed changes with no
      `serves:` line, `none` the ones that serve no outcome on purpose, `unserved` the open outcomes
      nothing serves, and `stale` the open changes naming an outcome already struck. `uncited` are the
      open goals and milestones whose `serves` reach no open outcome (a milestone through its goals
      too), each with what it `reaches` and `why`: `none` (it reaches no outcome), `closed` (only
    51:product = ".sdlc/PRODUCT.md"                # the default: users and outcomes every intent serves; off while absent
    577:  it stamps or stages anything: the intent's `origin:` (`host` or `self`), its `serves:` when the
    590:For example: `⚠  042-keep-drafts/intent.md: serves: missing, and the repo has a product doc.
    591:/sdlc:intent Step 1 — Interview (What it serves) supplies it.` A model that wrote the change
    981:**The board.** `/sdlc:dashboard` runs `sdlc.py board [--port N]` (5170 unless named), which serves
    1121:a port the OS picks, and prints it. A running board serves `board.py` and `sdlc.py` as they are
    1412:With a product doc, an open change's intent says what it serves: `serves: [O1]`, or
    1413:`serves: none` for a change that serves no outcome on purpose (a refactor, process work).

### Call 18

Command:
    sed -n 574,582p docs/REFERENCE.md; sed -n 1408,1425p docs/REFERENCE.md
Exit: 0
Output:
      numbered requirement under `## Requirements`; its `plan.md` once its stage owes one (from
      `build`), and always at ship, written, but while the factory is still writing it.
    `Revised → O5: <reason>`, never silently gone. Every open outcome needs a name, two or three words
    a person remembers: the skills show it beside the id, `O1 (Unaided setup)`, and `sdlc.py config`
    reports an open outcome without one. The rest of the doc is prose for people.

    With a product doc, an open change's intent says what it serves: `serves: [O1]`, or
    `serves: none` for a change that serves no outcome on purpose (a refactor, process work).
    `sdlc.py vet` reports an id the doc doesn't have; a change with no line reads as serving no
    outcome, as the factory's build question words it, and `retro` counts it apart from `none`, in
    `unlinked`. Each change is held to the product doc on its own branch, so a line on a change opened
    before the doc landed is checked against it only once the change rebases onto it. `/sdlc:intent` proposes the line in its draft, from the open outcomes only, and
    names them in its question, so the yes is the person's choice. Each one served gets a line in the
    intent's Outcome saying what should change for users if it works:
    `- **Moves O1:** setups finished rises above half`.

    `retro.evidence` names commands, run from the repo root by `sdlc.py retro` only (never by
    `vet`), that print what users did: counts and summaries, never anyone's personal data. Each gets
    60 seconds and its first 20,000 characters are kept; one that fails is reported, never fatal. The
    retrospective's product pass reads them beside what each change served and should have moved, and

### Call 19

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py -k "serves" tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py
Exit: 0
Output:
    ...............................                                          [100%]
    31 passed, 822 deselected in 4.36s

### Call 20

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    .........                                                                [100%]
    513 passed in 308.24s (0:05:08)

### Call 21

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_sdlc.py tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_sdlc.py tests/test_output_checks.py tests/test_retro.py tests/test_factory_seed.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

