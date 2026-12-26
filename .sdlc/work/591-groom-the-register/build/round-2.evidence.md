# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 78ac5d54-dddf-47aa-b887-fe745375d1ad
Task: rework

### Call 1

Command:
    grep -n "def _landed_commits\|def _cites_path\|def _seed_moves\|def _outside_work\|def _names_touched" scripts/sdlc.py
Exit: 0
Output:
    12748:def _cites_path(cited: str, path: str) -> bool:
    12755:def _landed_commits(home: Path, trunk: str, since: str) -> list[dict]:
    12777:def _outside_work(home: Path) -> list[str]:
    12805:def _seed_moves(
    12896:def _names_touched(

### Call 2

Command:
    grep -n "_cites_path\|_landed_commits(" scripts/sdlc.py; grep -n "def _groomed_repo\|def _claim\|def _land\|def _close\|plan.md\|^def test" tests/test_groom.py | head -60
Exit: 0
Stages: 0 0
Output:
    12817:    (`_landed_commits()`), and each first-parent commit's place (0 the newest). A fixed number of
    12825:    landed = _landed_commits(home, trunk, earliest["sha"])
    12837:            if hit := [p for p in commit["paths"] if any(_cites_path(x, p) for x in c["paths"])]:
    88:def test_groom_after_changes_defaults_and_refuses_a_bad_value(tmp_path: Path, capsys) -> None:
    135:def test_cited_code_reads_every_shape() -> None:
    180:def _claim(root: Path, ident: str) -> Path:
    197:def test_inbox_commit_records_a_groom(tmp_path: Path, capsys) -> None:
    232:def test_a_groom_never_changes_what_it_must_leave(tmp_path: Path, capsys) -> None:
    259:def test_last_groom_on_each_backend(tmp_path: Path, capsys, gh) -> None:
    321:def test_a_groom_on_issues_is_recorded(tmp_path: Path, capsys, gh, monkeypatch) -> None:
    362:def _land(root: Path, name: str, when: str, edits: dict[str, str | None], said: str = "") -> str:
    413:def test_a_seed_is_read_from_its_newest_baseline(tmp_path: Path, capsys, monkeypatch) -> None:
    477:def test_groom_due_rule(tmp_path: Path, capsys, monkeypatch) -> None:
    533:def test_groom_due_costs_the_same_for_any_register(tmp_path: Path, monkeypatch) -> None:
    561:def _groomed_repo(where: Path, threshold: int = 2) -> Path:
    603:def test_status_says_groom_due(tmp_path: Path, capsys, monkeypatch) -> None:
    629:def test_groom_reports_what_moved(tmp_path: Path, capsys) -> None:
    659:def test_groom_writes_nothing(tmp_path: Path, capsys, gh) -> None:
    682:def test_groom_names_each_groups_command(tmp_path: Path, capsys, monkeypatch) -> None:
    703:def test_status_moved_is_within_groom_moved(tmp_path: Path, capsys) -> None:

### Call 3

Command:
    sed -n 12940,13030p scripts/sdlc.py
Exit: 0
Output:
                    [{"id": i, "title": by_id[i]["title"], "issues": entry_issues(by_id[i])}
                     for i in ids], *context)}
                for ids in asked
            ]  # fmt: skip
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0


    @command(
        "groom",
        "each open seed's facts for a groom: what it cites, what moved since; writes nothing",
        arg("--group", action="append", default=[], metavar="IDS",
            help='"<id> <id>": the command that builds these seeds together, as status names it'),
    )  # fmt: skip
    def cli_groom(root: Path, home: Path, args) -> int:
        return cmd_groom(root, args.group)


    # Why an entry left the register without a change, by its kind. A fixed bug, a built idea or a
    # nit a change takes in leaves through the ship that did it; a nit retires here as a duplicate,

### Call 4

Command:
    grep -n "^INBOX\|^def _seed\|^def _repo" tests/test_groom.py && uv run --group dev pytest -q -n 0 tests/test_groom.py::test_a_change_folder_or_the_register_never_moves_a_seed 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    32:INBOX = ".sdlc/work/inbox.md"
    60:def _repo(tmp_path: Path, config: str = "", when: str = "2026-09-01") -> Path:
    353:def _seed(ident: str, title: str, *cited: str, tag: str = "idea") -> str:
    621:def _report(root: Path, capsys, groups: list[str] | None = None) -> tuple[int, dict | None]:
            _write(root, INBOX, (root / INBOX).read_text(encoding="utf-8") + _seed("2026-10-03-1", "N"))
            _commit(root, "File 2026-10-03-1", "2026-10-03")
            _land(root, "001-planned", "2026-10-04",
                  {".sdlc/work/001-planned/plan.md": "# Plan\n"})  # fmt: skip
            seeds = {s["id"]: s for s in _report(root, capsys)[1]["seeds"]}
    >       assert seeds[bare]["changes"] == [] and seeds["2026-10-01-3"]["changes"] == []
    E       AssertionError: assert ([{'change': '...ed/plan.md']}] == []
    E
    E         Left contains one more item: {'change': '001-planned', 'paths': ['.sdlc/work/001-planned/plan.md']}
    E         Use -v to get more diff)

    tests/test_groom.py:674: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_groom.py::test_a_change_folder_or_the_register_never_moves_a_seed
    1 failed in 0.89s

### Call 5

Command:
    grep -n "def work_rel" -A6 scripts/sdlc.py | head; uv run --group dev pytest -q -n 0 tests/test_groom.py::test_a_change_folder_or_the_register_never_moves_a_seed 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    1496:def work_rel(root: Path) -> str:
    1497-    """The change folder of `root`'s repo, relative to a checkout's root: `WORK`. Every path to it,
    1498-    on disk and in git, is built from this, so nothing names the folder twice."""
    1499-    return WORK
    1500-
    1501-
    1502-def work_dir(root: Path) -> Path:
    .                                                                        [100%]
    1 passed in 0.41s

### Call 6

Command:
    uv run --group dev ruff format scripts/sdlc.py tests/test_groom.py && uv run --group dev pytest -q -n 1 tests/test_groom.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    1 file reformatted, 1 file left unchanged
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 9.51s
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q -n 0 tests/test_groom.py::test_a_change_folder_or_the_register_never_moves_a_seed tests/test_groom.py::test_groom_reports_what_moved 2>&1 | grep -E "^E   |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ([{'change': '...ed/plan.md']}] == []
    E
    E         Left contains one more item: {'change': '001-planned', 'paths': ['.sdlc/work/001-planned/plan.md']}
    E         Use -v to get more diff)
    E       AssertionError: assert {'2026-10-01-...y.py'])], ...} == {'2026-10-01-...y.py'])], ...}
    E
    E         Omitting 5 identical items, use -vv to show
    E         Differing items:
    E         {'2026-10-01-2': [('001-edit-store', ['.sdlc/work/001-edit-store/plan.md'])]} != {'2026-10-01-2': []}
    E         Use -v to get more diff
    2 failed in 0.71s

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_groom.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 9.69s

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py groom > /tmp/groom591.json && python3 -c "
    import json;r=json.load(open('/tmp/groom591.json'));s=r['seeds']
    print(len(s),'seeds',sum(x['moved'] for x in s),'moved',len(r['due']['moved']),'counted by groom_due')
    for x in s:
      if x['id'] in ('2026-12-24-4','2026-12-24-21'): print(x['id'],x['changes'],x['moved'])
    "
Exit: 0
Output:
    34 seeds 21 moved 13 counted by groom_due
    2026-12-24-4 [] False
    2026-12-24-21 [{'change': '586-register-and-gate-wording', 'paths': ['templates/inbox.md']}] True

### Call 10

Command:
    grep -n "_seed_moves\|_cites_path\|_landed_commits\|tail" .sdlc/work/591-groom-the-register/plan.md
Exit: 0
Output:
    22:    `seed_baselines()`, the shared reading of what moved (`_cites_path()`, `_landed_commits()`,
    23:    `_outside_work()`, `_code_now()`, `_seed_moves()`), `groom_due()`, `_names_touched()`,

### Call 11

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_groom.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_groom.py && uv run --quiet --script scripts/sdlc.py accept 591 > /dev/null && echo accept-ok
Exit: 0
Output:
    All checks passed!
    2 files already formatted
    accept-ok

### Call 12

Command:
    git grep -n "cited path" -- docs README.md skills/idea
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 591
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/591-groom-the-register/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

