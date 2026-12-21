# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 69785fe6-9bc4-4cc3-9d3f-198d9a044481
Task: build

### Call 1

Command:
    ls .sdlc/work/506-status-leaves-out-taken-nits && cat .sdlc/work/506-status-leaves-out-taken-nits/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - A nit no open change takes still shows as before, with the same title and command.
    - The `startable` count and the theme groups under `--all` are unchanged: they already leave taken
      nits out.

    ## Open questions

    None.

    ## Approach

    In `next_up()`'s `nits` rule, build the summary from the open cost-S nits whose id isn't in
    `taken_ids`, so `nits_summary()` never sees a taken nit; `taken_ids` is already set before the
    rules run. Add the test the Outcome names beside the existing Next up tests. No other file
    changes.
    ?? .sdlc/work/506-status-leaves-out-taken-nits/
    7236b28b Retire 2026-11-21-33
    0593f8c2 File 2026-12-21-1
    6905e334 Release 2.1.0

### Call 2

Command:
    grep -n "taken_ids\|nits_summary" scripts/sdlc.py | head -40
Exit: 0
Output:
    2359:def nits_summary(nits: list[dict], today: date) -> dict:
    10591:    taken_ids = {i for ids in drafts.values() for i in ids} | set(claimed)
    10592:    taken_ids |= {
    10597:    startable = sum(1 for e in [*every, *nits] if e["id"] not in taken_ids)
    10653:            themes = nits_summary([n for n in nits if n["cost"] == "S"], today)["themes"]
    10671:        items, every + pending, nits, today, command, nits_command, pending, taken_ids

### Call 3

Command:
    grep -rln "nits_summary\|Nits taken in" tests/ | head; grep -n "def test.*nit" tests/*.py | head -60
Exit: 0
Output:
    tests/test_land.py:3960:def test_a_nit_that_cant_be_filed_is_carried_as_a_seed(tmp_path, tail, title, why) -> None:
    tests/test_land.py:3980:def test_land_check_shows_an_undone_nit_and_the_question_names_it(tmp_path, capsys) -> None:
    tests/test_land.py:4142:def test_land_check_shows_the_nits_it_would_file(tmp_path, capsys) -> None:
    tests/test_land.py:4160:def test_land_question_names_the_nits() -> None:
    tests/test_land.py:4183:def test_nits_to_file_keep_the_gate_the_persons(tmp_path, capsys) -> None:
    tests/test_land.py:4201:def test_a_landing_files_the_nits_sdlc_reads(tmp_path, capsys) -> None:
    tests/test_land.py:4234:def test_a_landing_rerun_files_each_nit_once(tmp_path) -> None:
    tests/test_land.py:4260:def test_land_files_an_undone_nit_that_sdlc_nits_reads(tmp_path, capsys) -> None:
    tests/test_land.py:4296:def test_a_landing_rerun_files_an_undone_nit_once(tmp_path, monkeypatch) -> None:
    tests/test_land.py:4318:def test_an_undone_nit_is_not_counted_against_the_cap(tmp_path, capsys) -> None:
    tests/test_land.py:4521:def test_a_landing_resolution_never_keeps_the_nits_it_retired(tmp_path, capsys) -> None:
    tests/test_land.py:5909:def test_a_landing_holds_its_carried_seeds_bugs_and_nits(tmp_path, capsys) -> None:
    tests/test_next_up.py:332:def test_nits_of_cost_s_come_one_line_per_theme_oldest_first(tmp_path: Path) -> None:
    tests/test_next_up.py:952:def test_a_themes_group_takes_its_bugs_and_nits(tmp_path: Path, monkeypatch) -> None:
    tests/test_next_up.py:1009:def test_a_nit_on_a_dropped_changes_line_stays_in_its_group(tmp_path: Path, monkeypatch) -> None:
    tests/test_nits.py:118:def test_no_register_is_no_nits_and_no_problem(tmp_path: Path, capsys) -> None:
    tests/test_nits.py:155:def test_touching_keeps_the_nits_on_those_paths(tmp_path: Path, capsys) -> None:
    tests/test_nits.py:165:def test_change_keeps_the_nits_its_diff_touches(tmp_path: Path, capsys) -> None:
    tests/test_nits.py:179:def test_retro_counts_open_nits_by_theme_and_age(tmp_path: Path) -> None:
    tests/test_nits.py:330:def test_nits_names_the_change_that_takes_each(tmp_path: Path, capsys) -> None:

### Call 4

Command:
    sed -n 10570,10680p scripts/sdlc.py && sed -n 1,80p tests/test_next_up.py && sed -n 320,380p tests/test_next_up.py && sed -n 940,1060p tests/test_next_up.py
Exit: 0
Output:
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _entry("2026-10-02", "Share drafts"),
            _after("2026-10-03", "Sync drafts", "Reopen drafts", "Share drafts", "Gone drafts"),
            _entry("2026-10-04", "Saving twice", "bug", "Severity: high"),
            _nit("004-1", "drafts", "2026-10-04"),
        )
        nxt = _next(root, [{"id": "009", "slug": "reopen", "ideas": ["2026-10-01-1"]}])
        seeds = nxt["seeds"]
        assert set(seeds) == {"2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1"}
        assert seeds["2026-10-01-1"] == {
            "state": "building", "change": "009-reopen", "after": [], "depends_on": [],
        }  # fmt: skip
        assert seeds["2026-10-04-1"] == {
            "state": "ready", "change": None, "after": [], "depends_on": [],
        }  # fmt: skip
        assert seeds["2026-10-03-1"] == {
            "state": "waiting",
            "change": None,

### Call 5

Command:
    grep -n "^def _next\|^def _draft\|^def _entry" -A14 tests/test_next_up.py | head -60
Exit: 0
Output:
    445-        _entry("2026-10-02", "Share drafts", "idea", "Priority: urgent"),
    446-        _entry("2026-10-03", "Sync drafts", "idea", "Priority: med"),
    447-        _nit("004-1", "style", "2026-10-04").replace("low\n", "low\nPriority: high\n"),
    448-    )
    --
    912:def _draft(root: Path, *ids: str, opened: bool = False) -> None:
    913-    """A seed draft folder led by `ids[0]`, holding `ids`, as `factory.py seed` writes one."""
    914-    folder = root / ".sdlc" / "reports" / "seeds" / ids[0]
    915-    folder.mkdir(parents=True)
    916-    text = "".join(f"## [{i}] [idea] Seed {i}\n\nIts text.\n\n" for i in ids)
    917-    (folder / "entry.md").write_text(text, encoding="utf-8", newline="\n")
    918-    if opened:
    919-        (folder / "opened").write_text("", encoding="utf-8", newline="\n")
    920-
    921-
    922-@pytest.mark.portable
    923-def test_a_seed_another_draft_holds_names_its_draft(tmp_path: Path, monkeypatch) -> None:
    924-    """306: a seed another lead's draft holds names that draft, never build, factory on or off;
    925-    the draft's lead names its whole group; an opened draft, whose change takes its seeds, and a
    926-    lead's draft of itself alone leave every line as before."""

### Call 6

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes 2>&1 | tail -15
Exit: 0
Output:
    E       AssertionError: {'[style] 1 open, cost S': '/sdlc:intent pay down the [style] nits', '[tests] 2 open, cost S': '/sdlc:intent pay down the [tests] nits', '[robustness] 1 open, cost S': '/sdlc:intent pay down the [robustness] nits'}
    E       assert {'[style] 1 o...stness] nits'} == {'[tests] 1 o...stness] nits'}
    E
    E         Omitting 1 identical items, use -vv to show
    E         Left contains 2 more items:
    E         {'[style] 1 open, cost S': '/sdlc:intent pay down the [style] nits',
    E          '[tests] 2 open, cost S': '/sdlc:intent pay down the [tests] nits'}
    E         Right contains 1 more item:
    E         {'[tests] 1 open, cost S': '/sdlc:intent pay down the [tests] nits'}
    E         Use -v to get more diff

    tests/test_next_up.py:1053: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes
    1 failed in 5.18s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.35s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes 2>&1 | tail -4
Exit: 0
Output:
    tests/test_next_up.py:1053: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes
    1 failed in 0.30s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_next_up.py tests/test_nits.py tests/test_board.py::test_the_register_gives_nits_the_ready_group 2>&1 | tail -3
Exit: 0
Output:
    ................................................................         [100%]
    64 passed in 10.76s

### Call 10

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 11

Command:
    git grep -n "cost-S\|cost S" -- README.md docs skills | head
Exit: 0
Output:
    docs/REFERENCE.md:1386:when ship recommends fixing it before the commit (a change of cost S in files the diff already

### Call 12

Command:
    git grep -n "pay down" -- README.md docs skills
Exit: 0
Output:
    docs/REFERENCE.md:941:line stays `/sdlc:intent pay down the [<theme>] nits`. A seed another lead's draft folder holds

### Call 13

Command:
    sed -n 925,950p docs/REFERENCE.md
Exit: 0
Output:
    by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
    with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
    those changes' numbers. An idea or a bug may also carry a `Theme:` line, as every nit
    does, a `Priority: high|med|low` line (`vet` reports any other word, and a `Priority:` on a
    nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
    plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`.
    Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
    enabled (`factory_enabled()`, the settings files alone), which opens and builds it behind one
    question, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`
    while `.sdlc/work/`, or part of a change's folder, is ignored, and the entry to fix while its `Issue:` line isn't `#N`, and a nits
    line stays `/sdlc:intent pay down the [<theme>] nits`. A seed another lead's draft folder holds
    (under `.sdlc/reports/seeds/`, where `/sdlc-factory:build <id> …` drafts a group before the change
    exists) names that draft, `held by seed <lead>'s draft`, never a command build would refuse, and
    a draft's lead names build for the draft's whole group. A seed being built is never listed: one an
    open change names on its `idea:` or `fixes:` line, which is all intent writes for it (the register
    is never edited on the change's branch, so an inbox commit on the base branch never conflicts with
    it), or one carrying the `[building]` tag older versions wrote. `status` counts them, `status --all`
    lists each with its change (or `tagged [building]`), and `sdlc.py bugs` and `sdlc.py nits` give each
    entry a `building` key, the open change's folder name or null. `nits` also gives each a `taken_by`
    key, the open change that takes it on a `Nits taken in:` line or a held `Retire` line, else null.

## Run 2

Session: 69785fe6-9bc4-4cc3-9d3f-198d9a044481
Task: mend
Replaced: c65e350150bccce4

### Call 1

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.17s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_next_up.py tests/test_nits.py tests/test_board.py::test_the_register_gives_nits_the_ready_group
Exit: 0
Output:
    ................................................................         [100%]
    64 passed in 9.22s

