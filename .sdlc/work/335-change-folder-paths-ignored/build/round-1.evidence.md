# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3cf23fa0-8c4e-4c94-89f9-29f34b6d3069
Task: build

### Call 1

Command:
    ls .sdlc/work/335-change-folder-paths-ignored && cat .sdlc/work/335-change-folder-paths-ignored/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Checking only the fixed list, or only the files on disk.** The list misses a file the list doesn't name, and the disk misses a rule on a record written after ship stages (the landing's amend). Doing both costs one git call.
    - **A separate check in `landing.py` before its first write.** It would be a second copy of the rule in a sensitive file, and ship's refusal already comes before anything is committed.
    - **Also checking in `_amend_record()`.** The probes at ship already cover every name the landing writes later.

    ## Verification

    - `./check.sh`: ruff check and format are clean, pytest passes with every R-named test, and `claude plugin validate --strict` passes.
    - `uv run --group dev pytest -q -m portable`: passes, including `test_folder_ignores_names_the_rule` (what CI's Windows job runs).
    - `uv run --group dev pytest -q tests/test_sdlc.py tests/test_readiness.py tests/test_skills.py plugins/factory/tests -n auto`: green.
    - Healthy output by hand, in a scratch repo whose `.gitignore` holds `runs/`:
      - `uv run --script <path-to-clone>/scripts/sdlc.py new thing --tier 1` exits 1. Its stderr names `.gitignore:1 runs/` and `…/runs/builder.sessions`, and `git branch` shows no `001-thing`.
      - `sdlc.py config` shows `work.ignores` with that hit.
      - `sdlc.py vet` lists one `ignored` problem.
      - Without the line, all three behave as today and print nothing new.
    - **The person's check:** on the Windows host where the bug was found, after updating, run `/sdlc:status` and `sdlc.py config`. Confirm the `runs/` rule is named with its file and line. Then narrow the rule, land a factory change, and confi

    ?? .sdlc/work/335-change-folder-paths-ignored/
    0646c0dc File 2026-12-11-4
    fe3548bb Release 1.14.1
    d6a9a742 Close 333-git-hooks-without-plugin-env

### Call 2

Command:
    grep -n "work_ignored\|def ignored_message\|ignored_message(" scripts/sdlc.py | head -50; grep -n "RECORD\|^[A-Z_]* = " scripts/factory_records.py | head -60
Exit: 0
Output:
    128:GATE_FAIL_RE = re.compile(r"^Verdict: FAIL\s*$")
    130:STOPPED = Path("runs") / "stopped.md"
    131:STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked|reask|hand)\s*$")
    132:NEXT_RE = re.compile(r"^NEXT: (.+?)\s*$")
    133:PROBLEM_RE = re.compile(r"^- PROBLEM: (.+?)\s*$")
    136:STEP = Path("runs") / "step.md"
    137:STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
    138:STUCK_RE = re.compile(r"^- STUCK: (.+?)\s*$")
    139:UNTESTABLE_RE = re.compile(r"^\s*- UNTESTABLE:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    140:ROUND_RE = re.compile(r"^ROUND: ?(\d*)\s*$")
    141:LIMIT_RE = re.compile(r"^LIMIT: ?(\d*)\s*$")
    142:REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")
    145:DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
    146:SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    147:AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
    149:ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
    150:AGENT_TIMEOUT = 3 * 3600
    154:PARKED = Path("runs") / "parked.md"
    155:PARKED_RE = re.compile(r"^PARKED: (gate)\s*$")
    156:RESOURCE_RE = re.compile(r"^RESOURCE: (.+?)\s*$")

### Call 3

Command:
    grep -n "^FINDINGS\|^ENTRIES\|^CHECKS\|^TIER_ARTIFACTS\|^SETUP_COMMAND\|^def git_env\|^def work_rel\|notes.md\|^def analyze\|^def next_up\|^def cmd_ship\|^def cmd_new\|^def cmd_readiness\|^def cmd_config\|^def stamp_shipped\|factory_records = \|def _load_module\|^factory_records" scripts/sdlc.py | head -40
Exit: 0
Output:
    1323:CHECKS = "checks.md"
    1386:FINDINGS = "findings.md"
    1970:def analyze(root: Path, today: date | None = None) -> dict:
    2329:def cmd_new(
    2691:def stamp_shipped(text: str, stamp: str) -> tuple[str, list[str]]:
    2854:    """A change's undone notes.md items, for `undone` and `preflight`."""
    2857:        "notes": _shown(path / "notes.md", root),
    2863:    """A change's undone notes.md items as JSON, for /sdlc:ship's Step 0. Writes nothing."""
    2873:    "a change's unticked `- [ ]` items in notes.md, as JSON; writes nothing",
    5073:def cmd_ship(
    5184:            f"⚠  {path.name}/notes.md has {len(undone)} undone item(s):\n"
    5185:            + "".join(f"     notes.md:{i['line']}  {i['text']}\n" for i in undone)
    5439:ENTRIES = "entries.md"
    6965:    "intent.md": 0, "spec.md": 1, "plan.md": 2, "notes.md": 3, "checks.md": 4, "findings.md": 5,
    8251:factory_records = _load_factory_records()
    8804:SETUP_COMMAND = "/sdlc:setup"
    8842:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    10108:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    10187:def cmd_ship_preview(root: Path, ident: str, changed: list[str] | None = None) -> int:
    10733:def cmd_readiness(root: Path) -> int:

### Call 4

Command:
    sed -n 150,160p scripts/sdlc.py; sed -n 730,760p scripts/sdlc.py; sed -n 880,985p scripts/sdlc.py; sed -n 2130,2150p scripts/sdlc.py; sed -n 2329,2360p scripts/sdlc.py
Exit: 0
Output:
            return 1
        # Compare the folder's own slug, not its full name: `endswith(f"-{slug}")` also matches a
        # hyphen-suffix, so a new `drafts` would be refused as a duplicate of `003-reopen-drafts`.
        if slug in {s for _, s in _used(home)}:
            print(f"⚠  a change with slug {slug!r} already exists", file=sys.stderr)
            return 1
        # Refused rather than warned: `git add` skips an ignored folder, so the change's artifacts
        # would never reach its commit.
        if work_ignored(home):
            print(f"⚠  {ignored_message(home)}", file=sys.stderr)
            return 1
        # Before any number is claimed: a GitHub issue opened for a worktree git then can't branch
        # is a change half made.
        cfg, _, _ = load_config(home)
        base, source = (base, "--base") if base else (cfg["git"]["base"], cfg["git"]["base_source"])
        if worktree and (why := trunk_refusal(home, base, source)):
            print(f"⚠  {why}", file=sys.stderr)
            return 1

        wanted = TIER_ARTIFACTS[tier]

### Call 5

Command:
    sed -n 5073,5200p scripts/sdlc.py
Exit: 0
Output:
        undone = open_items(path)
        if undone:
            print(
                f"⚠  {path.name}/notes.md has {len(undone)} undone item(s):\n"
                + "".join(f"     notes.md:{i['line']}  {i['text']}\n" for i in undone)
                + "   Give each a disposition: tick it with `→ seed: <id>` after adding that seed "
                "to the inbox, `→ bug: <id>` after filing a `pre-existing:` one as a bug there, or "
                "`→ dropped: <reason>`. Then re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1

        # Nor does a call an agent assumed, unseen: each open default is confirmed by the yes that
        # showed it, or ticked with the person's answer (254).
        ledger = factory_records.open_ledger(path)
        if _ledger_refusal(path, ledger, list(confirmed)):
            return 1

        # The release that carries this change proposes its bump from this line. Asked for
        # here, with the diff in front of someone, not reconstructed from commit subjects at release.

### Call 6

Command:
    sed -n 5200,5290p scripts/sdlc.py
Exit: 0
Output:
                + "   --add names only an untracked file `git status --porcelain` lists, from the "
                "checkout's root, that the change's folder doesn't hold. Not stamping.",
                file=sys.stderr,
            )
            return 1
        unnamed = [p for p in unclaimed if p not in add and p not in leave]
        if unnamed:
            print(
                f"⚠  untracked outside the change's folder: {', '.join(unnamed)}. Name each with "
                "--add PATH to commit it with the change, or --leave PATH to keep it out, and "
                "re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1

        stamp = date.today().isoformat()
        stamped, unplaced = stamp_shipped(intent.read_text(encoding="utf-8"), stamp)
        if unplaced:
            print(
                f"⚠  {path.name}/intent.md: couldn't find {', '.join(unplaced)} — not stamping. "

### Call 7

Command:
    sed -n 8890,8905p scripts/sdlc.py; sed -n 10740,10760p scripts/sdlc.py; grep -n "^COSTS\|^HAND_GATE\|^__all__\|^ROUND\|round-\|^REVIEWS\|^BUILD" scripts/factory_records.py | head -30; sed -n 1,47p scripts/factory_records.py
Exit: 0
Output:
    `status` and `needs_of()` read, and `card_reading()`, a board card's. Merging them would change a
    card's fields; that is for a change that means to. A third, `open_ledger()`, is ship's: the same
    rule over open lines, with each default's alternatives and line number, which ship shows, asks
    about and ticks (254).
    """

    from __future__ import annotations

    import getpass
    import hashlib
    import json
    import re
    import tempfile
    import time
    from datetime import UTC, datetime, timedelta
    from pathlib import Path

    # ---------------------------------------------------------------- the run's records
    #
    # The files, by name: the approver's decision and the ledger in the folder, a builder's sessions.

### Call 8

Command:
    grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py | head -60; grep -n "def test.*record\|names a record\|no other core" tests/test_modules.py | head
Exit: 0
Output:
    1512-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1513-
    1514-
    1515-def test_the_ready_wait_records_names_stay_pinned() -> None:
    1516-    """308 R4: the train log's and `precheck`'s rows' names are among those
    1517-    `test_every_shared_name_is_the_factorys` compares, so core reads them under the factory's
    1518-    names and values."""
    1519-    records = _load("factory_records_wait_pins", RECORDS_PY)
    1520-    factory = _load("factory_wait_pins_theirs", FACTORY_PY)
    1521-    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY", "TRAIN_BY", "AUTOPILOT_BY"):
    1283:def test_factory_records_is_pure_and_loaded_once() -> None:
    1325:def test_the_board_and_close_read_records_through_sdlc() -> None:
    1340:def test_the_record_readers_live_in_factory_records() -> None:
    1355:def test_no_factory_record_is_named_outside_its_reader() -> None:
    1500:def test_the_park_records_names_stay_pinned() -> None:
    1515:def test_the_ready_wait_records_names_stay_pinned() -> None:
    1612:def test_both_park_readers_read_a_record_alike(text) -> None:
    1619:def test_park_records_read_back_what_the_factory_writes() -> None:
    1630:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    1840:def test_the_held_record_is_one_name(tmp_path, text) -> None:

### Call 9

Command:
    sed -n 1355,1400p tests/test_modules.py; grep -n "^COSTS\|^STEP \|^HAND_GATE\|^VERIFIED\|^BUILDER_SESSIONS" plugins/factory/scripts/factory.py
Exit: 0
Output:
            if not any(ch.isspace() for ch in node.value)
            and any(name in node.value for name in SEED_NAMES)
        ]
        hits += [
            f"line {node.lineno}: / {node.right.value!r}"
            for node in ast.walk(tree)
            if isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Div)
            and isinstance(node.right, ast.Constant)
            and node.right.value in SEED_PARTS
        ]
        return hits


    def test_no_seed_folder_is_named_outside_its_reader() -> None:
        """287 R7: no core script but the module spells a seed folder's names; the checker is shown
    334:VERIFIED = "verified.md"
    4915:HAND_GATE = Path("build") / "gate.md"
    6568:COSTS = Path("runs") / "costs.jsonl"
    6596:STEP = Path("runs") / "step.md"

### Call 10

Command:
    grep -n "def _names_a_record" -B25 -A25 tests/test_modules.py | head -80
Exit: 0
Output:
    1278-        if not any(ch.isspace() for ch in node.value)
    1279-        and any(name in node.value for name in RECORD_FILES)
    1280-    ]
    1281-
    1282-
    1283-def test_factory_records_is_pure_and_loaded_once() -> None:
    1284-    """163 R1: `sdlc.py` loads the module by path, once, and binds nothing into it; the module
    1285-    runs no process, names no `sdlc`, loads nothing, and only defines names while it loads."""
    1286-    assert RECORDS_PY.exists(), "scripts/factory_records.py is missing"
    1287-    scripts = [
    1288-        *sorted((ROOT / "scripts").glob("*.py")),
    1289-        *(ROOT / "scripts" / "trackers").glob("*.py"),
    1290-    ]
    1291-    sites = {p.name: _loads_of(_tree(p), "factory_records.py") for p in scripts}
    1292-    sites = {k: v for k, v in sites.items() if v}
    1293-    assert list(sites) == ["sdlc.py"] and len(sites["sdlc.py"]) == 1, sites
    1294-    tree = _tree(RECORDS_PY)
    1295-    names = (
    1296-        _named(tree)
    1297-        | _reached(tree, "importlib")

### Call 11

Command:
    ls plugins/factory/tests; grep -n "state: refused\|\"refused\"" plugins/factory/tests/*.py | head -20
Exit: 0
Output:
    ls: plugins/factory/tests: No such file or directory
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 12

Command:
    ls tests | head -80; grep -ln "state: refused" tests/*.py
Exit: 0
Output:
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_round_tests.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py

### Call 13

Command:
    grep -n "refused\|^def \|^from\|^import" tests/test_land.py | head -80; grep -n "ignored" tests/test_work_folder.py tests/test_readiness.py tests/test_next_up.py tests/test_sdlc.py | head -30
Exit: 0
Output:
    1206:def test_land_close_reads_a_modified_first_path_in_the_folder_as_the_folders(
    1228:def test_a_hand_shipped_change_is_not_committed_again(tmp_path, capsys) -> None:
    1230:    `Sdlc-Landed:` line: its uncommitted folder is refused, never amended into a commit that isn't
    1254:def _hook(root: Path, says: str | None) -> None:
    1268:def test_a_failed_landing_commit_carries_git_s_error(tmp_path, capsys) -> None:
    1279:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    1315:def test_a_rerun_after_a_failed_commit_keeps_the_persons_impact(tmp_path, capsys) -> None:
    tests/test_readiness.py:62:def test_an_ignored_work_is_not_ready(tmp_path: Path, capsys) -> None:
    tests/test_sdlc.py:840:def test_new_refuses_while_work_is_ignored(tmp_path: Path, capsys) -> None:
    tests/test_sdlc.py:844:    assert "is gitignored: remove the line that ignores it" in capsys.readouterr().err
    tests/test_sdlc.py:848:def test_check_flags_an_ignored_work(tmp_path: Path) -> None:
    tests/test_sdlc.py:853:    assert [p["kind"] for p in sdlc.analyze(root)["problems"]] == ["ignored"]
    tests/test_sdlc.py:1113:    assert out["deletes"] == {"ignored": ["data.db"], "other": ["old.txt"]}
    tests/test_sdlc.py:1126:    assert code == 0 and out["deletes"] == {"ignored": [], "other": []}, out
    tests/test_sdlc.py:1136:    assert code == 0 and out["deletes"] == {"ignored": [], "other": []}, out
    tests/test_sdlc.py:1782:def test_close_removes_a_worktree_holding_only_ignored_files(
    tests/test_sdlc.py:1785:    """A real worktree has a .venv symlink, local settings and build output, all gitignored.
    tests/test_next_up.py:825:    names fixing the entry; an ignored `.sdlc/work/` names `/sdlc:setup`, nits included."""
    tests/test_next_up.py:838:    monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)
    tests/test_next_up.py:907:    monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)

### Call 14

Command:
    sed -n 820,860p tests/test_sdlc.py; sed -n 1,80p tests/test_readiness.py; sed -n 820,845p tests/test_next_up.py; sed -n 895,915p tests/test_next_up.py
Exit: 0
Output:
        _draft(root, "2026-10-03-1")
        _draft(root, "2026-10-04-1", "2026-10-02-1", opened=True)
        for on in (True, False):
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home, on=on: (on, None))
            commands = {i["id"]: i["command"] for i in _next(root)["items"]}
            assert commands["2026-10-02-1"] == "held by seed 2026-10-01-1's draft", commands
            way = "/sdlc-factory:build" if on else "/sdlc:intent"
            lead = "2026-10-01-1 2026-10-02-1" if on else "2026-10-01-1"
            assert commands["2026-10-01-1"] == f"{way} {lead}", commands
            assert commands["2026-10-03-1"] == f"{way} 2026-10-03-1", commands
            assert commands["2026-10-04-1"] == f"{way} 2026-10-04-1", commands
        monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)
        assert {i["command"] for i in _next(root)["items"]} == {"/sdlc:setup"}


    @pytest.mark.portable
    def test_a_themes_group_takes_its_bugs_and_nits(tmp_path: Path, monkeypatch) -> None:
        """306: a theme's group names its ideas and bugs as ranked, then its nits, as one change; a
        theme of one idea and a nit is offered, one of nits alone and one of a lone idea are not."""
        root = _repo(tmp_path)

### Call 15

Command:
    sed -n 25,70p tests/test_land.py; sed -n 177,225p tests/test_land.py; sed -n 394,470p tests/test_land.py
Exit: 0
Output:
        return tree / ".sdlc" / "work" / tree.name


    def _resnap(tree: Path) -> None:
        """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
        the ones the landing adds (246)."""
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(_folder(tree), 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )


    def _held(tree: Path) -> Path:
        """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
        what the landing holds for close to file."""
        held = tree.parent / f"{tree.name}-held"
        (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
        source = _folder(tree) / factory.landing.ENTRIES
        text = source.read_text(encoding="utf-8") if source.is_file() else ""
        (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")

### Call 16

Command:
    cat .gitignore; find .sdlc/work/335-change-folder-paths-ignored; grep -rn "gitignore\|\.ignore" plugins/factory/scripts/*.py | grep -v "^.*#" | head -20
Exit: 0
Output:
    __pycache__/
    .pytest_cache/
    .ruff_cache/
    .claude/worktrees/
    .sdlc/terms.local
    .sdlc/hosts.local
    .sdlc/work/335-change-folder-paths-ignored
    .sdlc/work/335-change-folder-paths-ignored/intent.md
    .sdlc/work/335-change-folder-paths-ignored/plan.md
    .sdlc/work/335-change-folder-paths-ignored/spec.md
    .sdlc/work/335-change-folder-paths-ignored/runs
    .sdlc/work/335-change-folder-paths-ignored/runs/step.md
    .sdlc/work/335-change-folder-paths-ignored/runs/spec-draft.md
    .sdlc/work/335-change-folder-paths-ignored/runs/spec-writer.sessions
    .sdlc/work/335-change-folder-paths-ignored/runs/costs.jsonl
    .sdlc/work/335-change-folder-paths-ignored/runs/spec-questions.md
    .sdlc/work/335-change-folder-paths-ignored/runs/builder.sessions
    plugins/factory/scripts/autopilot.py:274:    """`run_path()`, made, with the reports folder's `.gitignore`."""
    plugins/factory/scripts/factory.py:9177:    """`.sdlc/reports/`, made with the `.gitignore` that keeps everything in it out of git."""
    plugins/factory/scripts/factory.py:9180:    ignore = reports / ".gitignore"

### Call 17

Command:
    cd /tmp && rm -rf ci335 && mkdir ci335 && cd ci335 && git init -q && printf 'runs/\n!keep.md\n' > .gitignore && printf 'a/runs/x.sessions\0a/build/r.md\0a/keep.md\0' | git check-ignore -v -z --stdin | tr '\0' '|'; echo " exit=$?"; printf 'a/keep.md\0' | git check-ignore -v -z --stdin | tr '\0' '|'; echo; printf 'a/keep.md\0' | git check-ignore -v -z --stdin >/dev/null; echo "exit=$?"; git check-ignore -v --stdin </dev/null; echo "empty exit=$?"
Exit: 0
Output:
    .gitignore|1|runs/|a/runs/x.sessions|.gitignore|2|!keep.md|a/keep.md| exit=0
    .gitignore|2|!keep.md|a/keep.md|
    exit=0
    empty exit=1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 18

Command:
    grep -n '"ship"' plugins/factory/scripts/landing.py | head; grep -n "def _sdlc" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    8424-    if path is None:
    8425-        return 1, None, why or ""
    8426-    _git_forget()  # what it runs may move a ref the open memo kept (310)
    8427-    uv = shutil.which("uv")
    8428-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
    8429-    env = {k: v for k, v in host_env().items() if k not in UNSET_FOR_SDLC}
    8430-    if pinned:
    8431-        env[OWN_SCRIPT_ENV] = "factory"
    8432-    try:
    8433-        done = subprocess.run(
    8434-            [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
    8435-            errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=SDLC_TIMEOUT,
    8436-        )  # fmt: skip
    8437-    except (OSError, subprocess.TimeoutExpired) as e:
    8438-        return 1, None, f"sdlc.py {args[0]} couldn't run: {e}"
    8439-    try:
    8440-        data = json.loads(done.stdout)
    8441-    except ValueError:
    8442-        data = None
    8443-    return done.returncode, data if isinstance(data, dict) else None, done.stdout + done.stderr

### Call 19

Command:
    sed -n 1,80p tests/test_work_folder.py; grep -n "^def \|^@" tests/test_work_folder.py | head -40; grep -n "^def _repo\|^def _change\|^def _fm\|^import\|^from\|^sdlc =" tests/test_sdlc.py | head
Exit: 0
Output:
    141:@pytest.mark.parametrize("rel", [".sdlc/work", "work"])
    142:def test_checkout_of_reads_the_checkout_from_either_folder(tmp_path: Path, rel: str) -> None:
    149:@pytest.mark.parametrize("rel", [".sdlc/work", "work"])
    150:def test_metrics_reads_a_change_s_own_files_under_either_folder(rel: str) -> None:
    156:@pytest.mark.parametrize("layout", ["new", "old", "both"])
    157:def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path, layout: str) -> None:
    169:def test_an_id_deleted_before_the_move_is_never_handed_out_after_it(tmp_path: Path) -> None:
    199:@pytest.mark.parametrize("path", TEXTS, ids=lambda p: str(p.relative_to(ROOT)))
    200:def test_no_text_names_the_old_folder(path: Path) -> None:
    212:def test_the_base_branch_is_resolved_once_per_checkout(tmp_path: Path, monkeypatch) -> None:
    13:from __future__ import annotations
    15:import importlib.util
    16:import json
    17:import os
    18:import re
    19:import shutil
    20:import subprocess
    21:import sys
    22:import threading
    23:import time

### Call 20

Command:
    sed -n 1,40p tests/test_suite_shape.py; grep -n "def test_ship\b\|def _shippable\|cmd_ship(" tests/test_sdlc.py | head -10
Exit: 0
Output:
                if a.arg in BUILT_IN and a.arg not in named
            ]
        return found


    @pytest.mark.portable
    def test_the_check_finds_a_fixture_never_used() -> None:
        source = (
            "def test_one(tmp_path, capsys):\n    print(tmp_path)\n\n"
            "def test_two(monkeypatch):\n    def inner():\n        monkeypatch.setenv('A', '1')\n"
    617:    assert sdlc.cmd_ship(tmp_path, "001") == 0
    630:    assert sdlc.cmd_ship(tmp_path, "001") == 1
    635:    assert sdlc.cmd_ship(tmp_path, "001") == 1
    639:    assert sdlc.cmd_ship(tmp_path, "001") == 0
    715:    assert sdlc.cmd_ship(tmp_path, "001") == 1
    727:    assert sdlc.cmd_ship(tmp_path, "001") == 0
    735:    assert sdlc.cmd_ship(tmp_path, "001") == 1
    1033:    assert sdlc.cmd_ship(root, branch[:3]) == 0
    2544:    assert sdlc.cmd_ship(root, "001") == 1
    2553:    assert sdlc.cmd_ship(root, "001") == 1

### Call 21

Command:
    sed -n 1015,1040p tests/test_sdlc.py; sed -n 2530,2560p tests/test_sdlc.py
Exit: 0
Output:
        """R5: every seed is found before any is deleted, so the first isn't lost to the second's
        refusal; ship refuses on it, and so would close."""
        ideas = IDEAS + "\n## [2026-10-04-1] [seed] Share drafts\n\nA twin.\n"
        assert _planned('[2026-10-01-1, "Share drafts"]', ideas)["refusals"]
        root, d = _seeded(tmp_path, '[2026-10-01-1, "Share drafts"]', ideas)
        assert sdlc.cmd_ship(root, "001") == 1
        assert "2 entries named 'Share drafts'" in capsys.readouterr().err
        assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == ideas


    def test_two_seeds_with_the_idea_s_title_refuse_before_any_write(tmp_path: Path, capsys) -> None:
        ideas = IDEAS + "\n## [2026-10-04-1] [seed] Reopen drafts\n\nA twin.\n"
        root, d = _seeded(tmp_path, "Reopen drafts", ideas)
        before = (d / "intent.md").read_text(encoding="utf-8")
        assert sdlc.cmd_ship(root, "001") == 1
        err = capsys.readouterr().err
        assert "2 entries named 'Reopen drafts'" in err and "lines 9, 18" in err
        assert (d / "intent.md").read_text(encoding="utf-8") == before
        assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == ideas
        assert _staged(root) == []

### Call 22

Command:
    grep -n "^def _entry\|^def _ideas\|^def _next\|^def _repo" -A12 tests/test_next_up.py | head -60
Exit: 0
Output:
    98-    sdlc.main()
    99-    return capsys.readouterr().out
    100-
    101-
    102-def _close(root: Path, name: str, idea: str) -> None:
    103-    """A change whose intent names `idea`, shipped and then closed on main: a title, quoted, or a
    --
    394:def _entry(day: str, title: str, tag: str = "idea", *lines: str) -> str:
    395-    body = "".join(f"{line}\n" for line in lines)
    396-    return f"## [{day}-1] [{tag}] {title}\n\nWhy it's worth doing.\n{body}\n"
    397-
    398-
    399-@pytest.mark.portable
    400-def test_priority_reads_high_med_low_and_reports_a_bad_word(tmp_path: Path) -> None:
    401-    root = _repo(tmp_path)
    402-    _ideas(
    403-        root,
    404-        _entry("2026-10-01", "Reopen drafts", "idea", "Priority: High"),
    405-        _entry("2026-10-02", "Share drafts", "idea", "Priority: urgent"),
    406-        _entry("2026-10-03", "Sync drafts", "idea", "Priority: med"),

### Call 23

Command:
    uv run --group dev pytest -q tests/test_folder_ignores.py -x 2>&1 | tail -15
Exit: 0
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4429/test_folder_ignores_names_the_0')

        @pytest.mark.portable
        def test_folder_ignores_names_the_rule(tmp_path: Path) -> None:
            root = _repo(tmp_path, "runs/\n")
    >       hits = sdlc.folder_ignores(root)
                   ^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'sdlc_folder_ignores' has no attribute 'folder_ignores'

    tests/test_folder_ignores.py:72: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_folder_ignores.py::test_folder_ignores_names_the_rule - Att...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 0.68s

### Call 24

Command:
    sed -n 1415,1430p scripts/factory_records.py; tail -5 scripts/factory_records.py; sed -n 8240,8256p scripts/sdlc.py
Exit: 0
Output:
        except OSError:
            return []
        return [card for f in folders if (card := seed_draft(f, now)) is not None]
        """`scripts/factory_records.py`, the one reader of a factory run's files, by path like
        `metrics.py`, and pure like it: nothing is bound into it. The board and close read it through
        their binding, as `sdlc.factory_records`, so a test's stand-in here reaches them too."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_factory_records", PLUGIN_DIR / "scripts" / "factory_records.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    factory_records = _load_factory_records()
    # Bound here so `retro` reads them, and its tests can stand in for them, by these names.
    _project_dirs = metrics._project_dirs


    class _Names:

### Call 25

Command:
    python3 - <<'EOF'
    import re
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    if work_ignored(home):
            print(f"⚠  {ignored_message(home)}", file=sys.stderr)
            return 1
    '''
    new='''    if work_ignored(home):
            print(f"⚠  {ignored_message(home)}", file=sys.stderr)
            return 1
        # Nor while a rule ignores part of one: the change would land with that part missing (335).
        if hits := folder_ignores(home):
            print(f"⚠  {ignores_message(hits)}", file=sys.stderr)
            return 1
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    ignored = work_ignored(root)
        if ignored:
            warnings.append(ignored_message(root))
    '''
    new='''    ignored = work_ignored(root)
        if ignored:
            warnings.append(ignored_message(root))
        ignores = folder_ignores(root)
        if ignores:
            warnings.append(ignores_message(ignores))
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''            "ignored": ignored,
                "register"'''
    new='''            "ignored": ignored,
                # Each rule that ignores part of a change's folder, `folder_ignores()`'s hits (335).
                "ignores": ignores,
                "register"'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    if work_ignored(root):
            problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
    '''
    new='''    if work_ignored(root):
            problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
        elif hits := folder_ignores(root):
            problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignores_message(hits)})
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    factory, ignored = factory_enabled(home)[0], work_ignored(home)
    '''
    new='''    # An ignored part of a change's folder too: `new` refuses on either (335).
        factory = factory_enabled(home)[0]
        ignored = work_ignored(home) or bool(folder_ignores(home))
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    ignored = work_ignored(home)
        if ignored is None:
            item("work", "n/a", "not a git repo")
        elif not ignored:
            item("work", "ok", f"{work_rel(home)}/ is committed", required=True)
        else:
            item("work", "missing", ignored_message(home), required=True)
    '''
    new='''    ignored = work_ignored(home)
        if ignored is None:
            item("work", "n/a", "not a git repo")
        elif ignored:
            item("work", "missing", ignored_message(home), required=True)
        elif hits := folder_ignores(home):
            item("work", "missing", ignores_message(hits), required=True)
        else:
            item("work", "ok", f"{work_rel(home)}/ is committed", required=True)
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    unnamed = [p for p in unclaimed if p not in add and p not in leave]
        if unnamed:
            print(
                f"⚠  untracked outside the change's folder: {', '.join(unnamed)}. Name each with "
                "--add PATH to commit it with the change, or --leave PATH to keep it out, and "
                "re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1
    '''
    new=old+'''    # Nor is the folder staged with a part git would skip: a record lost to a host's ignore rule
        # can't be had back once the worktree is gone (335).
        unread: list[str] = []
        hits = folder_ignores(tree, path, unread)
        if hits is None:
            print(
                f"⚠  git couldn't say which of {path.name}'s files it ignores, so some may never "
                f"reach the commit: {'; '.join(unread) or 'no reason given'}. Not stamping.",
                file=sys.stderr,
            )
            return 1
        if hits:
            print(f"⚠  {ignores_message(hits, every=True)}. Not stamping.", file=sys.stderr)
            return 1
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n '"sdlc:intent"' scripts/sdlc.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    grep -rn "READS_CONFIG" --include=*.py . | grep -v "\.venv" | head -5
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 27

Command:
    git grep -n "READS_CONFIG" | head -5; git grep -n "work.ignored" -- skills docs | head
Exit: 0
Output:
    .sdlc/REVIEW.md:19:  `READS_CONFIG`; a host specific guessed instead of asked.
    AGENTS.md:458:  must run its script's `config` and name the config keys listed in `READS_CONFIG`.
    tests/test_skills.py:93:READS_CONFIG = {
    tests/test_skills.py:456:@pytest.mark.parametrize("name", sorted(READS_CONFIG))
    tests/test_skills.py:463:    for key in READS_CONFIG[name]:
    skills/intent/SKILL.md:79:open changes in other worktrees are listed by `status`. If `config` says `work.ignored: true`, stop

### Call 28

Command:
    sed -n 93,105p tests/test_skills.py; sed -n 76,84p skills/intent/SKILL.md; git grep -n "gitignored\|is ignored\|ignored_message\|ignore" -- skills/status/SKILL.md skills/setup/drafts.md docs/REFERENCE.md | head -20
Exit: 0
Output:
    nudge never stops this skill.

    **`.sdlc/work/` is committed**: each change's folder lives on its own branch, in its own worktree, and
    open changes in other worktrees are listed by `status`. If `config` says `work.ignored: true`, stop
    here and say why: `new` refuses while `.sdlc/work/` is in `.gitignore`, and better now than after the
    human has approved a draft.

    If an open change already covers this, say so and ask whether to extend that intent instead of
    opening a second one. Two intents for one change is the failure this step prevents.
    docs/REFERENCE.md:63:prepare = "npm pack"                        # optional: run by /sdlc:release after after_bump; builds into untracked or ignored paths only; what it prints is shown at /sdlc:publish; {version}, {tag}
    docs/REFERENCE.md:312:A check may ignore it and behave exactly as before. One that starts a worker per core can take
    docs/REFERENCE.md:360:holder is `unknown`, and an `UNTIL` that won't read is noted and ignored. The factory then parks the
    docs/REFERENCE.md:526:`.claude/worktrees/` line to `.gitignore`. A block is a `##`, `###` or `####` section, or a
    docs/REFERENCE.md:746:while `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a nits
    docs/REFERENCE.md:1121:`.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new`
    docs/REFERENCE.md:1122:refuses an ignored `.sdlc/work/`, and `sdlc.py vet` flags it. The main checkout stays on `main`:
    skills/setup/drafts.md:132:- **`.gitignore`**: a `.claude/worktrees/` line, where each change's worktree lives. Never `.sdlc/work/`:
    skills/setup/drafts.md:133:  a change's artifacts are committed with it, and `readiness` reports an ignored `.sdlc/work/`.
    skills/status/SKILL.md:97:its own check would teach you to ignore the check), so `status` is the only place they surface —
    skills/status/SKILL.md:105:If `check` reports `.sdlc/work/ is gitignored`, the repo isn't set up for the plugin: recommend

### Call 29

Command:
    sed -n 103,108p skills/status/SKILL.md; sed -n 1118,1124p docs/REFERENCE.md; sed -n 744,748p docs/REFERENCE.md
Exit: 0
Output:
    prose without the strikethrough still counts, so read the number as a ceiling.

    If `check` reports `.sdlc/work/ is gitignored`, the repo isn't set up for the plugin: recommend
    `/sdlc:setup`, which says what else is missing, and stop. `/sdlc:intent` would be refused.

    If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and pick
    cut past 40 lines. It writes nothing, and refuses a `findings.md` that won't
    read as `--question` does.

    `.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new`
    refuses an ignored `.sdlc/work/`, and `sdlc.py vet` flags it. The main checkout stays on `main`:
    close fast-forwards it there, and refuses while it is on another branch or has uncommitted changes.

    enabled (`factory_enabled()`, the settings files alone), which opens and builds it behind one
    question, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`
    while `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a nits
    line stays `/sdlc:intent pay down the [<theme>] nits`. A seed another lead's draft folder holds
    (under `.sdlc/reports/seeds/`, where `/sdlc-factory:build <id> …` drafts a group before the change

### Call 30

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
    rep('skills/intent/SKILL.md', '''open changes in other worktrees are listed by `status`. If `config` says `work.ignored: true`, stop
    here and say why: `new` refuses while `.sdlc/work/` is in `.gitignore`, and better now than after the
    human has approved a draft.''', '''open changes in other worktrees are listed by `status`. If `config` says `work.ignored: true`, or
    lists any rule in `work.ignores`, stop here and say why, naming each rule's file, line and pattern:
    `new` refuses while `.sdlc/work/`, or any part of a change's folder (its `runs/`, `build/`, a
    record), is ignored, and better now than after the human has approved a draft.''')
    rep('skills/status/SKILL.md', '''If `check` reports `.sdlc/work/ is gitignored`, the repo isn't set up for the plugin: recommend''',
    '''If `check` reports `.sdlc/work/ is gitignored`, or an `ignored` problem naming a rule that ignores
    part of a change's folder, the repo isn't set up for the plugin: recommend''')
    rep('skills/setup/drafts.md', '''  a change's artifacts are committed with it, and `readiness` reports an ignored `.sdlc/work/`.''',
    '''  a change's artifacts are committed with it, and `readiness` reports an ignored `.sdlc/work/`. A
      rule `readiness` names for ignoring part of a change's folder (a bare `runs/` or `build/`) is
      the host's to narrow, to the folder it was meant for: propose that edit, never a `!` line.''')
    rep('docs/REFERENCE.md', '''`.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new`
    refuses an ignored `.sdlc/work/`, and `sdlc.py vet` flags it.''', '''`.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new`
    refuses an ignored `.sdlc/work/`, and `sdlc.py vet` flags it. Nor may any rule ignore part of a
    change's folder (a bare `runs/` or `build/` meant for a folder of the host's own matches every
    change's too): `new` refuses, and `config` (`work.ignores`), `vet`, `status` and `readiness` name
    each such rule by its file, line and pattern, from `git check-ignore -v`. `sdlc.py ship`, and so
    the factory's landing, refuses to stage a folder holding a plugin file git would skip, or one a
    rule would catch later, naming each; a host's own dotfile there (`.DS_Store`) is never asked
    about. The fix is the host's: narrow the rule.''')
    rep('docs/REFERENCE.md', '''while `.sdlc/work/` is ignored and''', '''while `.sdlc/work/`, or part of a change's folder, is ignored, and''')
    rep('tests/test_skills.py', '''        "work.register",
            "factory.enabled",
        ],
        "sdlc:spec": [''', '''        "work.register",
            "factory.enabled",
            "work.ignores",
        ],
        "sdlc:spec": [''')
    EOF
    uv run --group dev pytest -q tests/test_folder_ignores.py 2>&1 | tail -15
Exit: 0
Output:
            said = capsys.readouterr()
            assert FIX not in said.out + said.err and "check-ignore" not in said.out + said.err
            assert _config(root, capsys)["work"]["ignores"] == []
    >       assert sdlc.analyze(root)["problems"] == []
    E       AssertionError: assert [{'dir': '.cl...ge: shipped'}] == []
    E
    E         Left contains one more item: {'dir': '.claude/worktrees/001-thing/.sdlc/work/001-thing', 'kind': 'unfilled artifact', 'detail': 'intent.md is still the template at stage: shipped'}
    E         Use -v to get more diff

    tests/test_folder_ignores.py:272: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_folder_ignores.py::test_folder_ignores_names_the_rule - Fil...
    FAILED tests/test_folder_ignores.py::test_config_lists_ignored_parts_of_the_folder
    FAILED tests/test_folder_ignores.py::test_a_clean_repo_sees_nothing_new - Ass...
    3 failed, 11 passed in 7.91s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_folder_ignores.py -k "names_the_rule or config_lists" 2>&1 | grep -E "Error|^E " | head -20
Exit: 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-4431/test_folder_ignores_names_the_0/clean/repo'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileNotFoundError
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-4431/test_config_lists_ignored_part0/clean/repo'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileNotFoundError

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_folder_ignores.py'
    s=open(p).read()
    for old,new in [('''    root = tmp_path / "repo"
        root.mkdir()''','''    root = tmp_path / "repo"
        root.mkdir(parents=True)'''),
    ('''    assert _config(root, capsys)["work"]["ignores"] == []
        assert sdlc.analyze(root)["problems"] == []
    ''','''    assert _config(root, capsys)["work"]["ignores"] == []
        assert sdlc.analyze(root)["problems"] == [] and sdlc.analyze(tree)["problems"] == []
    ''')]:
        assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_folder_ignores.py 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: assert ([{'dir': '.cl...ge: shipped'}] == []
    E
    E         Left contains one more item: {'dir': '.claude/worktrees/001-thing/.sdlc/work/001-thing', 'kind': 'unfilled artifact', 'detail': 'intent.md is still the template at stage: shipped'}
    E         Use -v to get more diff)
    1 failed, 13 passed in 2.28s

### Call 33

Command:
    python3 - <<'EOF'
    p='tests/test_folder_ignores.py'
    s=open(p).read()
    old='''    root = _repo(tmp_path)
        capsys.readouterr()
        tree, _ = _opened(root)
        assert sdlc.cmd_ship(tree, "001") == 0
        said = capsys.readouterr()
        assert FIX not in said.out + said.err and "check-ignore" not in said.out + said.err
        assert _config(root, capsys)["work"]["ignores"] == []
        assert sdlc.analyze(root)["problems"] == [] and sdlc.analyze(tree)["problems"] == []
    '''
    new='''    root = _repo(tmp_path)
        assert sdlc.analyze(root)["problems"] == []
        assert _config(root, capsys)["work"]["ignores"] == []
        tree, _ = _opened(root)
        assert sdlc.cmd_ship(tree, "001") == 0
        said = capsys.readouterr()
        assert FIX not in said.out + said.err and "check-ignore" not in said.out + said.err
        assert not [p for p in sdlc.analyze(tree)["problems"] if p["kind"] == "ignored"]
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_folder_ignores.py
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed in 2.23s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 1.67s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: {'change': '001-kept', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0 == 1)
    1 failed in 1.39s

### Call 37

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M skills/setup/drafts.md
     M skills/status/SKILL.md
     M tests/test_land.py
     M tests/test_skills.py
    ?? .sdlc/work/335-change-folder-paths-ignored/
    ?? tests/test_folder_ignores.py
     docs/REFERENCE.md          |  10 +++-
     scripts/factory_records.py |  14 ++++++
     scripts/sdlc.py            | 123 +++++++++++++++++++++++++++++++++++++++++++--
     skills/intent/SKILL.md     |   7 +--
     skills/setup/drafts.md     |   4 +-
     skills/status/SKILL.md     |   3 +-
     tests/test_land.py         |  21 ++++++++
     tests/test_skills.py       |   1 +
     8 files changed, 172 insertions(+), 11 deletions(-)

### Call 38

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    E501 Line too long (101 > 100)
      --> tests/test_folder_ignores.py:95:101
       |
    93 |     _git(root, "add", "-f", ".sdlc/work/001-thing/spec.md")
    94 |     shown = {h["path"] for h in sdlc.folder_ignores(root, folder)}
    95 |     assert ".sdlc/work/001-thing/spec.md" not in shown, "a tracked file is staged whatever the rules"
       |                                                                                                     ^
    96 |     assert ".sdlc/work/001-thing/plan.md" in shown
       |

    Found 1 error.

### Call 39

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    All checks passed!
    160 files already formatted

### Call 40

Command:
    uv run --group dev pytest -q -n 4 tests/test_folder_ignores.py tests/test_skills.py tests/test_modules.py tests/test_work_folder.py tests/test_windows.py tests/test_readiness.py tests/test_next_up.py tests/test_land.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 16%]
    ........................................................................ [ 22%]
    ........................................................................ [ 28%]
    ........................................................................ [ 33%]
    ........................................................................ [ 39%]
    ........................................................................ [ 45%]
    ........................................................................ [ 50%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 67%]
    ........................................................................ [ 73%]
    ........................................................................ [ 79%]
    ........................................................................ [ 84%]
    ........................................................................ [ 90%]
    ........................................................................ [ 96%]
    ..................................................                       [100%]
    1274 passed in 94.48s (0:01:34)

### Call 41

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 335
Exit: 1
Output:
        def _shipped_change(root: Path, slug: str = "thing") -> tuple[Path, str]:
            """A change opened in its worktree, shipped, and committed there with its folder, as
            /sdlc:ship leaves it."""
    >       assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_new at 0x110a72980>(PosixPath('<tmp>/pytest-of-<user>/pytest-4441/popen-gw3/test_close_removes_a_worktree_0/repo'), 'thing', 1, None, worktree=True)
    E        +    where <function cmd_new at 0x110a72980> = sdlc.cmd_new

    tests/test_sdlc.py:1027: AssertionError
    ----------------------------- Captured stderr call -----------------------------
    ⚠  .gitignore:4 `build/` ignores .sdlc/work/000-probe/build/gate.md and 1 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file
    =========================== short test summary info ============================
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[main]
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[master]
    FAILED tests/test_config_resolution.py::test_a_review_in_work_is_read_in_the_checkout_it_runs_in
    FAILED tests/test_sdlc.py::test_ship_stamps_in_place - AssertionError: assert...
    FAILED tests/test_sdlc.py::test_ship_refuses_without_a_release_impact_then_ships_once_set
    FAILED tests/test_sdlc.py::test_ship_refuses_while_an_item_is_undone_then_ships_once_each_is_answered
    FAILED tests/test_sdlc.py::test_close_removes_a_worktree_holding_only_ignored_files
    7 failed, 5450 passed, 55 skipped in 354.82s (0:05:54)

### Call 42

Command:
    uv run --group dev pytest -q -x "tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[main]" tests/test_config_resolution.py::test_a_review_in_work_is_read_in_the_checkout_it_runs_in 2>&1 | grep -E "^E |⚠|Error" | head -20
Exit: 0
Output:
    E       AssertionError: assert {'dir': '/pri...res': [], ...} == {'dir': '/pri...ork/inbox.md'}
    E
    E         Omitting 4 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'ignores': []}
    E         Use -v to get more diff
    tests/test_adoption.py:179: AssertionError

### Call 43

Command:
    sed -n 165,185p tests/test_adoption.py; uv run --group dev pytest -q tests/test_config_resolution.py::test_a_review_in_work_is_read_in_the_checkout_it_runs_in 2>&1 | grep -E "^E |⚠|^>" | head -20
Exit: 0
Output:
        out = json.loads(cfg.stdout)
        assert out["config_file"] is None
        commands = dict(out["commands"])
        assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
        assert all(v is None for v in commands.values())
        assert out["docs"]["review"]["source"] == "plugin"
        assert out["work"] == {
            "dir": str(root / ".sdlc" / "work"),
            "rel": ".sdlc/work",
            "ignored": False,
            "register": str(root / ".sdlc" / "work" / "inbox.md"),
        }
        assert out["git"] == {"base": trunk, "base_source": "detected", "attribution": None,
    >       assert out["work"] == {
    E       AssertionError: assert {'dir': '/pri...res': [], ...} == {'dir': '/pri...ork/inbox.md'}
    E
    E         Omitting 4 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'ignores': []}
    E         Use -v to get more diff

### Call 44

Command:
    grep -n 'tree = Path(_git(path, "rev-parse", "--show-toplevel") or checkout_of(path))' scripts/sdlc.py; grep -n "unread: list\[str\] = \[\]" -A3 scripts/sdlc.py; grep -n '"ignored": False,' tests/test_adoption.py tests/test_config_resolution.py
Exit: 0
Output:
    5315:    tree = Path(_git(path, "rev-parse", "--show-toplevel") or checkout_of(path))
    5373:    unread: list[str] = []
    5374-    hits = folder_ignores(tree, path, unread)
    5375-    if hits is None:
    5376-        print(
    tests/test_adoption.py:182:        "ignored": False,
    tests/test_config_resolution.py:231:        "ignored": False,

### Call 45

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
    rep('scripts/sdlc.py','''    tree = Path(_git(path, "rev-parse", "--show-toplevel") or checkout_of(path))
    ''','''    top = _git(path, "rev-parse", "--show-toplevel")
        tree = Path(top or checkout_of(path))
    ''')
    rep('scripts/sdlc.py','''    # can't be had back once the worktree is gone (335).
        unread: list[str] = []
        hits = folder_ignores(tree, path, unread)
    ''','''    # can't be had back once the worktree is gone (335). Outside git there is no commit to lose
        # a file from, so nothing to ask.
        unread: list[str] = []
        hits = folder_ignores(tree, path, unread) if top else []
    ''')
    for p in ('tests/test_adoption.py','tests/test_config_resolution.py'):
        s=open(p).read()
        i=s.index('"ignored": False,')
        line_start=s.rindex("\n",0,i)+1
        indent=s[line_start:i]
        rep(p,'"ignored": False,\n', '"ignored": False,\n'+indent+'"ignores": [],\n')
    EOF
    sed -n 1784,1800p tests/test_sdlc.py
Exit: 0
Output:
    ) -> None:
        """A real worktree has a .venv symlink, local settings and build output, all gitignored.
        `git worktree remove` without --force must still take it, and the precondition must not call
        it dirty."""
        root = _repo(tmp_path)
        (root / ".gitignore").write_text(
            ".claude/worktrees/\n.venv\nlocal.toml\nbuild/\n", encoding="utf-8"
        )
        _git(root, "add", ".gitignore")
        _git(root, "commit", "-q", "-m", "ignore")
        tree, branch = _shipped_change(root)
        (root / ".venv").mkdir()
        (tree / ".venv").symlink_to(root / ".venv")
        (tree / "local.toml").write_text("[env]\n", encoding="utf-8")
        (tree / "build").mkdir()
        (tree / "build" / "manifest.json").write_text("{}", encoding="utf-8")
        monkeypatch.chdir(root)

### Call 46

Command:
    uv run --group dev pytest -q -n 4 "tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close" tests/test_config_resolution.py::test_a_review_in_work_is_read_in_the_checkout_it_runs_in tests/test_sdlc.py::test_ship_stamps_in_place tests/test_sdlc.py::test_ship_refuses_without_a_release_impact_then_ships_once_set tests/test_sdlc.py::test_ship_refuses_while_an_item_is_undone_then_ships_once_each_is_answered tests/test_sdlc.py::test_close_removes_a_worktree_holding_only_ignored_files tests/test_folder_ignores.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 9.74s

### Call 47

Command:
    python3 - <<'EOF'
    p='.sdlc/work/335-change-folder-paths-ignored/plan.md'
    s=open(p).read()
    old='''- Tests: `tests/test_work_folder.py` (R1–R3, R9–R11, R13, R14), `tests/test_sdlc.py` (R4–R6),
      `tests/test_readiness.py` (R7), `tests/test_next_up.py` (R8), `tests/test_land.py` (R12).'''
    new='''- Tests: `tests/test_folder_ignores.py` (new: R1–R11, R13, R14, one repo fixture for all),
      `tests/test_land.py` (R12), `tests/test_skills.py` (R15's `READS_CONFIG` entry).
    - Existing tests that change: `tests/test_adoption.py` and `tests/test_config_resolution.py`
      compare `config`'s whole `work` dict, which gains `ignores: []` (R5);
      `tests/test_sdlc.py::test_close_removes_a_worktree_holding_only_ignored_files` ignored a bare
      `build/`, the very rule `new` now refuses, so it ignores the anchored `/build/` instead.
    - Ship outside git (a folder `rev-parse --show-toplevel` finds no checkout for, as several ship
      tests use) asks nothing: there is no commit to lose a file from. R11's refusal is for a git
      checkout that can't answer.'''
    assert s.count(old)==1; s=s.replace(old,new)
    s=s.replace("- R1, R14: `test_folder_ignores_names_the_rule` (portable).","All in `tests/test_folder_ignores.py` but R12 (`tests/test_land.py`) and R15.\n\n- R1, R14: `test_folder_ignores_names_the_rule` (portable).")
    s=s.replace("- R4: `test_new_refuses_while_part_of_the_folder_is_ignored`.","- R4: `test_new_refuses_while_part_of_the_folder_is_ignored`, `test_an_ignored_folder_is_named_alone`.")
    s=s.replace("- R9: `test_ship_refuses_a_folder_with_an_ignored_file`.","- R9: `test_ship_refuses_a_folder_with_an_ignored_file`,\n  `test_ship_refuses_a_rule_on_a_record_not_yet_written`.")
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 335 2>&1 | tail -8
Exit: 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 49

Command:
    uv run --group dev pytest -q -n 4 tests/test_folder_ignores.py tests/test_land.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_work_folder.py tests/test_readiness.py tests/test_next_up.py tests/test_adoption.py tests/test_config_resolution.py tests/test_sdlc.py
Exit: 0
Output:
    ........................................................................ [ 21%]
    ........................................................................ [ 26%]
    ........................................................................ [ 30%]
    ........................................................................ [ 35%]
    ........................................................................ [ 39%]
    ........................................................................ [ 43%]
    ........................................................................ [ 48%]
    ........................................................................ [ 52%]
    ........................................................................ [ 57%]
    ........................................................................ [ 61%]
    ........................................................................ [ 65%]
    ........................................................................ [ 70%]
    ........................................................................ [ 74%]
    ........................................................................ [ 79%]
    ........................................................................ [ 83%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 96%]
    .......................................................                  [100%]
    1639 passed in 205.00s (0:03:24)

### Call 50

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    393 files already formatted

