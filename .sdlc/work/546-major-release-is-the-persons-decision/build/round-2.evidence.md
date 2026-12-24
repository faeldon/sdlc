# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 055417fa-5705-45ec-bc02-b01938cf0616
Task: rework

### Call 1

Command:
    cat .sdlc/work/546-major-release-is-the-persons-decision/reviews/round-1/verified.md; git show 598fcc26f:.sdlc/work/048-architecture-indicators/spec.md | sed -n '/^## Requirements/,/^## [^R]/p'; sed -n 425,470p tests/test_release_units.py; sed -n 2368,2400p tests/test_metrics.py; git diff -U4 tests | grep -n -A3 "portable"
Exit: 0
Output:
    --
    598:+@pytest.mark.portable
    599-+def test_a_late_change_after_breaking_ones_alone_gets_its_own_heading() -> None:
    600-+    """546 R12: notes with no other change gain the second heading; late notes with nothing
    601-+    breaking anywhere stay the plain list."""
    --
    640:+@pytest.mark.portable
    641-+def test_a_breaking_change_bumps_a_unit_as_a_minor(tmp_path: Path) -> None:
    642-+    """546 R6: by the same rule as a repo without units."""
    643-+    root = _repo(tmp_path)
    --
    651: @pytest.mark.portable
    652- def test_a_unit_without_its_tag_gets_its_own_hint(tmp_path: Path) -> None:
    653-     root = _repo(tmp_path)
    654-     _git(root, "tag", "-d", "writer/v2.3.0")
    --
    659: @pytest.mark.portable
    660-+def test_the_next_major_release_is_shown_once_for_the_repo(tmp_path: Path, capsys) -> None:
    661-+    """546 R13: beside the units, never on one of them."""
    662-+    root = _repo(tmp_path)

### Call 2

Command:
    uv run --group dev python - <<'EOF'
    import ast, subprocess
    def decs(src):
        return {n.name: [ast.unparse(d) for d in n.decorator_list] for n in ast.parse(src).body if isinstance(n, ast.FunctionDef)}
    files = subprocess.run(["git","diff","--name-only","--","tests"],capture_output=True,text=True).stdout.split()
    for f in files:
        old = decs(subprocess.run(["git","show",f"HEAD:{f}"],capture_output=True,text=True).stdout); new = decs(open(f, encoding="utf-8").read())
        for k in old:
            if k in new and old[k] != new[k]: print("CHANGED", f, k, old[k], new[k])
        for k in new.keys() - old.keys(): print("new", f, k, [d[:40] for d in new[k]])
    EOF
Exit: 0
Output:
    new tests/test_metrics.py test_a_wrapped_line_opening_with_an_id_is_its_items_own_text ['pytest.mark.portable', "pytest.mark.parametrize('wrapped', ['R1."]
    new tests/test_release.py test_check_shows_the_next_major_release_the_direction_doc_plans ["pytest.mark.parametrize('doc, text', [(N"]
    new tests/test_release.py test_an_impact_major_in_history_reads_as_breaking []
    new tests/test_release.py test_the_notes_lead_with_the_breaking_changes ['pytest.mark.portable', "pytest.mark.parametrize('impacts, github"]
    new tests/test_release.py test_the_highest_impact_decides_and_none_makes_a_major ["pytest.mark.parametrize('version, impact"]
    new tests/test_release.py test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog []
    new tests/test_release.py test_one_breaking_change_is_due_alone ['pytest.mark.portable']
    new tests/test_release.py test_a_major_version_is_the_one_the_person_names ["pytest.mark.parametrize('now, impact, ve"]
    new tests/test_release.py _noted []
    new tests/test_release_pull_request.py test_a_late_change_after_breaking_ones_alone_gets_its_own_heading ['pytest.mark.portable']
    new tests/test_release_pull_request.py test_a_late_breaking_change_joins_the_breaking_ones ["pytest.mark.parametrize('headed', [True,"]
    new tests/test_release_pull_request.py test_the_next_major_release_is_shown_and_no_part_of_the_yes []
    new tests/test_release_units.py test_the_next_major_release_is_shown_once_for_the_repo ['pytest.mark.portable']
    new tests/test_release_units.py test_a_breaking_change_bumps_a_unit_as_a_minor ['pytest.mark.portable']
    new tests/test_retro.py test_a_breaking_change_in_a_minor_release_makes_no_retrospective_due []
    new tests/test_retro.py test_a_breaking_change_is_counted_as_itself ["pytest.mark.parametrize('written', ['bre"]
    new tests/test_sdlc.py test_a_shipped_changes_old_major_is_no_problem []
    new tests/test_sdlc.py test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands []
    new tests/test_setup_lifecycle.py test_an_override_direction_without_next_major_release_is_breaking []
    CHANGED tests/test_train.py test_train_begin_refuses_an_impact_outside_the_batch_or_the_values ['needs_uv', 'pytest.mark.parametrize(\'impacts, said\', [([\'003=minor\'], "isn\'t in the batch"), ([\'001=huge\'], "isn\'t one of major, minor,

### Call 3

Command:
    uv run --group dev pytest -q -m portable tests/test_release_units.py::test_release_one_unit tests/test_release_units.py::test_the_next_major_release_is_shown_once_for_the_repo tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 41.18s

### Call 4

Command:
    uv run --group dev ruff check tests/test_release_units.py tests/test_metrics.py && uv run --group dev ruff format --check tests/test_release_units.py tests/test_metrics.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

