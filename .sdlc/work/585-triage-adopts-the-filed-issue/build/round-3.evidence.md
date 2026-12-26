# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2010d1f4-b5f9-4836-b878-a81dfd8f9e92
Task: rework

### Call 1

Command:
    cat .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-2/verified.md; sed -n '/CHANGE/,/^## Notes/p' .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-2/security.md; git diff --stat HEAD -- scripts/register_github.py | tail -1
Exit: 0
Output:
    - CHANGE: scripts/register_github.py:988 (`filed_by_someone`), scripts/sdlc.py:13925 (`_closes_report`), plugins/factory/scripts/factory.py:2587 (`cmd_start`): A filer who closes their own issue can still clear R11's `issue` signal on a cha
      - **Record N while it can still be read.** In `cmd_start`, next to `record_closes()`, call `record_own_issue(root, folder, own)` when `sdlc.py closes <id>` reports `filed`. A later close by the filer then can't erase it. The same applies
      - **Err towards the signal.** In `_closes_report()`, when the change's intent names a seed (`idea:`) and its own number is missing from the open view, set `filed_unread` (for example "#N isn't open in the register") rather than nothing. T
      - **Test it.** Add a test where the own issue is `CLOSED` after take-up and the landing still carries `issue`.

    ## Notes
    - **Tampering (state).** The filer closing the issue is the CHANGE above.
    - **Injection.** None. Bodies go through `--body-file -` on stdin, `issue()` uses `str(int(number))`, and no shell is involved. The new comment wording is fixed text, and nothing names the agent.

    **Low.**
    - **A seed id can still be stolen if a run stops at the wrong moment.** `filed()` labels the issue before `post()` puts the entry on it. If a run stops between the two, `view()` falls back to `said`, the body marker the filer wrote. A plant
    - **D2 (Windows `\r\n`)** is a fidelity issue, not a security one, as noted in round 1.

    **What I checked and ran.**
    - **Read:** the round-1 review, `round-2.md`, `decisions.md`, `spec.md`, the round-2 gate record (PASS, `Scope: round`), and the diffs of `register_github.py`, `sdlc.py`, `trackers/github.py`, `landing.py`, `factory.py` and `autopilot.py`.
    - **Ran:** a scratch script (since deleted) that calls `view()` on holders in each state. A `CLOSED` holder drops out of `issues` while an `OPEN` one stays. `holders()` only lists `--state open` anyway.

    I ran no gate or tests.
     1 file changed, 151 insertions(+), 7 deletions(-)

### Call 2

Command:
    grep -n "record_closes(root, folder)" -B12 -A6 plugins/factory/scripts/factory.py | head -70; grep -n '"idea"\|"fixes"' scripts/sdlc.py | sed -n 1,12p
Exit: 0
Output:
    11158-        try:
    11159:            record_closes(root, folder)
    11160-        except OSError as e:
    11161-            return emit(
    11162-                {"refusals": [f"couldn't record the intent's closes: in the ledger: {e}"]}, 1
    11163-            )
    11164-        # What a new session starts with, before it runs (454 R5): the last check that can refuse.
    11165-        if not resumed:
    1582:        "idea": "",
    1592:        "fixes": [],
    1625:    rec["idea"] = (rec["ideas"] or [""])[0]
    1695:    rec["fixes"] = frontmatter_list(text, "fixes") or []
    1696:    if rec["fixes"] and rec["stage"] not in ("shipped", "dropped"):
    1698:        for f in rec["fixes"]:
    1755:    "idea": ("idea", "Step 3 — Draft and show it", "[idea]"),
    2472:    return [v for v in frontmatter_list(text, "idea") or [] if v.strip()]
    2483:    return list(rec.get("ideas") or ([rec["idea"]] if rec.get("idea") else []))
    2582:    return "bug" if is_bug(entry) else "nit" if is_nit(entry) else "idea"
    4267:            kind = "idea" if entry["status"] == "seed" else entry["status"]
    7394:    for fixed in frontmatter_list(stamped, "fixes") or []:

### Call 3

Command:
    grep -n "\"register\"\|register_backend\|backend" plugins/factory/scripts/factory.py | head -10; grep -n "def _sdlc" -A15 plugins/factory/scripts/factory.py | head -25
Exit: 0
Output:
    12335:# A base branch's config that may set `[register] backend = "issues"` (558 R18): only then is
    12337:ISSUES_BACKEND_RE = re.compile(r'^\s*backend\s*=\s*"issues"', re.M)
    12341:    """Whether the register is on GitHub issues, as `sdlc.py config`'s `register.backend` says
    12350:    return ((cfg or {}).get("register") or {}).get("backend") == "issues"
    11605:def _sdlc(
    11606-    args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None,
    11607-    timeout: int | None = None,
    11608-) -> tuple[int, dict | None, str]:  # fmt: skip
    11609-    """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
    11610-    JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
    11611-    `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
    11612-    so this version answers it too; `cpus`, a step's share of the machine, is set as `SDLC_CPUS`
    11613-    over any value already there, for the acceptance checks `accept` runs (355 R11); `timeout`,
    11614-    the seconds it may take, `SDLC_TIMEOUT` without one."""
    11615-    path, why = sdlc_path()
    11616-    if path is None:
    11617-        return 1, None, why or ""
    11618-    _git_forget()  # what it runs may move a ref the open memo kept (310)
    11619-    uv = shutil.which("uv")
    11620-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]

### Call 4

Command:
    sed -n 12330,12360p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """Whether the register is on GitHub issues, as `sdlc.py config`'s `register.backend` says
        (558 R18), asked only when the base branch's config names that value."""
        main = main_checkout(root)
        base = _base(main)
        # The argv the base's other `[review]` and `[git]` readers give, so a step's memo answers it.
        text = _git(main, "show", f"{base}:{SDLC_CONFIG.as_posix()}") if base else None
        if not text or not ISSUES_BACKEND_RE.search(text):
            return False
        _, cfg, _ = _sdlc(["config"], main)
        return ((cfg or {}).get("register") or {}).get("backend") == "issues"


    def register_text(root: Path) -> str:
        """The register's text, the one way every factory reader reads it (558 R18): with the register
        on GitHub issues, what `sdlc.py entries` prints of the main checkout's ("" when it can't
        answer); else the checkout `root`'s file, as before."""
        if register_on_issues(root):
            code, _, said = _sdlc(["entries"], main_checkout(root))
            return said if code == 0 else ""
        path = root / INBOX

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    anchor = 'SPLIT = ("## [2026-12-02-2]'
    new = '''def test_a_closed_own_issue_is_filed_unread(tmp_path, gh, capsys) -> None:
        """585 R11 (round 2): a filer who closes their own issue after a change took it drops it out of
        the open register, so preflight can't tell whether someone filed it: `filed_unread` says so for
        a change that takes a seed, never nothing; a change taking no seed gets neither."""
        root, folder = _taken(tmp_path, capsys)
        state = json.loads((tmp_path / "gh.json").read_text())
        next(i for i in state["issues"] if i["number"] == 10)["state"] = "CLOSED"
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink()
        said = sdlc._closes_report(root, folder)
        assert "filed" not in said and "#10 isn't open" in said.get("filed_unread", ""), said
        capsys.readouterr()
        assert sdlc.cmd_new(root, "plain", 1, None, worktree=True) == 0, capsys.readouterr()
        plain = next((root / ".claude" / "worktrees").glob("*-plain"))
        said = sdlc._closes_report(root, plain / ".sdlc" / "work" / plain.name)
        assert "filed" not in said and "filed_unread" not in said, said


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1), encoding="utf-8")
    EOF
    cat >> tests/test_land.py <<'EOF'


    def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys) -> None:
        """585 R11 (round 2): `start` on a change `/sdlc:intent` opened on an issue someone filed
        records that issue in the ledger while it can be read, so the filer closing it later still
        leaves the landing's `issue` signal on, through `intent_closes()`."""
        import json as _json

        import test_register_github as trg

        root, folder = trg._taken(tmp_path, capsys)
        intents.write(folder / "intent.md")
        tree = folder.parents[2]
        assert factory.intent_closes(folder) is None
        factory.record_filed_issue(tree, folder)
        assert factory.intent_closes(folder) == "[10]", factory.intent_closes(folder)
        factory.record_filed_issue(tree, folder)
        assert factory.recorded_closes(folder) == ["[10]"], "once"
        state = _json.loads((tmp_path / "gh.json").read_text())
        next(i for i in state["issues"] if i["number"] == 10)["state"] = "CLOSED"
        (tmp_path / "gh.json").write_text(_json.dumps(state), encoding="utf-8")
        kinds: list[str] = []
        cfg = factory.load_config(tree)[0]
        factory.landing.land_signals(folder, tree, "READY", cfg, pre={"closes": {}}, kinds=kinds)
        assert "issue" in kinds, kinds
        # `start` itself records it, beside the intent's `closes:`.
        other = tmp_path / "other"
        other.mkdir()
        root2, folder2 = trg._taken(other, capsys)
        intents.write(folder2 / "intent.md")
        calls = []
        real = factory.record_filed_issue
        factory.record_filed_issue = lambda r, f: calls.append(f.name) or real(r, f)
        try:
            code, out = _run(capsys, factory.cmd_start, root2, "010", "build")
        finally:
            factory.record_filed_issue = real
        assert calls == ["010-keep-pins"], (calls, out)
        assert factory.intent_closes(folder2) == "[10]", out
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_land.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert ('filed' not in {'change': '010-keep-pins', 'closes': []} and "#10 isn't open" in '')
    E       AttributeError: module 'factory_landing' has no attribute 'record_filed_issue'
    2 failed in 4.00s

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    t = p.read_text()
    o = '''def filed_by_someone(root: Path, number: int) -> bool:
        """Whether issue `number` is a change's issue someone filed (585 R11): the seed entry it holds
        was filed from it (`filed_from_itself()`), or its body holds `FILED_MARK`, as the copy readers
        read has it. The entry decides even once the filer has edited the mark out of their body, or
        planted a seed marker in it. Raises `OSError` when it can't be read."""
        seen = view(_holders(root))
        holder = seen["issues"].get(number) or {}
    '''
    n = '''def filed_by_someone(root: Path, number: int) -> bool | None:
        """Whether issue `number` is a change's issue someone filed (585 R11): the seed entry it holds
        was filed from it (`filed_from_itself()`), or its body holds `FILED_MARK`, as the copy readers
        read has it. The entry decides even once the filer has edited the mark out of their body, or
        planted a seed marker in it. None when the issue isn't open in the register, which a filer
        closing their own issue makes so: it can't be told. Raises `OSError` when it can't be read."""
        seen = view(_holders(root))
        holder = seen["issues"].get(number)
        if holder is None:
            return None
    '''
    assert o in t
    p.write_text(t.replace(o, n), encoding="utf-8")
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    o = '''    """The issues change `path`'s `closes:` line names, with titles where the tracker answers,
        for `closes` and `preflight`. With the register on issues, `filed: [N]` when the change's own
        issue N is one someone filed (585 R11), or `filed_unread` with why it can't be told."""'''
    n = '''    """The issues change `path`'s `closes:` line names, with titles where the tracker answers,
        for `closes` and `preflight`. With the register on issues, `filed: [N]` when the change's own
        issue N is one someone filed (585 R11), or `filed_unread` with why it can't be told: the
        register can't be read, or, for a change taking a seed (`idea:` or `fixes:`), N isn't open in
        it, as when its filer closed it. It errs towards the factory's `issue` signal."""'''
    o2 = '''        try:
                if register_github.filed_by_someone(home, own):
                    out["filed"] = [own]
            except OSError as e:
                out["filed_unread"] = str(e)'''
    n2 = '''        try:
                filed = register_github.filed_by_someone(home, own)
            except OSError as e:
                out["filed_unread"] = str(e)
            else:
                if filed:
                    out["filed"] = [own]
                elif filed is None and (rec.get("ideas") or rec.get("idea") or rec.get("fixes")):
                    out["filed_unread"] = (
                        f"#{own} isn't open in the register, so whether someone filed it can't be told"
                    )'''
    assert o in t and o2 in t
    p.write_text(t.replace(o, n).replace(o2, n2), encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_register_github.py::test_preflight_names_a_filed_own_issue 2>&1 | grep -E "^E  +assert|^E  .*Error|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert ('filed' not in {'change': '010-keep-pins', 'closes': []} and "#10 isn't open" in '')
    1 failed, 1 passed in 2.91s

### Call 7

Command:
    grep -n "seed" scripts/sdlc.py | grep -n "idea\|intent" | head -10
Exit: 0
Output:
    2:220:# `[seed]` (what ideas were tagged before) for good.
    3:223:# older intent's `idea:` may hold a whole heading (`_seed_title`). Never an entry.
    7:239:# bare, or its title, quoted. Titles are read for good: the intents in history name seeds by them.
    13:2469:    """Every seed an intent's `idea:` names, read as text, so an id is never a date: one id or
    14:2476:    """The first seed an intent's `idea:` names; "" when it has none."""
    15:2481:    """Every seed a change record names: its `ideas`, or, from a record built before there were
    17:2581:    """`bug`, `nit` or `idea`: every other tag, `[seed]` and `[building]` included, is an idea."""
    18:2860:    # The explicit link: /sdlc:intent writes the seed's id into `idea:`, older intents its title or
    29:3169:    """Scaffold the next change. With `seed`, the register id of the idea or bug it takes, and the
    37:4267:            kind = "idea" if entry["status"] == "seed" else entry["status"]

### Call 8

Command:
    grep -n "def _taken\|def test_a_closed_own_issue_is_filed_unread\|def test_preflight_names_a_filed_own_issue" tests/test_register_github.py
Exit: 0
Output:
    1028:def _taken(tmp_path, capsys) -> tuple[Path, Path]:
    1098:def test_preflight_names_a_filed_own_issue(tmp_path, gh, capsys, monkeypatch) -> None:
    1174:def test_a_closed_own_issue_is_filed_unread(tmp_path, gh, capsys) -> None:

### Call 9

Command:
    grep -n "def write" -A25 tests/intents.py | head -40; head -20 .claude/worktrees 2>/dev/null; grep -n "^idea\|^fixes" templates/intent.md
Exit: 0
Output:
    41:def write(path: Path, origin: str = "self") -> Path:
    42-    """Rewrite the intent at `path` as `written()` gives it; `path` back."""
    43-    path.write_text(written(path.read_text(encoding="utf-8"), origin), "utf-8", newline="\n")
    44-    return path
    9:idea:

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py -k "closed_own_issue or preflight_names_a_filed" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 3.23s

### Call 11

Command:
    grep -n "record_closes(\|def record_own_issue\|def recorded_closes\|def register_on_issues\|def intent_closes\|def main_checkout\|def _sdlc(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2587:            record_closes(root, folder)
    3912:def intent_closes(folder: Path) -> str | None:
    5758:# record. Appended by `record_closes()` before any agent runs and never rewritten, so a build
    5768:def recorded_closes(folder: Path) -> list[str]:
    5771:    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
    5794:def record_closes(root: Path, folder: Path) -> None:
    5802:def record_own_issue(root: Path, folder: Path, number: int) -> None:
    11159:            record_closes(root, folder)
    11605:def _sdlc(
    12340:def register_on_issues(root: Path) -> bool:
    12637:def main_checkout(root: Path) -> Path:
    13819:        record_closes(main, change)

### Call 12

Command:
    sed -n 5755,5825p plugins/factory/scripts/factory.py; sed -n 2575,2600p plugins/factory/scripts/factory.py; sed -n 11150,11170p plugins/factory/scripts/factory.py; sed -n 11605,11640p plugins/factory/scripts/factory.py; sed -n 12340,12352p plugins/factory/scripts/factory.py; sed -n 3912,3935p plugins/factory/scripts/factory.py
Exit: 0
Output:
        219), else the union as `[a, b]`, recorded issues first; None when neither names one."""
        value = _working_closes(folder)
        working = _closes_items(value)
        items: list[str] = []
        for item in [i for r in recorded_closes(folder) for i in _closes_items(r)] + working:
            if item not in items:
                items.append(item)
        if set(items) == set(working):
            return value
        return f"[{', '.join(items)}]"


    def no_confirm_why(sensitive: list[str], closes: str | None) -> list[str]:
        """Why no open default of a change may be carried to the landing with `- CONFIRM:`: the
        `[review] sensitive` paths its diff touches (`depth()`'s, from the base branch), and the issue
        its intent closes. Empty when it may."""
        why = []
        if sensitive:
            shown = ", ".join(sensitive[:5]) + (
                f" and {len(sensitive) - 5} more" if len(sensitive) > 5 else ""

### Call 13

Command:
    grep -n '"closes"' scripts/sdlc.py | head; grep -n "_closes_report(" scripts/sdlc.py plugins/factory/scripts/*.py | head; grep -n '\["closes"' plugins/factory/scripts/*.py | head
Exit: 0
Output:
    1708:    for value in frontmatter_list(text, "closes") or []:
    1714:            rec["closes"].append(int(value))
    2897:        if rec["stage"] not in run_records.STAGE_LIFECYCLE["closes"]:
    2898:            for n in rec.get("closes") or []:
    2903:            problems.append({"dir": f"{rel}/", "kind": "closes", "detail": detail})
    2962:        "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
    3974:        closes = set(load_change(path, home).get("closes") or [])
    10926:    found: dict = {"remote": remote, "branch": trunk, "ahead": [], "changes": 0, "closes": []}
    scripts/sdlc.py:13492:        "closes": _closes_report(root, path),
    scripts/sdlc.py:13898:    print(json.dumps(_closes_report(root, path), indent=2, ensure_ascii=False))
    scripts/sdlc.py:13911:def _closes_report(root: Path, path: Path) -> dict:
    plugins/factory/scripts/autopilot.py:1441:        values["closes"] = f"[{', '.join(str(n) for n in closes)}]"
    plugins/factory/scripts/factory.py:5790:            found.append(str(row["closes"]))
    plugins/factory/scripts/factory.py:12889:        closes += [n for n in e["closes"] or [] if n not in closes]
    plugins/factory/scripts/factory.py:13007:        if fields["closes"] is None or (item is not None and item.get("issues") is None):
    plugins/factory/scripts/factory.py:13015:            "closes": fields["closes"], "origin": fields["origin"],
    plugins/factory/scripts/factory.py:13774:    if group["closes"]:
    plugins/factory/scripts/factory.py:13777:        others = [str(n) for n in group["closes"] if n != int(number)]
    plugins/factory/scripts/factory.py:13778:        values["closes"] = _listed_value(others) if others else ""
    plugins/factory/scripts/factory.py:13820:        if int(number) in group["closes"]:

### Call 14

Command:
    sed -n 13885,13960p scripts/sdlc.py; grep -n "def _working_closes\|def _idea_of\|def intent_field\|frontmatter_list" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    def mark_issues(home: Path, found, only: set[int] | None = None) -> dict:
        """Bring every open issue the base branch and the open changes record (or those of them in
        `only`) in line with its record on the tracker: its comment once, the `triaged` label, its
        parent, and closed for a verdict that closes it. A full pass (no `only`) also sends back to
        triage each one it marked whose record went (`unmark_withdrawn()`). Never raises; what
        failed is listed."""
        report: dict = {"done": [], "failed": []}
        records = recorded_issues(home, committed_only=True)
        if only is not None:
            records = {n: r for n, r in records.items() if n in only}
        if not records and (only is not None or not hasattr(found, "unmark")):
            return report
        # A full pass (close, mark-triaged) lists each issue's marks once, where the tracker can, so an
        # issue marked already costs no view of its own. A pass over a change's own few (`only`) lists
        # the numbers alone: every open issue's comments would cost more than the views they save.
        # A marks listing that fails falls back to the numbers.
        try:
            marks = None
    3897:def _working_closes(folder: Path) -> str | None:

### Call 15

Command:
    sed -n 3880,3912p plugins/factory/scripts/factory.py; grep -n "def _front_value\|def front_value\|def _frontmatter_value\|def _field(" plugins/factory/scripts/factory.py
Exit: 0
Output:
            for r in escalation_reasons(folder)
        )


    def _working_closes(folder: Path) -> str | None:
        """The issues change `folder`'s `intent.md` says it closes (`closes:`) as it stands, as text,
        never through YAML; None when the key is absent or empty (`[]`)."""
        path = folder / "intent.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        value = run_records.frontmatter(text).get("closes", "").strip()
        return None if value in ("", "[]") else value


    def _closes_items(value: str | None) -> list[str]:
        """A `closes:` value's issues, as text: `[12, 15]` or `12, 15` gives `["12", "15"]`."""
        inner = (value or "").strip().removeprefix("[").removesuffix("]")
        return [item.strip() for item in inner.split(",") if item.strip()]


    def intent_closes(folder: Path) -> str | None:

### Call 16

Command:
    grep -n "def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal" tests/test_land.py
Exit: 0
Output:
    8339:def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys) -> None:

### Call 17

Command:
    grep -rn "def test_an_agent_run_reads_the_closes_once\|def test_an_agent_run_records\|record_closes" tests/*.py | head; grep -n "def _seeded" -A10 tests/test_register_github.py
Exit: 0
Output:
    tests/test_autopilot.py:2637:    for its reading (`loop_state()`'s `intent_closes()`), once to record them (`record_closes()`),
    tests/test_factory_park.py:699:    monkeypatch.setattr(factory, "record_closes", lambda *a: (_ for _ in ()).throw(AssertionError))
    tests/test_factory_park.py:787:    closes = factory.record_closes
    tests/test_factory_park.py:801:    monkeypatch.setattr(factory, "record_closes", code_parks_meanwhile)
    tests/test_factory_park.py:803:    monkeypatch.setattr(factory, "record_closes", closes)
    tests/test_factory_decisions.py:893:def test_an_agent_run_records_closes_without_start(tmp_path, capsys, claude) -> None:
    tests/test_factory_seed.py:2290:    real = factory.record_closes
    tests/test_factory_seed.py:2295:    monkeypatch.setattr(factory, "record_closes", stop)
    tests/test_factory_seed.py:2302:    monkeypatch.setattr(factory, "record_closes", real)
    106:def _seeded(tmp_path: Path, issues: list[dict]) -> None:
    107-    """The fake GitHub holding `issues`, its clock past every comment they hold."""
    108-    (tmp_path / "gh.json").write_text(
    109-        json.dumps({"issues": issues, "calls": [], "clock": 100}), encoding="utf-8"
    110-    )
    111-
    112-
    113-def _holders() -> list[dict]:
    114-    """The register of ENTRIES as issues: the idea and the bug each on its own, the nits on one
    115-    theme's issue."""
    116-    entry = lambda n, cid, text: _comment(n, cid, sdlc.register_github.entry_comment(  # noqa: E731

### Call 18

Command:
    sed -n 885,930p tests/test_factory_decisions.py
Exit: 0
Output:
    def test_a_second_uncarried_ready_is_a_reask(tmp_path, capsys, claude, monkeypatch) -> None:
        """202 R3: the approver is asked again once a round, by the `confirm` part naming each id; a
        second READY still resting on it is a stop that asks it afresh (264), never a rerun."""
        root = _carried(tmp_path, capsys, "")
        folder = root / ".sdlc" / "work" / NAME
        (folder / "runs").mkdir()
        (folder / "runs" / "approver.sessions").write_text("s-a\n", encoding="utf-8")
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\nStill fine.")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "approver", None)
        assert code == 0, out
        told = claude()[-1]["argv"][1]
        assert "may not carry to the landing: D1: no `- CONFIRM:` line" in told, told
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "reask", []), out


    def test_confirm_on_an_escalate_still_needs_deciding(tmp_path, capsys) -> None:
        """202 R5: on an ESCALATE a CONFIRMed default is an open default to decide, as before: the
        run is done, `ask` lists it, and core's needs still confirm it at /sdlc-factory:decide."""
        root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page\n",

### Call 19

Command:
    grep -n "^def claude\|^def gh\b\|^def gh(" tests/conftest.py; grep -n "^import\|^from\|^def _run\b\|^def _run(" tests/test_land.py | head -20
Exit: 0
Output:
    756:def claude(tmp_path: Path, monkeypatch):
    9:from __future__ import annotations
    11:import ast
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train
    64:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    start = s.index("def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal")
    end = s.index("    assert factory.intent_closes(folder2) == \"[10]\", out\n", start) + len("    assert factory.intent_closes(folder2) == \"[10]\", out\n")
    new = '''def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys) -> None:
        """585 R11 (round 2): `start` on a change `/sdlc:intent` opened on an issue someone filed
        records that issue in the ledger while it can be read, once, so the filer closing it later
        still leaves the landing's `issue` signal on, through `intent_closes()`."""
        import test_register_github as trg

        root, folder = trg._taken(tmp_path, capsys)
        intent = intents.write(folder / "intent.md")
        text = intent.read_text(encoding="utf-8").replace("\\nidea:\\n", "\\nidea: 2026-12-02-1\\n", 1)
        intent.write_text(text, encoding="utf-8", newline="\\n")
        tree = folder.parents[2]
        assert factory.intent_closes(folder) is None
        code, out = _run(capsys, factory.cmd_start, root, "010", "build")
        assert factory.intent_closes(folder) == "[10]", out
        factory.record_filed_issue(tree, folder)
        assert factory.recorded_closes(folder) == ["[10]"], "once"
        state = json.loads((tmp_path / "gh.json").read_text())
        next(i for i in state["issues"] if i["number"] == 10)["state"] = "CLOSED"
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        kinds: list[str] = []
        cfg = factory.load_config(tree)[0]
        factory.landing.land_signals(folder, tree, "READY", cfg, pre={"closes": {}}, kinds=kinds)
        assert "issue" in kinds, kinds
    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "hand_opened_change_on_a_filed" 2>&1 | tail -25
Exit: 0
Output:
            still leaves the landing's `issue` signal on, through `intent_closes()`."""
            import test_register_github as trg

            root, folder = trg._taken(tmp_path, capsys)
            intent = intents.write(folder / "intent.md")
            text = intent.read_text(encoding="utf-8").replace("\nidea:\n", "\nidea: 2026-12-02-1\n", 1)
            intent.write_text(text, encoding="utf-8", newline="\n")
            tree = folder.parents[2]
            assert factory.intent_closes(folder) is None
            code, out = _run(capsys, factory.cmd_start, root, "010", "build")
    >       assert factory.intent_closes(folder) == "[10]", out
    E       AssertionError: {'change': None, 'folder': None, 'for': 'build', 'tier': None, ...}
    E       assert None == '[10]'
    E        +  where None = <function intent_closes at 0x1099ef4c0>(PosixPath('<tmp>/pytest-of-<user>/pytest-393/popen-gw0/test_a_hand_opened_change_on_a0/repo/.claude/worktrees/010-keep-pi
    E        +    where <function intent_closes at 0x1099ef4c0> = factory.intent_closes

    tests/test_land.py:8352: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal
    1 failed in 8.80s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    s = s.replace('''    code, out = _run(capsys, factory.cmd_start, root, "010", "build")
        assert factory.intent_closes(folder) == "[10]", out
        factory.record_filed_issue''', '''    code, out = _run(capsys, factory.cmd_start, tree, "010", "build")
        assert factory.intent_closes(folder) == "[10]", out
        factory.record_filed_issue''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "hand_opened_change_on_a_filed" 2>&1 | grep -E "Error|refus|passed|failed" | head -10
Exit: 0
Output:
    1 passed in 2.33s

### Call 22

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py -k "filed_own_issue_without_start or records_closes_without_start" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.53s

### Call 23

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py -k "filed_own_issue_without_start or records_closes_without_start" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.96s

### Call 24

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py -k "closed_own_issue" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert ('filed' not in {'change': '010-keep-pins', 'closes': []} and "#10 isn't open" in '')
    E        +  where '' = <built-in method get of dict object at 0x109693800>('filed_unread', '')
    E        +    where <built-in method get of dict object at 0x109693800> = {'change': '010-keep-pins', 'closes': []}.get

### Call 25

Command:
    grep -n "def filed_by_someone" -A22 scripts/register_github.py
Exit: 0
Output:
    991-    read has it. The entry decides even once the filer has edited the mark out of their body, or
    992-    planted a seed marker in it. None when the issue isn't open in the register, which a filer
    993-    closing their own issue makes so: it can't be told. Raises `OSError` when it can't be read."""
    994-    seen = view(_holders(root))
    995-    holder = seen["issues"].get(number)
    996-    if holder is None:
    997-        return None
    998-    if KIND_LABELS["nit"] not in holder.get("labels", []) and any(
    999-        filed_from_itself(sdlc.parse_entries(found["text"])[0], number)
    1000-        for found in seen["entries"].values()
    1001-        if found["issue"] == number
    1002-    ):
    1003-        return True
    1004-    return filed_text(holder.get("body") or "") is not None
    1005-
    1006-
    1007-def _given_body(body: str, ident: str, entry: dict) -> str:
    1008-    """What a seed's issue whose body is `body` goes back to: the filer's text below the mark; the
    1009-    body itself for an issue someone filed that holds neither mark, given back already; else the
    1010-    plugin's own seed's `seed_body()`."""

### Call 26

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py -k "closed_own_issue" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'closes': []}
    E       assert ('filed' not in {'change': '010-keep-pins', 'closes': []} and "#10 isn't open" in '')
    E        +  where '' = <built-in method get of dict object at 0x1097dea80>('filed_unread', '')

### Call 27

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "hand_opened_change_on_a_filed" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'change': '010-keep-pins', 'folder': '<tmp>/pytest-of-<user>/py...and_opened_change_on_a0/repo/.claude/worktrees/010-keep-pins/.sdlc/work/010-keep-pins', 'for':
    E       assert None == '[10]'
    E        +  where None = <function intent_closes at 0x10994b060>(PosixPath('<tmp>/pytest-of-<user>/pytest-402/popen-gw0/test_a_hand_opened_change_on_a0/repo/.claude/worktrees/010-keep-pi

### Call 28

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "hand_opened_change_on_a_filed" 2>&1 | grep -E "^E  +assert|passed|failed" | head -3
Exit: 0
Output:
    E       assert None == '[10]'
    1 failed in 1.70s

### Call 29

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py -k "filed_own_issue_without_start" 2>&1 | grep -E "^E  +assert|passed|failed" | head -3
Exit: 0
Output:
    E       assert [] == ['008-reopen-drafts']
    1 failed in 0.69s

### Call 30

Command:
    sed -n 11178,11186p plugins/factory/scripts/factory.py
Exit: 0
Output:
                )
            # Autopilot never runs `start`, so the first agent of a run records `closes:` (219): the
            # last check that can refuse, so a refused agent leaves no session and no landing step
            # (228 R6).
            try:
                record_closes(root, folder)
                record_filed_issue(root, folder)
            except OSError as e:
                return emit(

### Call 31

Command:
    grep -n "never from the body its filer" docs/REFERENCE.md; grep -n "never from the body its filer" -B6 -A3 docs/REFERENCE.md
Exit: 0
Output:
    1374:read from the member's entry, whose `Issue:` names its own issue, never from the body its filer can
    1368-itself, labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that
    1369-the change taking it up will close it, with no `triaged` label and no parent, and the change `new
    1370---seed` opens takes it as its own issue. Its body is never read; once a change takes it, the change's text
    1371-goes above a `<!-- sdlc:filed -->` line and the filer's body is kept below it, never retitled,
    1372-`sync` and close rewriting only the text above, and a dropped change gives the body back as filed.
    1373-Such a change's own number is never on its `closes:` line, and `preflight` names it as `filed`,
    1374:read from the member's entry, whose `Issue:` names its own issue, never from the body its filer can
    1375-edit; the factory's landing reads it as its `issue` signal, and the records ledger keeps the number
    1376-for a change `open-seed` or autopilot opened.
    1377-

### Call 32

Command:
    sed -n 1360,1378p docs/REFERENCE.md; cat .sdlc/work/585-triage-adopts-the-filed-issue/checks.md | sed -n '/REFERENCE/,/```$/p' | head -30
Exit: 0
Output:
    With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue
    itself, labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that
    the change taking it up will close it, with no `triaged` label and no parent, and the change `new
    --seed` opens takes it as its own issue. Its body is never read; once a change takes it, the change's text
    goes above a `<!-- sdlc:filed -->` line and the filer's body is kept below it, never retitled,
    `sync` and close rewriting only the text above, and a dropped change gives the body back as filed.
    Such a change's own number is never on its `closes:` line, and `preflight` names it as `filed`,
    read from the member's entry, whose `Issue:` names its own issue, never from the body its filer can
    edit; the factory's landing reads it as its `issue` signal, and the records ledger keeps the number
    for a change `open-seed` or autopilot opened.

    An issue that opens with `<!-- sdlc:host-bug:` was filed by `/sdlc:bug` in another repo (see
    R14: `docs/REFERENCE.md`'s table row and *Issues people file* say the same, and that an adopted
    issue's body is never read and is kept below `<!-- sdlc:filed -->`; only rewording them could fail
    it.

    ```sh
    f=docs/REFERENCE.md; j=$(tr -s '[:space:]' ' ' < "$f"); n=$(printf '%s' "$j" | grep -o 'held on that issue itself' | wc -l); m=$(printf '%s' "$j" | grep -o 'no second issue' | wc -l); test "$n" -ge 2 && test "$m" -ge 2 && printf '%s' "$j" |
    ```

### Call 33

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    start = s.index("With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue\n")
    end = s.index("for a change `open-seed` or autopilot opened.\n", start) + len("for a change `open-seed` or autopilot opened.\n")
    para = ("With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue "
    "itself, labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that "
    "the change taking it up will close it, with no `triaged` label and no parent, and the change "
    "`new --seed` opens takes it as its own issue. What it files is the member's entry: the issue's "
    "body is never read for it. Once a change takes it, the change's text goes above a "
    "`<!-- sdlc:filed -->` line and the filer's body is kept below it, never retitled, `sync` and "
    "close rewriting only the text above, and a dropped change gives the body back as filed. Such a "
    "change's own number is never on its `closes:` line, and `preflight` names it as `filed`. The "
    "member's entry decides, its `Issue:` naming its own issue, so a filer editing their body can't "
    "clear it; the body's `<!-- sdlc:filed -->` line only adds to it. When the register can't be read, "
    "or the change takes a seed and its own issue isn't open in it, as when its filer closed it, "
    "`preflight` reports `filed_unread` with the reason instead. The factory's landing reads either as "
    "its `issue` signal, and the records ledger keeps the number, read while the issue is open: when "
    "`open-seed` or autopilot opens the change, and for one opened by hand at `start` or its first "
    "agent run.")
    wrapped = "\n".join(textwrap.wrap(para, 100, break_on_hyphens=False, break_long_words=False)) + "\n"
    s = s[:start] + wrapped + s[end:]
    p.write_text(s)
    print(wrapped)
    EOF
Exit: 0
Output:
    With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue
    itself, labelled with its kind, and no second issue is opened: `mark-triaged` tells it once that the
    change taking it up will close it, with no `triaged` label and no parent, and the change `new
    --seed` opens takes it as its own issue. What it files is the member's entry: the issue's body is
    never read for it. Once a change takes it, the change's text goes above a `<!-- sdlc:filed -->` line
    and the filer's body is kept below it, never retitled, `sync` and close rewriting only the text
    above, and a dropped change gives the body back as filed. Such a change's own number is never on its
    `closes:` line, and `preflight` names it as `filed`. The member's entry decides, its `Issue:` naming
    its own issue, so a filer editing their body can't clear it; the body's `<!-- sdlc:filed -->` line
    only adds to it. When the register can't be read, or the change takes a seed and its own issue isn't
    open in it, as when its filer closed it, `preflight` reports `filed_unread` with the reason instead.
    The factory's landing reads either as its `issue` signal, and the records ledger keeps the number,
    read while the issue is open: when `open-seed` or autopilot opens the change, and for one opened by
    hand at `start` or its first agent run.

### Call 34

Command:
    grep -n "585\|own issue\|its own number\|filed" plugins/factory/README.md | head -20
Exit: 0
Output:
    57:when it names one, and the run. Nothing is created, filed, run or committed before the yes: then
    299:  decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
    316:  judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one; a check
    327:  as a bug filed as a `[bug]` with its severity and paths (`filed as a bug, <severity>: <title>
    328:  (<paths>)`), and one it proposed as a nit, a small, local fix on named paths, filed as a `[nit]`
    329:  that the next change on those paths is offered (`filed as a nit, [nit] <title> (<theme>, <cost>,
    458:  someone filed for its seed, that issue, which `closes:` never names (585); what a change closes
    740:  again word for word any still true, and a role's nits are filed from its last round only: one
    743:  filed at landing, five a change at most, and one of `low` value is only recorded.
    873:| `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    956:of `spec`, `policy`, `scope` or `version`, any other word filed as `other`. `decisions` files it as
    960:counts as `unknown`, as every line filed before reasons were kept does.
    993:kind, with the answered line's words or its options and why, is filed as nothing (`decisions`
    1131:| `spec-writer` | drafts `spec.md`, filed in `runs/` for you to approve, copied after your yes | no |
    1268:  runs/mended                   the mends and reasks agent filed, <role> <round> for a build's
    1390:                                kept when the seeds were filed (.sdlc/reports/notes/<id>.md), and
    1393:                                .sdlc/reports/notes.md, never committed, and removes the filed ones
    1419:Since it is public, every record is filed in a form the repo's own scan accepts: this machine's
    1423:when its folder still holds such a line (one written by hand, or filed before this rule), naming the
    1467:                                           # commands, output and whys, and in the filed

### Call 35

Command:
    sed -n 452,464p plugins/factory/README.md
Exit: 0
Output:
      hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
      no line vouches for is never read as a verdict: `land` refuses the change, a landing round stops
      on it, the train stops before copying from it, reuses no round gate or build from it, a hand
      gate clears nothing, and `gate` and `accept` refuse to add to it (remove it and run them
      again). A reused gate's PASS is vouched before it is written, as a gate that ran. It also records the intent's `closes:` when
      a run starts, before any agent runs, and, as `open-seed` and autopilot open a change on the issue
      someone filed for its seed, that issue, which `closes:` never names (585); what a change closes
      is those records and the intent's `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
      carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
      and Write tools, which work in the change's worktree; it does not protect against a shell
      command that can reach the git common dir, which could append to the ledger itself.
    - **One machine budget.** New to how parallel changes share the machine? [MACHINE.md](MACHINE.md)
      explains the model, how to read the board's strip and the waits, and the tuning; the bullets

### Call 36

Command:
    git grep -n "filed_unread\|record_own_issue\|record_filed_issue" -- docs README.md plugins/factory/README.md skills plugins/factory/skills scripts plugins/factory/scripts | grep -v "^scripts/sdlc.py:139\|def " 
Exit: 0
Output:
    docs/REFERENCE.md:1377:open in it, as when its filer closed it, `preflight` reports `filed_unread` with the reason instead.
    plugins/factory/scripts/autopilot.py:1367:            factory.record_own_issue(main, folder, own)
    plugins/factory/scripts/factory.py:2589:            record_filed_issue(root, folder)
    plugins/factory/scripts/factory.py:5815:    """Record change `folder`'s own issue in the ledger (`record_own_issue()`) when `sdlc.py
    plugins/factory/scripts/factory.py:5820:    says nothing, records nothing, and preflight's `filed_unread` still stands for it. Raises
    plugins/factory/scripts/factory.py:5833:        record_own_issue(root, folder, int(own))
    plugins/factory/scripts/factory.py:11184:            record_filed_issue(root, folder)
    plugins/factory/scripts/factory.py:13846:            record_own_issue(main, change, int(number))
    plugins/factory/scripts/landing.py:1683:    elif said.get("filed_unread"):
    plugins/factory/scripts/landing.py:1684:        add("issue", f"may have come from a public issue: {said['filed_unread']}")

### Call 37

Command:
    grep -n "^## \|^### " .sdlc/work/585-triage-adopts-the-filed-issue/plan.md; tail -25 .sdlc/work/585-triage-adopts-the-filed-issue/plan.md
Exit: 0
Output:
      `test_opened_intent_leaves_its_own_issue_off_closes`, checks.md
      `intent-leaves-its-own-issue-off-closes`.
    - R11 `test_preflight_names_a_filed_own_issue`, `test_a_filed_own_issue_is_an_issue_signal`.
    - R12 `test_the_file_register_still_labels_triaged`, and the existing file-register tests unchanged.
    - R13 `test_sync_keeps_a_filed_issue_s_title`.
    - R14 checks.md `triage-says-it-adopts`, `reference-names-the-filed-issue`,
      `contributing-names-the-tracker-calls`.

    ## Rollback

    `git revert` undoes the code. It doesn't undo what a host's GitHub already holds: issues adopted
    while it was in (a filer's issue carrying a seed label and an entry comment), and change issues
    whose body was spliced below `<!-- sdlc:filed -->`. After a revert, `view()` no longer reads an
    adopted issue's seed from its comment, so each such issue reads as a nits-less seed holder with no
    seed id: its entry is still read (entries come from comments), but `adopt()` refuses it ("isn't
    marked as <id>'s issue"). To undo by hand, per issue: `gh issue edit <N> --remove-label sdlc:idea`
    (or `sdlc:bug`) and retire the entry with `/sdlc:idea --retire <id>`, then file it again, which
    opens a plugin issue as before. A spliced change issue keeps the filer's text below the mark;
    `sync` after a revert rewrites it whole, losing that text from the body (GitHub's edit history keeps
    it): restore with `gh issue edit <N> --body-file <saved>` before syncing.

### Call 38

Command:
    grep -n "round 1\|Round 1\|round-1\|As built" .sdlc/work/585-triage-adopts-the-filed-issue/plan.md; sed -n 60,100p .sdlc/work/585-triage-adopts-the-filed-issue/plan.md
Exit: 0
Output:
      to `test_open_seed_leaves_the_taken_issue_off_closes`.

    ## Work order

    1. **Adopt on write (R1, R2, R3).** Tracker `issue()`; `_Run.holder()` adopting N; tests for the
       adopted path, each non-adoptable case, and a stop after each write.
    2. **Read it back (R4).** `view()`'s fallback and the problem line; `holder_of()`/`seed_of()`
       follow.
    3. **Tell it once (R5, R12).** `recorded_issues()`, `mark(label=)`, `mark_issues()`'s pass-over;
       rewrite `test_triage_on_issues`'s holder assertion; the file register's `triaged` test.
    4. **Never offered again (R6).** Intake from a teammate's clone with empty caches.
    5. **Take it up (R7).** `adopt()` on an adopted issue, `FILED_MARK` splice.
    6. **Keep the filer's text (R8, R13).** `keep_from` from `_tracker_change()`; the tracker's
       `_kept()` in `sync()` and `archive()`; no retitle.
    7. **Give it back (R9).** `return_body()`, `give_back()`, `_give_back()` and `_archive_seed()`.
    8. **`closes:` (R10).** open-seed, autopilot, the intent skill's sentence and its check.
    9. **The landing's signal (R11).** `_closes_report()`'s `filed`/`filed_unread`; `landing.py`.
    10. **Words (R14).** Triage skill, REFERENCE, CONTRIBUTING, checks; the docs' lists searched.

    ## Tests

### Call 39

Command:
    uv run --group dev ruff format scripts plugins tests && uv run --group dev ruff check scripts plugins tests && git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/register_github.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/intent/SKILL.md
     M skills/triage/SKILL.md
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_decisions.py
     M tests/test_factory_seed.py
     M tests/test_intake.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_register_github.py
    ?? .sdlc/work/585-triage-adopts-the-filed-issue/

### Call 40

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_land.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal tests/test_factory_decisions.py::test_an_agent_run_records_a_filed_own_issue_without_start tests/test_factory_decisions.py::test_an_agent_run_records_closes_without_start
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 5.99s

### Call 41

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_land.py tests/test_factory_decisions.py tests/test_factory_seed.py tests/test_autopilot.py tests/test_modules.py tests/test_archive.py tests/test_intake.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 93%]
    ........................................................................ [ 99%]
    ............                                                             [100%]
    1308 passed in 843.06s (0:14:03)

### Call 42

Command:
    uv run --quiet --script scripts/sdlc.py accept 585
Exit: 0
Output:
        },
        {
          "name": "contributing-names-the-tracker-calls",
          "command": "j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' \"$j\" | grep -qF -- '- `issue(number)`:' && printf '%s' \"$j\" | grep -qF 'close=None, label=True)`' && printf '%s' \"$j\" | grep -qF '`keep_from`'",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "492d2e56218f03d45e90ee4a91fe9d60f6df5a1d",
      "problems": [],
      "warnings": []
    }

### Call 43

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
Exit: 1
Output:
    remote-gate-time 1.417 tests/test_function_heat.py
    remote-gate-time 23.948 tests/test_gate_queue.py
    remote-gate-time 23.188 tests/test_hand_gate.py
    remote-gate-time 0.218 tests/test_lifecycles.py
    remote-gate-time 2.957 tests/test_metrics.py
    remote-gate-time 5.176 tests/test_patch_lifecycle.py
    remote-gate-time 8.070 tests/test_preflight.py
    remote-gate-time 4.804 tests/test_push.py
    remote-gate-time 119.197 tests/test_register_github.py
    remote-gate-time 11.720 tests/test_release.py
    remote-gate-time 125.993 tests/test_release_pull_request.py
    remote-gate-time 4.885 tests/test_release_units.py
    remote-gate-time 0.359 tests/test_risk.py
    remote-gate-time 20.408 tests/test_round_gate.py
    remote-gate-time 1.507 tests/test_ship_ledger.py
    remote-gate-time 1.462 tests/test_short_questions.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named - AssertionError: assert {'tests/test_...retro.py': []} == {'tests/test_...retro.py': []}
    Remote gate red (red at gate (2): pytest): run 51889797665

### Call 45

Command:
    grep -n "test_register_github\|^import\|^from\|^factory\b\|^factory =" tests/test_factory_seed.py | head -20; grep -n "factory" tests/test_register_github.py | head -5; grep -n "test_factory_seed\|test_register_github" tests/round_gate.py scripts/*.py 2>/dev/null | head
Exit: 0
Output:
    12:from __future__ import annotations
    14:import hashlib
    15:import json
    16:import re
    17:import subprocess
    18:import sys
    19:from datetime import date
    20:from pathlib import Path
    22:import orphans
    23:import pytest
    24:from factory_helpers import (
    scripts/sdlc.py:12026:    that hang on a seed alone and `_other_folders()`, pinned by `tests/test_factory_seed.py`;

### Call 46

Command:
    grep -n "def test_open_seed_leaves_the_taken_issue_off_closes" -A30 tests/test_factory_seed.py | head -45; grep -rn "TRIGGERS\s*=" -A12 tests/round_gate.py plugins/factory/scripts/*.py scripts/*.py 2>/dev/null | head -20
Exit: 0
Output:
    1108-    assert out["change"].startswith("001-"), out["change"]
    1109-    tree, change = _change_of(root, out["change"])
    1110-    text = (change / "intent.md").read_text(encoding="utf-8")
    1111-    assert _line(text, "closes") == closes, text
    1112-    # Round 1: the ledger records the issue it took as its own, which a branch can't edit, so the
    1113-    # landing's `issue` signal holds whatever the issue's body or the intent says.
    1114-    assert "1" in factory._closes_items(factory.intent_closes(change)), factory.intent_closes(
    1115-        change
    1116-    )
    1117-    kinds: list[str] = []
    1118-    cfg = factory.load_config(tree)[0]
    1119-    factory.landing.land_signals(change, tree, "READY", cfg, pre={"closes": {}}, kinds=kinds)
    1120-    assert "issue" in kinds, kinds
    1121-
    1122-
    1123-@needs_uv
    1124-def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
    1125-    tmp_path, capsys, monkeypatch
    1126-) -> None:
    1127-    """285 R6: a group or a setup command that differs from what `start` showed makes no change."""

### Call 47

Command:
    sed -n 28,75p tests/test_land.py; sed -n 1,40p tests/test_register_github.py | grep -n "import\|^sdlc\|^def"
Exit: 0
Output:
    # ---------------------------------------------------------------- finding its own sdlc


    def _plugin(root: Path, name: str, version: str) -> None:
        (root / ".claude-plugin").mkdir(parents=True)
        (root / ".claude-plugin" / "plugin.json").write_text(
            json.dumps({"name": name, "version": version}), encoding="utf-8"
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from pathlib import Path
    17:import pytest
    22:def _load():
    23:    spec = importlib.util.spec_from_file_location(
    26:    mod = importlib.util.module_from_spec(spec)
    31:sdlc = _load()

### Call 48

Command:
    grep -n "^def in_process" -A25 tests/in_process.py
Exit: 0
Output:
    258:def in_process(monkeypatch, factory, sdlc) -> None:
    259-    """Turn the in-process mode on for one test: the three stand-ins, and the guard that fails a
    260-    script process started from this process (R7)."""
    261-    monkeypatch.setattr(factory, "_sdlc", sdlc_stand_in(factory, sdlc))
    262-    run_one, run_group = step_stand_ins(factory, sdlc)
    263-    monkeypatch.setattr(factory.train, "_run_one", run_one)
    264-    monkeypatch.setattr(factory.train, "_run_group", run_group)
    265-    monkeypatch.setattr(subprocess, "Popen", _Guarded)

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    land = Path("tests/test_land.py")
    s = land.read_text()
    start = s.index("def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal")
    end = s.index('    assert "issue" in kinds, kinds\n', start) + len('    assert "issue" in kinds, kinds\n')
    # strip the preceding blank lines too
    pre = s[:start].rstrip("\n") + "\n"
    s = pre + s[end:]
    land.write_text(s)

    reg = Path("tests/test_register_github.py")
    r = reg.read_text()
    anchor = "SPLIT = (\"## [2026-12-02-2] [idea] Keep the pin order"
    i = r.index(anchor)
    new = '''def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
        """585 R11 (round 2): the factory's `start` on a change `/sdlc:intent` opened on an issue
        someone filed records that issue in the records ledger while it can be read, once, so the
        filer closing it later still leaves the landing's `issue` signal on, through
        `intent_closes()`."""
        import in_process
        import intents

        spec = importlib.util.spec_from_file_location(
            "factory_for_register", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        )
        factory = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(factory)
        in_process.in_process(monkeypatch, factory, sdlc)
        root, folder = _taken(tmp_path, capsys)
        intent = intents.write(folder / "intent.md")
        text = intent.read_text(encoding="utf-8").replace("\\nidea:\\n", "\\nidea: 2026-12-02-1\\n", 1)
        intent.write_text(text, encoding="utf-8", newline="\\n")
        tree = folder.parents[2]
        assert factory.intent_closes(folder) is None
        capsys.readouterr()
        factory.cmd_start(tree, "010", "build")
        out = capsys.readouterr().out
        assert factory.intent_closes(folder) == "[10]", out
        factory.record_filed_issue(tree, folder)
        assert factory.recorded_closes(folder) == ["[10]"], "once"
        state = json.loads((tmp_path / "gh.json").read_text())
        next(i for i in state["issues"] if i["number"] == 10)["state"] = "CLOSED"
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        kinds: list[str] = []
        cfg = factory.load_config(tree)[0]
        factory.landing.land_signals(folder, tree, "READY", cfg, pre={"closes": {}}, kinds=kinds)
        assert "issue" in kinds, kinds


    '''
    r = r[:i] + new + r[i:]
    reg.write_text(r)
    EOF
    grep -n "^ROOT\|^def _load" -A6 tests/test_register_github.py | head -12; git diff --stat tests/test_land.py
Exit: 0
Output:
    19:ROOT = Path(__file__).resolve().parents[1]
    20-
    21-
    22:def _load():
    23-    spec = importlib.util.spec_from_file_location(
    24-        "sdlc_register_github", ROOT / "scripts" / "sdlc.py"
    25-    )
    26-    mod = importlib.util.module_from_spec(spec)
    27-    spec.loader.exec_module(mod)
    28-    return mod
     tests/test_land.py | 23 +++++++++++++++++++++++
     1 file changed, 23 insertions(+)

### Call 50

Command:
    git diff tests/test_land.py | tail -12; uv run --group dev ruff format tests && uv run --group dev ruff check tests && uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
Exit: 0
Output:
    +    folder = _folder(tree)
    +    cfg = factory.load_config(tree)[0]
    +    kinds: list[str] = []
    +    signals, _ = factory.landing.land_signals(
    +        folder, tree, "READY", cfg, pre={"closes": closes}, kinds=kinds
    +    )
    +    assert "issue" in kinds, signals
    +    kinds = []
    +    signals, _ = factory.landing.land_signals(
    +        folder, tree, "READY", cfg, pre={"closes": {"closes": []}}, kinds=kinds
    +    )
    +    assert "issue" not in kinds, signals
    208 files left unchanged
    All checks passed!
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 1.90s

### Call 51

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal 2>&1 | grep -E "^E  +assert|passed|failed" | head -3
Exit: 0
Output:
    E       assert None == '[10]'
    1 failed in 1.00s

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/585-triage-adopts-the-filed-issue/plan.md")
    s = p.read_text()
    s = s.replace("  `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal` (`tests/test_land.py`),\n",
                  "  `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal` (in `test_register_github.py`,\n  since `test_land.py` is a round-gate trigger file that may load no other test module),\n")
    p.write_text(s)
    EOF
    grep -n "round-gate trigger" .sdlc/work/585-triage-adopts-the-filed-issue/plan.md; uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_land.py tests/test_round_gate.py tests/test_factory_decisions.py 2>&1 | tail -2
Exit: 0
Output:
    99:  since `test_land.py` is a round-gate trigger file that may load no other test module),
    .............                                                            [100%]
    661 passed in 291.40s (0:04:51)

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/585-triage-adopts-the-filed-issue/plan.md")
    s = p.read_text()
    s = s.replace("since `test_land.py` is a round-gate trigger file that may load no other test module),",
                  "since every module `test_land.py` loads must be one of its round-gate triggers),")
    p.write_text(s)
    EOF
    sed -n 96,101p .sdlc/work/585-triage-adopts-the-filed-issue/plan.md
Exit: 0
Output:
      agent's first run.
    - Tests: `test_a_closed_own_issue_is_filed_unread`,
      `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal` (in `test_register_github.py`,
      since every module `test_land.py` loads must be one of its round-gate triggers),
      `test_an_agent_run_records_a_filed_own_issue_without_start` (`tests/test_factory_decisions.py`).

### Call 54

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    287 files already formatted

### Call 55

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 56

Command:
    uv run --quiet --script scripts/sdlc.py accept 585 >/dev/null; echo "exit $?"
Exit: 0
Output:
    exit 0

### Call 57

Command:
    uv run --quiet --script scripts/sdlc.py accept 585
Exit: 0
Output:
        },
        {
          "name": "contributing-names-the-tracker-calls",
          "command": "j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' \"$j\" | grep -qF -- '- `issue(number)`:' && printf '%s' \"$j\" | grep -qF 'close=None, label=True)`' && printf '%s' \"$j\" | grep -qF '`keep_from`'",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "492d2e56218f03d45e90ee4a91fe9d60f6df5a1d",
      "problems": [],
      "warnings": []
    }

### Call 58

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 2010d1f4-b5f9-4836-b878-a81dfd8f9e92
Task: mend
Replaced: de32f97db04d6cf8

### Call 1

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_land.py tests/test_round_gate.py tests/test_factory_decisions.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 43%]
    ........................................................................ [ 54%]
    ........................................................................ [ 65%]
    ........................................................................ [ 76%]
    ........................................................................ [ 87%]
    ........................................................................ [ 98%]
    .............                                                            [100%]
    661 passed in 308.58s (0:05:08)

### Call 2

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal tests/test_factory_decisions.py::test_an_agent_run_records_a_filed_own_issue_without_start tests/test_factory_decisions.py::test_an_agent_run_records_closes_without_start tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 6.49s

