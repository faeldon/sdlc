# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 89026e3e-656b-4159-8d45-02e2edc2139a
Task: rework

### Call 1

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def _open_change(root: Path, name: str, title: str, proposed: str = "") -> None:
        """An open change's folder in the main checkout, its intent naming `proposed`."""''',
    '''def _open_change(
        root: Path, name: str, title: str, proposed: str = "", stage: str = "build"
    ) -> None:
        """An open change's folder in the main checkout, at `stage`, its intent naming `proposed`."""''')
    rep('''        f"---\\nid: {nid}\\nslug: {slug}\\ntier: 1\\nstage: build\\ncreated: 2026-10-11\\n"''',
    '''        f"---\\nid: {nid}\\nslug: {slug}\\ntier: 1\\nstage: {stage}\\ncreated: 2026-10-11\\n"''')
    rep('''def test_a_matching_title_is_a_question_not_a_count(tmp_path: Path) -> None:''',
    '''def test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop(tmp_path: Path) -> None:
        """341 R5's order: a built change naming the proposal is `done` whatever a dropped change or
        the doc now says; an open change at `stage: dropped` reads as dropped (D2); a change that
        names the proposal and shares its title is never a `same_title` question."""
        root = _repo(tmp_path)
        then = (
            "# Direction\\n\\n## Proposed intents\\n\\n- I1. Named twice\\n- I2. Struck dropped\\n"
            "- I3. Gone\\n- I4. Given up\\n- I5. Same title\\n"
        )
        _retrospective(root, "2026-10-10", then, "# Inbox\\n\\n")
        _close(root, "001-named-twice", proposed="[I1]", closed="2026-10-12")
        _drop(root, "002-also-named", proposed="[I1]", dropped="2026-10-13")
        _close(root, "003-struck-dropped", proposed="[I2]", closed="2026-10-14")
        _close(root, "004-gone", proposed="[I3]", closed="2026-10-15")
        (root / ".sdlc" / "DIRECTION.md").write_text(
            "# Direction\\n\\n## Proposed intents\\n\\n- I1. Named twice\\n"
            "- ~~I2. Struck dropped~~ Dropped: changed our mind\\n- I4. Given up\\n- I5. Same title\\n",
            encoding="utf-8",
        )
        _git(root, "commit", "-q", "-am", "Strike the intents")
        _open_change(root, "005-given-up", "Given up", proposed="[I4]", stage="dropped")
        _open_change(root, "006-same-title", "Same title", proposed="[I5]")
        rows = _retro(root)["follow_through"]["intents"]["rows"]
        assert [(r["id"], r["verdict"], r.get("change")) for r in rows] == [
            ("I1", "done", "001-named-twice"),
            ("I2", "done", "003-struck-dropped"),
            ("I3", "done", "004-gone"),
            ("I4", "dropped", "005-given-up"),
            ("I5", "done", "006-same-title"),
        ]
        assert not any("same_title" in r for r in rows), rows


    def test_a_matching_title_is_a_question_not_a_count(tmp_path: Path) -> None:''')
    rep('''        ("# Direction\\n\\n## Proposed intents\\n\\nNone this time.\\n", 0),
        ],
    )''',
    '''        ("# Direction\\n\\n## Proposed intents\\n\\nNone this time.\\n", 0),
            ("# Direction\\n\\n- I1. Keep drafts\\n", 1),
        ],
    )''')
    rep('''    else:
            assert ft["intents"]["n"] == 0 and said == []''',
    '''    else:
            assert ft["intents"]["n"] == intents and said == []
            assert len(ft["intents"]["rows"]) == intents''')
    rep('''    assert "intent titles aren't recorded" not in window''',
    '''    assert "intent titles aren't recorded" not in window


    def test_the_report_counts_the_proposed_intents(tmp_path: Path) -> None:
        """341 R9: a retrospective that recorded proposals gives `intents <d> of <n>` in the Value
        text."""
        root = _repo(tmp_path)
        then = "# Direction\\n\\n## Proposed intents\\n\\n- I1. Keep drafts\\n- I2. Share drafts\\n"
        _retrospective(root, "2026-10-01", then, "# Inbox\\n\\n")
        _close(root, "001-keep-drafts", proposed="[I1]", closed="2026-10-02")
        text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        window = " ".join(_part(text, "Scorecard").split())
        assert (
            "Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 0 "
            "of 0, milestones 0 of 0 and intents 1 of 2." in window
        ), window''')
    p.write_text(s)

    p = Path("tests/test_skills.py")
    s = p.read_text()
    old = '''    assert "an `I<n>` id that isn't open there" in steps["0"]'''
    assert s.count(old) == 1
    s = s.replace(old, '''    assert "On an `I<n>` id that isn't open there (struck, gone, or never written), name it and stop" in (
            steps["0"]
        )''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_retro.py tests/test_skills.py >/dev/null; uv run --group dev pytest -q tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop "tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once" tests/test_retro.py::test_the_report_counts_the_proposed_intents tests/test_skills.py::test_intent_skill_writes_proposed 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       assert (0, 0) == (1, 1)
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    1 failed, 5 passed in 34.82s
    [This command modified 1 file you've previously read: tests/test_retro.py. Call Read before editing.]

### Call 2

Command:
    uv run --group dev pytest -q "tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once" tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop tests/test_retro.py::test_the_report_counts_the_proposed_intents 2>&1 | grep -E "^(FAILED|>|E )" | head
Exit: 0
Output:
    >       assert (seeds["n"], seeds["done"] + seeds["dropped"]) == (1, 1)
    E       assert (0, 0) == (1, 1)
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    FAILED tests/test_retro.py::test_the_report_counts_the_proposed_intents - ass...

### Call 3

Command:
    n=$(grep -n "def test_the_report_counts_the_proposed_intents" tests/test_retro.py | cut -d: -f1); sed -n "$((n-6)),$((n+25))p" tests/test_retro.py
Exit: 0
Output:
        _retrospective(root, "2026-10-01", then, "# Inbox\n\n")
        _close(root, "001-keep-drafts", proposed="[I1]", closed="2026-10-02")
        text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        window = " ".join(_part(text, "Scorecard").split())
        assert (
            "Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 0 "
            "of 0, milestones 0 of 0 and intents 1 of 2." in window
        ), window
        # Nit 2026-11-19-17: the sentence's figures are `retro`'s own.
        ft = _retro(root)["follow_through"]
        seeds, milestones = ft["seeds"], ft["milestones"]
        assert (ft["since"], ft["n"], ft["share"]) == ("2026-10-01", 2, 0.5)
        assert (seeds["n"], seeds["done"] + seeds["dropped"]) == (1, 1)
        assert (milestones["n"], milestones["done"] + milestones["dropped"]) == (1, 0)


    def test_without_a_value_band_the_window_is_as_before() -> None:
        process = _views([])
        text = sdlc.retro.render_report("{{window}}", {"process": process})
        assert "Work mix" not in text and "Time to users" not in text

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    tail = '''    # Nit 2026-11-19-17: the sentence's figures are `retro`'s own.
        ft = _retro(root)["follow_through"]
        seeds, milestones = ft["seeds"], ft["milestones"]
        assert (ft["since"], ft["n"], ft["share"]) == ("2026-10-01", 2, 0.5)
        assert (seeds["n"], seeds["done"] + seeds["dropped"]) == (1, 1)
        assert (milestones["n"], milestones["done"] + milestones["dropped"]) == (1, 0)
    '''
    assert s.count(tail) == 1
    s = s.replace(tail, "")
    start = s.index("\n\ndef test_the_report_counts_the_proposed_intents")
    end = s.index("\n\ndef test_without_a_value_band_the_window_is_as_before")
    new_test = s[start:end]
    s = s[:start] + s[end:]
    anchor = '''    assert "intent titles aren't recorded" not in window
    '''
    assert s.count(anchor) == 1
    s = s.replace(anchor, anchor + tail)
    s = s.replace("\n\ndef test_without_a_value_band_the_window_is_as_before",
                  new_test + "\n\n\ndef test_without_a_value_band_the_window_is_as_before", 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_retro.py >/dev/null; uv run --group dev pytest -q tests/test_retro.py::test_the_report_counts_the_proposed_intents tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    2 passed in 18.41s
    [This command modified 1 file you've previously read: tests/test_retro.py. Call Read before editing.]

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''`Dropped: <reason>` or `Revised → M5: <reason>`, never silently gone. So does each intent title a
    retrospective proposes, `- I1. …` under `## Proposed intents`, until `/sdlc:intent I1` opens it
    (writing `proposed: [I1]` on the change's intent) or it is struck; `status --json` lists the open
    ones as `direction.intents`. `retro` reports what each'''
    assert s.count(old) == 1
    s = s.replace(old, '''`Dropped: <reason>` or `Revised → M5: <reason>`, never silently gone. So does each intent title a
    retrospective proposes, `- I1. …` under `## Proposed intents`. `/sdlc:intent I1` opens it, writing
    `proposed: [I1]` on the change's intent, but the line stays open until a retrospective strikes it:
    `Done: <change>` once follow-through scores it done, else `Dropped:` or `Revised →`. Until then
    `status --json` lists it under `direction.intents`, and `retro-commit` refuses a doc that drops it.
    `retro` reports what each''')
    p.write_text(s)
    p = Path("templates/direction.md")
    s = p.read_text()
    old = '''<Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
    from one retrospective to the next until a change opens it (`/sdlc:intent I<n>`) or it is struck,
    `- ~~I<n>. …~~ Done: <change>`, `Dropped: <reason>`. "None proposed" is an answer.>'''
    assert s.count(old) == 1
    s = s.replace(old, '''<Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
    from one retrospective to the next until a retrospective strikes it: `- ~~I<n>. …~~ Done:
    <change>` once the change `/sdlc:intent I<n>` opened is scored done, else `Dropped: <reason>` or
    `Revised → I<m>: <reason>`. "None proposed" is an answer.>''')
    p.write_text(s)
    EOF
    uv run --quiet --script scripts/sdlc.py record
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.14.1, 3 doc(s))

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once tests/test_retro.py::test_the_report_counts_the_proposed_intents tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window tests/test_retro.py::test_follow_through_scores_the_proposed_intents tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count tests/test_retro.py::test_follow_through_counts_intents_in_its_share tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_retro.py::test_the_template_itself_holds_no_items tests/test_retro.py::test_the_templates_example_parses_to_its_ids tests/test_skills.py::test_intent_skill_writes_proposed tests/test_defaults.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 50%]
    ......................................................................   [100%]
    142 passed in 53.44s

### Call 7

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    408 files already formatted

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/341-retro-intent-titles/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

