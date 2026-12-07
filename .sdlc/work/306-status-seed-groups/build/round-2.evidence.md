# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8e13197b-a34c-4b7f-bd85-2b3340a8591b
Task: rework

### Call 1

Command:
    sed -n 70,82p skills/status/SKILL.md; grep -n "live = \|taken_ids |=" scripts/sdlc.py
Exit: 0
Output:
    (`idea`), and entries marked `Priority: low` last. The list comes in two groups: **`Ready to
    build`**, what a person or a review already weighed (marked high, bugs, milestone and series
    seeds, nits), then **`Needs a decision`**, the seeds no one has ranked, its low ones counted
    (`(16 low)`): whether those are worth building at all is the person's call, never yours. Ten
    lines are shown across both, ready first, each with its reason, its
    `[theme]` when it has one, and the command that starts it: `/sdlc-factory:build` with the entry's
    id when the factory is enabled, which opens and builds it behind one question, else `/sdlc:intent`
    with it; a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:`
    line to fix). `status --all` lists every candidate, grouped by theme, and under a theme holding two
    or more ideas the command that takes them all as one change. Recommend the command `status` names,
    as printed, never one you choose. A seed already being built, or waiting on
    an earlier seed in its series, is left out; the counts of those waiting and of those being built
    come after the list, and `status --all` lists each one being built with the change that builds it.
    8087:    live = {f"{r['id']}-{r['slug']}" for r in open_changes if r.get("stage") != "dropped"}
    8131:    taken_ids |= {n["id"] for n in nits if any(ref_matches(ref, n) for ref, _ in named)}
    10012:        live = [i["id"] for i in product["items"] if i["status"] == "open"]
    12249:    alive = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/status/SKILL.md"); t = p.read_text()
    old = """with it; a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:`
    line to fix). `status --all` lists every candidate, grouped by theme, and under a theme holding two
    or more ideas the command that takes them all as one change. Recommend the command `status` names,
    as printed, never one you choose."""
    new = """with it; a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:`
    line to fix), and one another seed's draft holds says `held by seed <lead>'s draft`, which is no
    command to recommend: recommend the lead's line instead, which takes the whole draft. `status
    --all` lists every candidate, grouped by theme, and under a theme holding two or more open
    entries, one an idea or a bug, the command that takes them as one change (less what a draft or an
    open change already takes). Recommend the command `status` names, as printed, never one you
    choose."""
    assert old in t; p.write_text(t.replace(old, new))
    p = Path("scripts/sdlc.py"); t = p.read_text()
    old = "    taken_ids |= {n[\"id\"] for n in nits if any(ref_matches(ref, n) for ref, _ in named)}"
    new = "    taken_ids |= {\n        n[\"id\"] for n in nits if any(c in live and ref_matches(ref, n) for ref, c in named)\n    }"
    assert old in t; p.write_text(t.replace(old, new))
    EOF
    grep -n "def test_a_themes_group_leaves_out_what_is_taken" -A40 tests/test_next_up.py
Exit: 0
Output:
    958-        "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
    959-        "Nits taken in: 2026-10-06-1.\n",
    960-    )
    961-    _factory_on(monkeypatch)
    962-    groups = {g["theme"]: g["command"] for g in _next(root)["all"]}
    963-    assert groups["drafts"] == "/sdlc-factory:build 2026-10-02-1 2026-10-03-1 2026-10-04-1"
    964-    assert groups["logs"] is None, "a lead's own draft is taken too: its line resumes it"
    965-
    966-
    967-# ---------------------------------------------------------------- 294: a seed's standing
    968-
    969-
    970-def _after(day: str, title: str, *after: str) -> str:
    971-    return _entry(day, title, "idea", "After: " + ", ".join(f'"{t}"' for t in after))
    972-
    973-
    974-@pytest.mark.portable
    975-def test_a_seeds_standing_names_each_after_seed_and_its_change(tmp_path: Path) -> None:
    976-    """294 R1: `seeds` holds every idea and bug with an id: its state, the change taking it, each
    977-    `After:` seed with its id, whether it is still open and the change taking it, and the taken

### Call 3

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_a_nit_on_a_dropped_changes_line_stays_in_its_group
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.49s

### Call 4

Command:
    cp scripts/sdlc.py /tmp/sdlc306.bak && python3 -c "
    from pathlib import Path; p=Path('scripts/sdlc.py'); t=p.read_text(); a='any(c in live and ref_matches(ref, n)'; assert a in t; p.write_text(t.replace(a,'any(ref_matches(ref, n)'))" && uv run --group dev pytest -q tests/test_next_up.py::test_a_nit_on_a_dropped_changes_line_stays_in_its_group 2>&1 | grep -E "assert|passed|failed"; cp /tmp/sdlc306.bak scripts/sdlc.py && grep -c "c in live and ref_matches" scripts/sdlc.py
Exit: 0
Output:
    >       assert groups["drafts"] == "/sdlc-factory:build 2026-10-01-1 2026-10-05-1", groups
    E       assert None == '/sdlc-factory:build 2026-10-01-1 2026-10-05-1'
    1 failed in 0.79s
    2

### Call 5

Command:
    uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_skills.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it
Exit: 1
Output:
    ........................................................................ [ 90%]
    .......................................................                  [100%]
    =================================== FAILURES ===================================
    ____________________ test_status_reads_next_up_s_two_groups ____________________
    [gw11] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/306-status-seed-groups/.venv/bin/python

        def test_status_reads_next_up_s_two_groups() -> None:
            """062 R8: status recommends what's ready before a seed no one ranked, and never decides for
            the person whether a seed is worth building."""
            text = " ".join((ROOT / "skills" / "status" / "SKILL.md").read_text(encoding="utf-8").split())
            assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
            assert "the person's call, never yours" in text
            assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
    >       assert "or more ideas the command that takes them all as one change" in text
    E       assert 'or more ideas the command that takes them all as one change' in "--- name: status description: Report the current state of this repo's change pipeline (.sdlc/work/ — what's open, at ...an running it. - **Doing the work.** Re

    tests/test_skills.py:768: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_status_reads_next_up_s_two_groups - assert ...
    1 failed, 558 passed in 15.17s

### Call 6

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 7

Command:
    sed -n 760,775p tests/test_skills.py
Exit: 0
Output:
    def test_status_reads_next_up_s_two_groups() -> None:
        """062 R8: status recommends what's ready before a seed no one ranked, and never decides for
        the person whether a seed is worth building."""
        text = " ".join((ROOT / "skills" / "status" / "SKILL.md").read_text(encoding="utf-8").split())
        assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
        assert "the person's call, never yours" in text
        assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
        assert "or more ideas the command that takes them all as one change" in text


    def test_intent_asks_what_a_change_reworks_and_writes_it() -> None:
        """R7: rework is what people declare, so intent asks when the problem traces back, inside the
        interview (no new stop), and writes the line with the other frontmatter lines."""
        steps = _steps("intent")
        assert "When the problem traces to an earlier change" in steps["1"]

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py"); t = p.read_text()
    old = '''    assert "or more ideas the command that takes them all as one change" in text
    '''
    new = '''    assert "one an idea or a bug, the command that takes them as one change" in text
        assert "`held by seed <lead>'s draft`, which is no command to recommend" in text, "306"
    '''
    assert old in t; p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_skills.py::test_status_reads_next_up_s_two_groups
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.90s

### Call 9

Command:
    uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_skills.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 51%]
    ........................................................................ [ 64%]
    ........................................................................ [ 77%]
    ........................................................................ [ 90%]
    .......................................................                  [100%]
    559 passed in 7.36s

### Call 10

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_skills.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

