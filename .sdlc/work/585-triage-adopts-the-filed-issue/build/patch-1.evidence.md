# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2010d1f4-b5f9-4836-b878-a81dfd8f9e92
Task: patch

### Call 1

Command:
    ls .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-3/ && grep -n "Medium\|Low\|adopt:\|filed_unread\|setdefault" -A3 .sdlc/work/585-triage-adopts-the-filed-issue/reviews/round-3/security.md | head -80
Exit: 0
Output:
    22-
    23:**Medium.**
    24-- **One narrow gap is left.** It needs two things together:
    25-  1. The filer closes their issue in the window between `/sdlc:intent` (or a gh outage at `start`) and the factory's `start`, so the ledger records nothing.
    26-  2. The branch's intent later loses its `idea:` line, for example a builder steered by text in the filer's issue.
    --
    28:  Preflight would then see no seed and set neither `filed` nor `filed_unread`, so the landing could approve itself. In the same window, `no_confirm_why()` gets no `closes` and doesn't bar a `CONFIRM`. Each condition alone is covered.
    29-
    30:  **Fix:** in `record_filed_issue()`, also record the number when `closes` reports `filed_unread` with the "isn't open in the register" reason. The intent's `idea:` is read at `start`, before any agent runs, so the record leans towards t
    31-
    32:**Low (carried from round 2, not a kept change).**
    33:- **The stopped-run fallback is still there.** `view()` (register_github.py:343) still takes a seed id from the body marker (`elif said:`) when no entry has been posted yet. So a run that stops between `filed()`'s label and `post()`'s en
    34-
    35-**Info.**
    36-- **Repeated network reads.** On a change that takes a member's seed, which is never `filed`, `record_filed_issue()` runs `sdlc.py closes` on every `agent` call, and each one reads from GitHub. This costs time, not safety.
    --
    39:- NIT: plugins/factory/scripts/factory.py:5832: `record_filed_issue()` throws away the `closes` exit and output, so a `start` that couldn't read the register records nothing and says nothing. A line in `start`'s output, saying `filed_unr
    40-
    41-**What I checked and ran.**
    42-- **Read:** `decisions.md`, `notes.md`, round 2's security review, and the round-3 gate record (PASS, `Scope: round`, both attempts).

### Call 2

Command:
    grep -n "REGISTER_SENDS\|def view\|adopt:\|def once\|def _sends\|def _pending\|class _Run" scripts/register_github.py | head -40
Exit: 0
Output:
    41:  `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
    70:REGISTER_SENDS = "sdlc-register-sends.json"
    278:def view(holders: list[dict]) -> dict:
    418:    """`REGISTER_SENDS`: each write's key, to `{state, number, comment}`."""
    419:    return _load(sdlc.main_root(home), REGISTER_SENDS)
    425:    _save(sdlc.main_root(home), REGISTER_SENDS, held)
    530:class _Run:
    541:    def once(self, key: str, landed, call) -> tuple[dict, str | None]:
    608:        line's first number N, labelled here (`adopt:<id>:<N>`) before `post()` puts the entry on
    616:        key = f"adopt:{ident}:{first}"

### Call 3

Command:
    sed -n 30,60p scripts/register_github.py; sed -n 278,420p scripts/register_github.py; sed -n 420,440p scripts/register_github.py; sed -n 530,660p scripts/register_github.py
Exit: 0
Output:
                found, why = self.tracker.issue(first)
                if found is None:
                    return None, f"#{first}, {ident}'s Issue:, can't be read: {why}"
            self.view["seeds"][ident] = first
            self.view["issues"][first] = {
                **found,
                "state": "OPEN",
                "labels": sorted(set(found["labels"]) | labels),
            }
            return first, None

        def _opened(self, held: dict, labels: set[str], body: str) -> None:
            """A holder this run opened, or found a stopped run had, as the listing would hold it."""
            self.view["issues"].setdefault(held["number"], {
                "number": held["number"], "url": held.get("url"), "state": "OPEN",
                "labels": sorted(labels), "body": body, "comments": [],
            })  # fmt: skip

        def post(self, ident: str, text: str, entry: dict) -> str | None:
            number, why = self.holder(ident, entry)

### Call 4

Command:
    grep -n "view(" scripts/register_github.py scripts/sdlc.py plugins/factory/scripts/*.py | grep -v "def view\|\.view\b" ; grep -n "def _load\b\|def _load(" -A12 scripts/register_github.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:13316:def seed_preview(
    plugins/factory/scripts/factory.py:13324:    then `build_preview()`'s run, given the `sensitive` list the question is worded from, so the
    plugins/factory/scripts/factory.py:13344:    lines += ["", build_preview(start, check, sensitive=sensitive)]
    plugins/factory/scripts/factory.py:13442:    preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
    plugins/factory/scripts/factory.py:13551:    out["preview"] = seed_preview(
    plugins/factory/scripts/patch_round.py:5:`patch_question()` and preview `patch_preview()`), and `patch` (`cmd_patch()`) opens it by writing
    plugins/factory/scripts/patch_round.py:275:def patch_preview(name: str, patch: dict, check: str | None) -> str:
    133:def _load(home: Path, name: str) -> dict:
    134-    with suppress(OSError, ValueError):
    135-        data = json.loads((_common(home) / name).read_text(encoding="utf-8"))
    136-        return data if isinstance(data, dict) else {}
    137-    return {}
    138-
    139-
    140-def _save(home: Path, name: str, data: dict) -> None:
    141-    where = _common(home)
    142-    sdlc._replace_json(where, where / name, data)
    143-
    144-
    145-def _now() -> float:

### Call 5

Command:
    for n in 449 887 929 964 994 1021 1033 1109; do sed -n "$((n-3)),$((n))p" scripts/register_github.py; echo ---; done
Exit: 0
Output:
        read has it. The entry decides even once the filer has edited the mark out of their body, or
        planted a seed marker in it. None when the issue isn't open in the register, which a filer
        closing their own issue makes so: it can't be told. Raises `OSError` when it can't be read."""
        seen = view(_holders(root))
    ---
        """The body issue `number` goes back to when its change is dropped (585 R9), as the copy
        readers read holds it (`_given_body()`)."""
        try:
            holder = view(_holders(root))["issues"].get(number) or {}
    ---
        closed as not planned (R13). None, or why not."""
        home = sdlc.main_root(home)
        try:
            tracker, seen = _tracker(home), view(fresh(home))
    ---
        or None, why not)."""
        home = sdlc.main_root(home)
        try:
            seen = view(fresh(home))
    ---

### Call 6

Command:
    grep -n "def _filed\b\|def _filed(" -A14 tests/test_register_github.py; grep -n "^FILED_BODY\|^FILED_BUG" -A3 tests/test_register_github.py; grep -n "def seed_of" -A12 scripts/register_github.py
Exit: 0
Output:
    923-    issues = _issues(gh())
    924-    assert set(issues) == {1, 2, 3, 10}
    905:FILED_BODY = "They vanish.\r\n\r\nSteps: pin one, reload.\n"
    906:FILED_BUG = ("## [2026-12-02-1] [bug] Pinned drafts vanish\nSeverity: med\nPriority: high\n"
    907-             "Issue: #10\n\nA pinned draft is gone after a reload.\n")  # fmt: skip
    908-
    909-
    960:def seed_of(root: Path, number: int) -> tuple[str, dict] | None:
    961-    """The seed entry issue `number` holds, `(id, entry)`, from the copy readers read; None when
    962-    it holds none."""
    963-    try:
    964-        seen = view(_holders(root))
    965-    except OSError:
    966-        return None
    967-    for ident, found in seen["entries"].items():
    968-        if found["issue"] == number and KIND_LABELS["nit"] not in seen["issues"][number]["labels"]:
    969-            return ident, sdlc.parse_entries(found["text"])[0]
    970-    return None
    971-
    972-

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    anchor = "def test_a_closed_own_issue_is_filed_unread"
    new = '''def test_a_pending_adoption_ignores_a_planted_seed_marker(tmp_path, gh) -> None:
        """585 R4 (patch 1, D6): between `filed()`'s label and `post()`'s entry, a stopped run's
        window, the issue someone filed holds no entry yet; a seed marker its filer planted in the body
        never takes that seed's id while an `adopt:<id>:<N>` key names the issue, and `problems()` says
        it waits on its entry. With no such key the body's marker still decides, as for a plugin's
        holder a stopped run opened."""
        rg = sdlc.register_github
        real = {"id": 1, "body": rg.entry_comment("2026-12-01-1", IDEA), "association": "OWNER",
                "author": "me", "created": "2026-12-01T00:01"}  # fmt: skip
        holders = [
            {"number": 5, "url": "u", "state": "OPEN", "labels": ["sdlc:bug"],
             "body": "<!-- sdlc:seed:2026-12-01-1 -->\\nmine", "comments": []},
            {"number": 7, "url": "u", "state": "OPEN", "labels": ["sdlc:idea"],
             "body": "<!-- sdlc:seed:2026-12-01-1 -->\\n", "comments": [real]},
        ]  # fmt: skip
        assert rg.view(holders)["seeds"] == {"2026-12-01-1": 5}, "the fallback, with no key"
        seen = rg.view(holders, {5})
        assert seen["seeds"] == {"2026-12-01-1": 7}, seen["seeds"]
        assert [p for p in seen["problems"] if p.startswith("#5 ")], seen["problems"]
        # The readers pass what `REGISTER_SENDS` holds.
        root = _repo(tmp_path)
        planted = {**_filed(labels=[{"name": "sdlc:bug"}]),
                   "body": "<!-- sdlc:seed:2026-12-03-1 -->\\n" + FILED_BODY}  # fmt: skip
        _seeded(tmp_path, [*_holders(), planted])
        assert not [p for p in rg.problems(root) if p.startswith("#10 ")], rg.problems(root)
        rg._record(root, "adopt:2026-12-02-1:10", state="done", number=10)
        (sdlc.git_common_dir(root) / rg.REGISTER_CACHE).unlink(missing_ok=True)
        assert [p for p in rg.problems(root) if p.startswith("#10 ")], rg.problems(root)
        assert rg.plan(root, sdlc.register_file.no_edits())["view"]["seeds"].get("2026-12-03-1") is None


    '''
    i = s.index(anchor)
    s = s[:i] + new + s[i:]
    p.write_text(s)
    EOF
    grep -n "def no_edits\|def _edit\b\|def _edit(" scripts/register_file.py tests/test_register_github.py; grep -n "^IDEA" tests/test_register_github.py
Exit: 0
Output:
    tests/test_register_github.py:130:def _edit(root: Path, text: str) -> Path:
    33:IDEA = """## [2026-12-01-1] [idea] Reopen drafts

### Call 8

Command:
    sed -n 446,470p scripts/register_github.py; grep -n "\.plan(" scripts/sdlc.py | head -5
Exit: 0
Output:
        resumed = frozenset(i for i, k in keys.items() if k in held)
        out = sdlc.register_file.plan_text(home, render(seen), edits, landing, resumed)
        out.update(view=seen, keys=keys, path=None, was=out["was"])
        return out


    def files(plan: dict) -> dict[str, str]:
        """Nothing: no commit holds a register on issues."""
        return {}


    def _chunks(text: str) -> dict[str, str]:
        """Each entry's text in a register's `text`, by id, as a comment holds it."""
        lines = text.replace("\r\n", "\n").splitlines(keepends=True)
        return {i: "".join(lines[s:e]).rstrip("\n") + "\n" for i, s, e in sdlc._entry_spans(lines)}


    def labels_of(entry: dict) -> set[str]:
        """The labels an entry's holder mirrors: its kind's, and its theme and priority. A nit's
    12868:        plan = register.plan(home, edits)

### Call 9

Command:
    sed -n 12850,12870p scripts/sdlc.py
Exit: 0
Output:
        for r in reasons or []:
            ident, _, word = r.partition("=")
            given[ident.strip()] = word.strip()
        trunk = cfg["git"]["base"]
        # On issues it commits nothing (558): no base branch to be on, and no tree to keep clean.
        issues = register is register_github
        if issues:
            if source is None and not triaged:
                refusals.append("the register is on GitHub issues: give the edits as a file, "
                                "inbox-commit --from <file>")  # fmt: skip
        elif why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
            refusals.append(why)
        elif _git(home, "branch", "--show-current") != trunk:
            refusals.append(f"the main checkout ({home}) isn't on {trunk}")
        try:
            if source is None and register.read(home) is None:
                raise FileNotFoundError("there is none")
            plan = register.plan(home, edits)
        except (OSError, UnicodeDecodeError) as e:
            refusals.append(f"the register can't be read: {e}")

### Call 10

Command:
    sed -n 125,160p tests/test_register_github.py
Exit: 0
Output:
    def _writes(state: dict) -> list[list[str]]:
        """Every call the fake GitHub took that writes."""
        verbs = (["issue", "create"], ["issue", "edit"], ["issue", "comment"], ["issue", "close"])
        return [c for c in state["calls"] if c[:2] in verbs or (c[:1] == ["api"] and "--method" in c)]


    def _labels(issue: dict) -> set[str]:
        return {lb["name"] for lb in issue["labels"]}


    # ---------------------------------------------------------------- R1


    @pytest.mark.parametrize("backend", [None, "file"])
    def test_an_unset_backend_is_the_file(tmp_path, backend) -> None:
        root = _repo(tmp_path, backend)
        assert sdlc.register_of(root) is sdlc.register_file
        assert sdlc.register_backend(root) == ("file", None)

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    old = '''    assert rg.plan(root, sdlc.register_file.no_edits())["view"]["seeds"].get("2026-12-03-1") is None
    '''
    new = '''    # Filing the seed the marker names puts its entry on an issue of its own, never on #10.
        third = "## [2026-12-03-1] [idea] Keep the pin order\\n\\nThe order is lost on a reload.\\n"
        code, report = _commit(root, capsys, _edit(root, third))
        assert code == 0, report
        assert rg.holder_of(root, "2026-12-03-1") not in (None, 10), rg.holder_of(root, "2026-12-03-1")
    '''
    s = s.replace(old, new)
    s = s.replace("def test_a_pending_adoption_ignores_a_planted_seed_marker(tmp_path, gh) -> None:",
                  "def test_a_pending_adoption_ignores_a_planted_seed_marker(tmp_path, gh, capsys) -> None:")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_pending_adoption_ignores_a_planted_seed_marker 2>&1 | grep -E "^E |passed|failed|Error" | head -8
Exit: 0
Output:
    E       TypeError: view() takes 1 positional argument but 2 were given
    tests/test_register_github.py:1190: TypeError
    1 failed in 0.22s

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''def view(holders: list[dict]) -> dict:
        """What the open holders hold: `entries` by id (`text`, `issue`, `comment`, `created`),
        `problems`, each naming its issue, `seeds` (an idea's or a bug's holder by its body's id),
        `nits` (each theme's open holders, lowest first), `retired` (the comments a member marked
        retired or moved, by id), `notes` by id, and `issues` by number."""''',
    '''def view(holders: list[dict], adopting: Collection[int] = ()) -> dict:
        """What the open holders hold: `entries` by id (`text`, `issue`, `comment`, `created`),
        `problems`, each naming its issue, `seeds` (an idea's or a bug's holder by its body's id),
        `nits` (each theme's open holders, lowest first), `retired` (the comments a member marked
        retired or moved, by id), `notes` by id, and `issues` by number. `adopting` is the issues an
        `adopt:<id>:<N>` key names (`adopting()`): someone filed each, so its body never names its
        seed, even before its entry is posted."""''')
    rep('''        if held:
                out["seeds"].setdefault(held, h["number"])
            elif said:
                out["seeds"].setdefault(said.group(1), h["number"])
            else:''',
    '''        # An issue someone filed is named by its entry alone: between `filed()`'s label and
            # `post()`'s entry, a stopped run's window, a marker its filer planted takes no seed.
            if held:
                out["seeds"].setdefault(held, h["number"])
            elif h["number"] in adopting:
                out["problems"].append(
                    f"#{h['number']} was labelled to hold a seed someone filed, and its entry isn't "
                    "posted yet: the stopped run's rerun posts it"
                )
            elif said:
                out["seeds"].setdefault(said.group(1), h["number"])
            else:''')
    rep('''def sends(home: Path) -> dict:
        """`REGISTER_SENDS`: each write's key, to `{state, number, comment}`."""
        return _load(sdlc.main_root(home), REGISTER_SENDS)
    ''', '''def sends(home: Path) -> dict:
        """`REGISTER_SENDS`: each write's key, to `{state, number, comment}`."""
        return _load(sdlc.main_root(home), REGISTER_SENDS)


    def adopting(home: Path) -> set[int]:
        """Every issue an `adopt:<id>:<N>` key in `REGISTER_SENDS` names: one someone filed that a run
        labelled to hold its seed (`_Run.filed()`), for `view()`."""
        found = set()
        for key in sends(home):
            kind, _, rest = key.partition(":")
            number = rest.rpartition(":")[2]
            if kind == "adopt" and number.isdigit():
                found.add(int(number))
        return found
    ''')
    rep("view(_holders(root))", "view(_holders(root), adopting(root))", 6)
    rep("view(fresh(root))", "view(fresh(root), adopting(root))", 1)
    rep("view(fresh(home))", "view(fresh(home), adopting(home))", 4)
    rep("view(fresh(run.home))", "view(fresh(run.home), adopting(run.home))", 1)
    p.write_text(s)
    EOF
    grep -n "^from\|^import\|Collection" scripts/register_github.py | head
Exit: 0
Output:
    56:from __future__ import annotations
    58:import hashlib
    59:import json
    60:import re
    61:import threading
    62:from contextlib import contextmanager, suppress
    63:from datetime import UTC, datetime
    64:from pathlib import Path
    278:def view(holders: list[dict], adopting: Collection[int] = ()) -> dict:

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    for old, new in [
        ("def view(holders: list[dict], adopting: Collection[int] = ()) -> dict:", "def view(holders: list[dict], adopted: Collection[int] = ()) -> dict:"),
        ("retired or moved, by id), `notes` by id, and `issues` by number. `adopting` is the issues an", "retired or moved, by id), `notes` by id, and `issues` by number. `adopted` is the issues an"),
        ('        elif h["number"] in adopting:', '        elif h["number"] in adopted:'),
        ("import threading\n", "import threading\nfrom collections.abc import Collection\n"),
    ]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts/register_github.py && uv run --group dev ruff format scripts/register_github.py tests/test_register_github.py && uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_pending_adoption_ignores_a_planted_seed_marker 2>&1 | grep -E "^E |passed|failed|Error" | head -8
Exit: 0
Output:
    All checks passed!
    2 files left unchanged
    1 passed in 1.33s
    [This command modified 1 file you've previously read: scripts/register_github.py. Call Read before editing.]

### Call 14

Command:
    grep -n 'elif h\["number"\] in adopted:\|    return found$' scripts/register_github.py
Exit: 0
Output:
    124:    return found
    173:    return found
    348:        elif h["number"] in adopted:
    441:    return found

### Call 15

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_pending_adoption_ignores_a_planted_seed_marker 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'2026-12-01-1': 5}
    E       assert {'2026-12-01-1': 5} == {'2026-12-01-1': 7}
    1 failed in 0.63s

### Call 16

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_pending_adoption_ignores_a_planted_seed_marker 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: []
    E       assert []
    1 failed in 1.15s

### Call 17

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_pending_adoption_ignores_a_planted_seed_marker 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: 10
    E       assert 10 not in (None, 10)
    1 failed in 0.65s

### Call 18

Command:
    grep -n "def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal" -A16 tests/test_register_github.py | head -18
Exit: 0
Output:
    1230:def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
    1231-    """585 R11 (round 2): the factory's `start` on a change `/sdlc:intent` opened on an issue
    1232-    someone filed records that issue in the records ledger while it can be read, once, so the
    1233-    filer closing it later still leaves the landing's `issue` signal on, through
    1234-    `intent_closes()`."""
    1235-    import in_process
    1236-    import intents
    1237-
    1238-    spec = importlib.util.spec_from_file_location(
    1239-        "factory_for_register", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    1240-    )
    1241-    factory = importlib.util.module_from_spec(spec)
    1242-    spec.loader.exec_module(factory)
    1243-    in_process.in_process(monkeypatch, factory, sdlc)
    1244-    root, folder = _taken(tmp_path, capsys)
    1245-    intent = intents.write(folder / "intent.md")
    1246-    text = intent.read_text(encoding="utf-8").replace("\nidea:\n", "\nidea: 2026-12-02-1\n", 1)

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    old_head = '''def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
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
    '''
    new_head = '''def _factory(monkeypatch):
        """`factory.py`, loaded by path, its `sdlc.py` calls run in this process on this file's
        `sdlc`."""
        import in_process

        spec = importlib.util.spec_from_file_location(
            "factory_for_register", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        )
        factory = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(factory)
        in_process.in_process(monkeypatch, factory, sdlc)
        return factory


    def _naming_its_seed(folder: Path, seed: str | None) -> Path:
        """The change's intent written as `/sdlc:intent` writes it, its `idea:` naming `seed`."""
        import intents

        intent = intents.write(folder / "intent.md")
        text = intent.read_text(encoding="utf-8")
        if seed:
            text = text.replace("\\nidea:\\n", f"\\nidea: {seed}\\n", 1)
        intent.write_text(text, encoding="utf-8", newline="\\n")
        return intent


    def _closed(tmp_path: Path, root: Path, number: int) -> None:
        """Issue `number` closed on GitHub, as its filer can, and the register's copy dropped."""
        state = json.loads((tmp_path / "gh.json").read_text())
        next(i for i in state["issues"] if i["number"] == number)["state"] = "CLOSED"
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink(missing_ok=True)


    def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
        """585 R11 (round 2): the factory's `start` on a change `/sdlc:intent` opened on an issue
        someone filed records that issue in the records ledger while it can be read, once, so the
        filer closing it later still leaves the landing's `issue` signal on, through
        `intent_closes()`."""
        factory = _factory(monkeypatch)
        root, folder = _taken(tmp_path, capsys)
        _naming_its_seed(folder, "2026-12-02-1")
    '''
    assert s.count(old_head) == 1
    s = s.replace(old_head, new_head)
    anchor = "SPLIT = (\"## [2026-12-02-2] [idea] Keep the pin order"
    d5 = '''def test_an_own_issue_closed_before_start_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
        """585 R11 (patch 1, D5): a filer who closes their own issue before the factory's `start`
        leaves `closes` saying `filed_unread` (#N isn't open in the register); `start` records N in
        the ledger on that too, so the landing's `issue` signal holds even once the branch's intent
        has lost its `idea:` line, after which preflight sees no seed and says neither."""
        factory = _factory(monkeypatch)
        root, folder = _taken(tmp_path, capsys)
        intent = _naming_its_seed(folder, "2026-12-02-1")
        _closed(tmp_path, root, 10)
        tree = folder.parents[2]
        capsys.readouterr()
        factory.cmd_start(tree, "010", "build")
        out = capsys.readouterr().out
        assert factory.intent_closes(folder) == "[10]", out
        _naming_its_seed(folder, None)
        assert "idea: 2026" not in intent.read_text(encoding="utf-8")
        said = sdlc._closes_report(root, folder)
        assert "filed" not in said and "filed_unread" not in said, said
        kinds: list[str] = []
        cfg = factory.load_config(tree)[0]
        factory.landing.land_signals(folder, tree, "READY", cfg, pre={"closes": said}, kinds=kinds)
        assert "issue" in kinds, kinds


    '''
    i = s.index(anchor)
    s = s[:i] + d5 + s[i:]
    p.write_text(s)
    EOF
    sed -n '/^def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal/,/^def test_an_own_issue_closed/p' tests/test_register_github.py
Exit: 0
Output:
        root, folder = _taken(tmp_path, capsys)
        _naming_its_seed(folder, "2026-12-02-1")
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


    def test_an_own_issue_closed_before_start_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):

### Call 20

Command:
    uv run --group dev ruff format tests/test_register_github.py && uv run --group dev ruff check tests/test_register_github.py && uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -5
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    E       AssertionError: {
    E       assert None == '[10]'
    1 failed, 1 passed in 1.92s

### Call 21

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -5
Exit: 0
Output:
    All checks passed!
    1 file left unchanged
    E       AssertionError: assert 'idea: 2026' not in '---\nid: 01...\nWritten.\n'
    1 failed, 1 passed in 1.89s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    old = '''    if seed:
            text = text.replace("\\nidea:\\n", f"\\nidea: {seed}\\n", 1)
    '''
    new = '''    text = re.sub(r"(?m)^idea:.*$", f"idea: {seed}" if seed else "idea:", text, count=1)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s = s.replace('''    """The change's intent written as `/sdlc:intent` writes it, its `idea:` naming `seed`."""''',
                  '''    """The change's intent written as `/sdlc:intent` writes it, its `idea:` naming `seed`, or
        empty, as a branch could leave it."""''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/test_register_github.py && uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -5
Exit: 0
Output:
    All checks passed!
    2 passed in 1.97s

### Call 23

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {
    E       assert None == '[10]'
    1 failed in 1.11s

### Call 24

Command:
    grep -n "isn't open in the register" scripts/sdlc.py docs/REFERENCE.md plugins/factory/README.md; sed -n 1370,1385p docs/REFERENCE.md; grep -n "one opened by hand at \`start\`" -B4 -A3 plugins/factory/README.md; grep -n "Every seed's holder\|seed marker\|stopped run" docs/REFERENCE.md | head
Exit: 0
Output:
    `closes:` line, and `preflight` names it as `filed`. The member's entry decides, its `Issue:` naming
    its own issue, so a filer editing their body can't clear it; the body's `<!-- sdlc:filed -->` line
    only adds to it. When the register can't be read, or the change takes a seed and its own issue isn't
    open in it, as when its filer closed it, `preflight` reports `filed_unread` with the reason instead.
    The factory's landing reads either as its `issue` signal, and the records ledger keeps the number,
    read while the issue is open: when `open-seed` or autopilot opens the change, and for one opened by
    hand at `start` or its first agent run.

    An issue that opens with `<!-- sdlc:host-bug:` was filed by `/sdlc:bug` in another repo (see
    *Trackers*): `intake` flags it `from_host`, and the entry triage files from it carries
    `Origin: host`.

    455-  gate clears nothing, and `gate` and `accept` refuse to add to it (remove it and run them
    456-  again). A reused gate's PASS is vouched before it is written, as a gate that ran. It also records the intent's `closes:` when
    457-  a run starts, before any agent runs, and the change's own issue when someone filed it for its
    458-  seed, which `closes:` never names (585): as `open-seed` and autopilot open the change, and for
    459:  one opened by hand at `start` or its first agent run, while `sdlc.py closes` still reads it as
    460-  `filed`, so its filer closing it later lifts nothing; what a change closes
    461-  is those records and the intent's `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
    462-  carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit

### Call 25

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    start = s.index("With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue\n")
    end = s.index("hand at `start` or its first agent run.\n", start) + len("hand at `start` or its first agent run.\n")
    para = " ".join(s[start:end].split())
    old = ("The factory's landing reads either as its `issue` signal, and the records ledger keeps the number, "
           "read while the issue is open: when `open-seed` or autopilot opens the change, and for one opened by "
           "hand at `start` or its first agent run.")
    assert old in para
    para = para.replace(old,
        "The factory's landing reads either as its `issue` signal, and the records ledger keeps the number: "
        "when `open-seed` or autopilot opens the change, and for one opened by hand at `start` or its first "
        "agent run, where `closes` says `filed`, or `filed_unread` because the issue isn't open, so the signal "
        "never rests on an `idea:` line a branch could edit out later.")
    wrapped = "\n".join(textwrap.wrap(para, 100, break_on_hyphens=False, break_long_words=False)) + "\n"
    s = s[:start] + wrapped + s[end:]
    p.write_text(s)

    r = Path("plugins/factory/README.md")
    t = r.read_text()
    old = """  one opened by hand at `start` or its first agent run, while `sdlc.py closes` still reads it as
      `filed`, so its filer closing it later lifts nothing; what a change closes"""
    new = """  one opened by hand at `start` or its first agent run, where `sdlc.py closes` reads it as
      `filed`, or as `filed_unread` because its filer closed it already, so its filer closing it, then
      or later, lifts nothing; what a change closes"""
    assert t.count(old) == 1
    r.write_text(t.replace(old, new))
    EOF
    sed -n 1367,1385p docs/REFERENCE.md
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
    The factory's landing reads either as its `issue` signal, and the records ledger keeps the number:
    when `open-seed` or autopilot opens the change, and for one opened by hand at `start` or its first
    agent run, where `closes` says `filed`, or `filed_unread` because the issue isn't open, so the
    signal never rests on an `idea:` line a branch could edit out later.

    An issue that opens with `<!-- sdlc:host-bug:` was filed by `/sdlc:bug` in another repo (see
    *Trackers*): `intake` flags it `from_host`, and the entry triage files from it carries
    `Origin: host`.

### Call 26

Command:
    sed -n 8,30p scripts/register_github.py; git grep -n "sdlc:seed:\|seed marker\|stopped run" -- docs README.md plugins/factory/README.md | head
Exit: 0
Output:
      issue itself (585, `_Run.filed()`, `adoptable()`): labelled, its entry posted, its body the
      filer's and never read, its seed's id read from the entry (`view()`), and whether it was filed
      from itself too (`filed_from_itself()`); once a change takes it, the filer's body is kept below
      `FILED_MARK` (`adopt()`), and a drop gives it back as filed.
    - A retired entry's comment keeps its text under `<!-- sdlc:retired:<id> -->` and a line saying
      why; a nit moved to another theme's issue, under `<!-- sdlc:moved:<id> -->`. A seed's design notes
      are a comment of their own, `<!-- sdlc:notes:<id> -->`, never part of what `read()` returns.
    - Labels mirror the entry's lines (`sdlc:<kind>`, `theme:<name>`, `priority:<word>`) for people
      browsing GitHub: the text decides, and a label edited by hand is put back at the next write.

    Issue text is untrusted: an entry is read only from a comment whose first line is its marker, on a
    holder, by an `OWNER`, `MEMBER` or `COLLABORATOR`, no longer than `ENTRY_CAP`, holding one entry
    whose id is the marker's and no fence left open (`view()`); each other comment carrying an entry
    marker is a problem `vet` names, never an entry. A retired or moved mark is read only from a member
    too, since a retirement's rerun closes the issue it names; anyone else's is a problem.

    The calls:

    - `read(root, at=None)`: the open entries rendered in the shape `sdlc.parse_entries()` reads, in id
    docs/REFERENCE.md:1272:| An issue labelled `sdlc:idea` or `sdlc:bug` | one idea or bug: its first comment, opening `<!-- sdlc:entry:<id> -->`, is the entry, word for word. One the plugin opened has a body opening `<!-- sdlc:seed:<id> -->`,

### Call 27

Command:
    sed -n 8,18p scripts/register_github.py
Exit: 0
Output:
      the file would hold it. Its holder is an open issue carrying a seed label (`KIND_LABELS`): one
      issue per idea or bug, its body marked `<!-- sdlc:seed:<id> -->`; one per theme for the nits,
      `Nits: <theme>`, marked `<!-- sdlc:nits:<theme> -->`. A body is a summary this module writes
      and never reads. An idea or a bug whose `Issue:` line's first issue someone filed is held on that
      issue itself (585, `_Run.filed()`, `adoptable()`): labelled, its entry posted, its body the
      filer's and never read, its seed's id read from the entry alone (`view()`), never from a marker
      in its body, even while a stopped run's `adopt:<id>:<N>` key waits on the entry (`adopting()`),
      and whether it was filed
      from itself too (`filed_from_itself()`); once a change takes it, the filer's body is kept below
      `FILED_MARK` (`adopt()`), and a drop gives it back as filed.
    - A retired entry's comment keeps its text under `<!-- sdlc:retired:<id> -->` and a line saying

### Call 28

Command:
    grep -n "^## Work order\|Round 2's rework\|agent_run_records_a_filed_own_issue_without_start" .sdlc/work/585-triage-adopts-the-filed-issue/plan.md; ls .sdlc/work/585-triage-adopts-the-filed-issue/build/
Exit: 0
Output:
    100:  `test_an_agent_run_records_a_filed_own_issue_without_start` (`tests/test_factory_decisions.py`).
    102:## Work order
    136:  `test_an_agent_run_records_a_filed_own_issue_without_start`.
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    round-3.behaviour.evidence.md
    round-3.evidence.md
    round-3.files
    round-3.gate.md
    round-3.md

### Call 29

Command:
    cat .sdlc/work/585-triage-adopts-the-filed-issue/build/patch-1.ask.md | head -30
Exit: 0
Output:
    ANSWER: D5
    ANSWER: D6
    BASE-TREE: 82e3c4624680ecc24fa15fef4c33048023abd8f8

### Call 30

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    287 files already formatted

### Call 31

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_modules.py tests/test_intake.py tests/test_archive.py tests/test_round_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 79%]
    ........................................................................ [ 92%]
    .......................................                                  [100%]
    543 passed in 206.04s (0:03:26)

### Call 32

Command:
    uv run --group dev pytest -q -n 1 tests/test_register_github.py::test_a_pending_adoption_ignores_a_planted_seed_marker tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_register_github.py::test_a_planted_seed_marker_takes_no_other_seed
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 3.26s

### Call 33

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 34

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

### Call 35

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

