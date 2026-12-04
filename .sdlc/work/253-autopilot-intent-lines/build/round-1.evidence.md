# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8cd86ac7-84b4-46e5-98bf-ece2c58862e9
Task: build

### Call 1

Command:
    ls .sdlc/work/253-autopilot-intent-lines && cat .sdlc/work/253-autopilot-intent-lines/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - `serves:` recorded on an autopilot intent is autopilot's call, not the person's. `opened_by:
      autopilot` already marks it. The retrospective must keep reading it as autopilot's (216's rule
      that its calls are never folded into the person's).
    - `opened_intent()` keeps editing frontmatter by line, never through YAML (`id: 0NN` stays as
      written).
    - Autopilot holds this change when a run builds it, since it touches the code the run runs (248).

    ## Open questions

    - Should a writer-chosen `serves:` count in the retrospective's outcome scoring at all, or only
      a goal-derived one?
    - Should `status` treat a missing `serves:` on an autopilot intent as a problem at all, or only
      at landing?
    ?? .sdlc/work/253-autopilot-intent-lines/
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 2

Command:
    grep -n "opened_intent\|def open_seed\|Origin\|origin\|serves\|--title\|NNN" plugins/factory/scripts/autopilot.py | head -80; ls .sdlc/work/253-autopilot-intent-lines/runs
Exit: 0
Output:
    361:# The outcomes a goal's text ends with, `(O1, O3)`, which its title leaves out: `serves` holds them.
    389:    stated goal's, None. None narrows nothing: the planner judges what serves it."""
    402:    serving = [m for m in direction["milestones"] if arg in (m.get("serves") or [])]
    413:    `source`, `arg`, `title`, `serves` and `scope`. (None, None) for no goal, (None, why) for an
    424:                "serves": list(found.get("serves") or [])}  # fmt: skip
    430:        goal = {"source": "register", "arg": arg, "title": f"the {theme} theme", "serves": []}
    432:        goal = {"source": "stated", "arg": arg, "title": arg, "serves": []}
    999:    if goal.get("serves"):
    1000:        lines.append(f"- Serves: {', '.join(goal['serves'])}")
    1042:def open_seed(
    1097:        opened_intent(intent.read_text(encoding="utf-8"), draft, seed, depends, list(issues)),
    1113:def opened_intent(
    1733:        serves = f", serving {', '.join(goal['serves'])}" if goal["serves"] else ""
    1735:            f'- {goal["arg"]} "{goal["title"]}", {SOURCES[goal["source"]]}{serves}: '
    1764:        else {**{k: goal[k] for k in ("source", "arg", "title", "serves")}, "count": len(found)}
    builder.sessions

### Call 3

Command:
    sed -n 960,1180p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    def near(mine: dict) -> bool:
        """A building change nearly ready: at `approve`, or reviewed in its last round."""
        reading = mine.get("reading") or {}
        return reading.get("next") == "approve" or (
            reading.get("round") is not None and reading.get("round") == reading.get("limit")
            and reading.get("next") in ("review", "arbitrate", "gate", "fix")
        )  # fmt: skip


    def landing_due(state: dict, batch: int) -> list[str]:
        """The ready changes to land now, or []: none while a change still building is nearly ready
        and has been for less than `wait` minutes, unless the ready ones already fill a batch."""
        ready = [n for n, m in state["changes"].items() if m["place"] == "ready"]
        if not ready:
            return []
        if len(ready) >= batch:
            return ready[:batch]
        wait_s = state["config"]["wait"] * 60
        for mine in state["changes"].values():

### Call 4

Command:
    grep -n "def serves_errors" -A40 scripts/sdlc.py; grep -n "def product_outcomes\|def open_outcomes\|def outcomes\|OUTCOME_RE\|def read_product" scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    1123-    found, quote = [], ""
    1124-    for i, ch in enumerate(text):
    1125-        if quote:
    1126-            quote = "" if ch == quote else quote
    1127-        elif ch in "\"'":
    1128-            quote = ch
    1129-        elif text.startswith(stop, i):
    1130-            found.append(i)
    1131-    return found
    1132-
    1133-
    1134-def _value(text: str) -> str:
    1135-    """One frontmatter value: a trailing ` #` comment dropped, then its quotes."""
    1136-    cut = _outside_quotes(text, " #")
    1137-    text = (text[: cut[0]] if cut else text).strip()
    1138-    return text[1:-1] if len(text) > 1 and text[0] == text[-1] and text[0] in "\"'" else text
    1139-
    1140-
    1141-def _frontmatter_entry(text: str, key: str) -> tuple[bool, list[str]] | None:
    1142-    """(written as a list, its items) for `key:` in `text`'s frontmatter, or None when absent.

### Call 5

Command:
    cat plugins/factory/agents/intent-writer.md; grep -n "origin" scripts/sdlc.py | head -40
Exit: 0
Output:
    540:    remote = _git(root, "symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD") or ""
    541:    name = remote.removeprefix("origin/")
    542:    named = remote.startswith("origin/") and name
    563:        return f"no base branch: there is no main and origin/HEAD names none; set {TRUNK_KEY}"
    978:        "origin": None,
    1064:    origin = frontmatter_list(text, "origin") or []
    1065:    if len(origin) > 1:
    1066:        rec["errors"].append(f"origin: one value, got {len(origin)}")
    1067:    elif origin and origin[0] not in ORIGINS:
    1068:        rec["errors"].append(f"origin: must be one of {'|'.join(ORIGINS)}, got {origin[0]!r}")
    1069:    elif origin:
    1070:        rec["origin"] = origin[0]
    2344:        text, origin = render_template(home, artifact, nid, slug, stamp, heading)
    2349:        print(f"  created  {dest / artifact}  ({origin} template)")
    2387:    source, origin = template_path(home, name)
    2395:    return text, origin
    6328:    rec.update(serves=None, moves=[], reworks=[], fixes=[], origin=None)
    6346:    origin = frontmatter_list(text or "", "origin") or []
    6347:    rec["origin"] = origin[0] if len(origin) == 1 and origin[0] in ORIGINS else None
    10530:UPSTREAM_COMMON = {DEFAULT_TRUNK, "master", "origin", "head", "none", "github", "local", "command"}

### Call 6

Command:
    sed -n 160,205p scripts/sdlc.py; grep -n "Origin:" scripts/sdlc.py | head; grep -n "def render_template" -A30 scripts/sdlc.py | head -50; cat templates/intent.md | head -20
Exit: 0
Output:
    ---
    id: NNN
    slug: SLUG
    tier: 1
    impact:
    stage: plan
    created: YYYY-MM-DD
    updated: YYYY-MM-DD
    idea:
    depends_on:
    ---

    # NNN — TITLE

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    <What's wrong or missing today, in the originator's own words. Concrete: name the file, the

### Call 7

Command:
    grep -n "product\|def direction\|\"docs\"\|struck\|OUTCOME" plugins/factory/scripts/autopilot.py | head -40; grep -n "def product_doc\|def read_product\|def parse_product\|def product_items" scripts/sdlc.py scripts/*.py
Exit: 0
Output:
    225:        doc = ((cfg or {}).get("docs") or {}).get(key)
    scripts/sdlc.py:638:def product_doc(root: Path, cfg: dict) -> dict | None:
    scripts/sdlc.py:7389:def product_items(text: str) -> dict:
    scripts/sdlc.py:638:def product_doc(root: Path, cfg: dict) -> dict | None:
    scripts/sdlc.py:7389:def product_items(text: str) -> dict:

### Call 8

Command:
    sed -n 630,680p scripts/sdlc.py; sed -n 7370,7440p scripts/sdlc.py; sed -n 200,260p plugins/factory/scripts/autopilot.py; sed -n 355,440p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
            if found is None:
                return None, f"{arg} {NOT_OPEN}"
            goal = {"source": "direction", "arg": arg, "title": _item_title(found),
                    "serves": list(found.get("serves") or [])}  # fmt: skip
        elif arg.startswith(THEME_GOAL):
            theme = arg[len(THEME_GOAL) :].strip()
            if not theme:
                return None, "a theme goal names its theme: theme:<name>"
            arg = THEME_GOAL + theme
            goal = {"source": "register", "arg": arg, "title": f"the {theme} theme", "serves": []}
        else:
            goal = {"source": "stated", "arg": arg, "title": arg, "serves": []}
        return {**goal, "scope": goal_scope(arg, direction, items)}, None


    def propose_goal(
        direction: dict, items: list[dict], bounds: dict
    ) -> tuple[dict | None, list[dict]]:
        """The goal `--preview` proposes when none is stated (R4), and up to three alternatives, each
        with its `count` of candidates within the bounds: the first open milestone, in the doc's

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py status --json 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(list(d)); print(json.dumps(d.get('product'),indent=0)[:1500]); print(json.dumps(d.get('direction'))[:800])"
Exit: 0
Output:
    ['next_up', 'direction']
    null
    {"goals": [{"id": "G7", "name": "", "title": "The factory takes a change from intent to `main` with a supervisor agent deciding what it can", "serves": ["O1", "O3", "O6"]}, {"id": "G8", "name": "", "title": "A change costs little: its perso

### Call 10

Command:
    grep -n '"next_up"\|"direction":' scripts/sdlc.py | head; grep -n "status_read\|def plan_wave\|def run_once\|def step_open\|open_wave(" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    275:        "direction": ".sdlc/DIRECTION.md",
    11438:    nxt = a.get("next_up")
    11550:        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
    11551:                          "direction": direction_open(home, cfg)}))  # fmt: skip
    11637:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    322:    version, or why they can't be read (`status_read()`, without the direction)."""
    323:    items, _, why = status_read(main)
    370:def status_read(main: Path) -> tuple[list[dict], dict, str | None]:
    473:    items, direction, why = status_read(main)
    872:def plan_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
    1141:def open_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
    1443:        found.append(("wave", lambda: open_wave(main, state_copy(state), items, room)))
    1711:    items, direction, why = status_read(main)

### Call 11

Command:
    sed -n 11530,11555p scripts/sdlc.py; grep -n "def direction_open" -A30 scripts/sdlc.py; sed -n 310,335p plugins/factory/scripts/autopilot.py; sed -n 1420,1450p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                continue
            if mine["place"] == "waiting" and not hard:
                ok, waits = deps_met(main, state, mine)
                mine["why"] = None if ok else f"waits on {waits}"
                if ok:
                    mine["place"] = "spec" if mine["tier"] == 2 else "start"
            if _retry_in(mine) is not None:
                continue  # parked until its retry: it keeps its place in flight (R15)
            if mine["place"] in ("spec", "start", "building") and not hard:
                found.append((name, lambda n=name, m=dict(mine): change_step(main, n, m)))
                busy += 1
        in_flight = sum(1 for m in state["changes"].values() if m["place"] not in ("landed", "held"))
        room = state["config"]["parallel"] - in_flight
        if not stops and room > 0 and "wave" not in running and not state.get("planned_out"):
            found.append(("wave", lambda: open_wave(main, state_copy(state), items, room)))
        if not stops and "train" not in running:
            due = landing_due(state, state["config"]["land_batch"])
            if due:
                found.append(("train", lambda d=due: land_batch(main, state_copy(state), d)))
        return found

### Call 12

Command:
    grep -n "status_items(\|status_read(\|items, why\|def due_steps\|def loop\b\|def run_loop\|def _loop" plugins/factory/scripts/autopilot.py; sed -n 460,500p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    def register_ids(main: Path) -> list[str]:
        """The register's entry ids in the main checkout, in its order (R11): each `## [<id>] [tag]`
        heading `ENTRY_RE` reads, a fenced example never one."""
        path = main / factory.INBOX
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        ids, fenced = [], False
        for line in lines:
            if factory.FENCE_RE.match(line):
                fenced = not fenced
            elif not fenced and (m := factory.ENTRY_RE.match(line)):
                ids.append(m.group(1))
        return list(dict.fromkeys(ids))


    def alternatives(ranked: list[dict], chosen: str) -> list[dict]:
        """Up to three of `ranked`'s goals, other than `chosen`, each its `arg`, `source`, `title`
        and `count`."""
        keys = ("arg", "source", "title", "count")
        return [{k: g[k] for k in keys} for g in ranked if g["arg"] != chosen][:3]

### Call 13

Command:
    grep -n "opened_intent\|def test_open_seed\|open_seed(" tests/test_autopilot.py | head -30; grep -rn "\"--json\"\]\|status --json\|direction_open" tests/*.py | head; grep -rn "intent-writer" tests/*.py | head; grep -n "Origin" scripts/sdlc.py | sed -n 1,20p
Exit: 0
Output:
    tests/test_autopilot.py:349:    """`sdlc.py` as the factory runs it, stood in for: `config` and `status --json` answered, every
    tests/test_autopilot.py:357:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:647:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:1488:    """R10 through the real `sdlc.py` (no stand-in for `_sdlc`): `status --json` gives `next_up`'s
    tests/test_autopilot.py:1775:    """R1 through the real `sdlc.py`: `status --json` gives `direction`, its open goals and
    tests/test_autopilot.py:1780:    code, data, said = factory._sdlc(["status", "--json"], root)
    tests/test_autopilot.py:1786:    code, data, said = factory._sdlc(["status", "--json"], root)
    tests/test_update.py:112:if sys.argv[1:] != ["plugin", "list", "--json"]:
    tests/test_update.py:527:    assert _calls(claude["log"]) == [["plugin", "list", "--json"]]
    tests/test_autopilot.py:555:    """R11: the planner and the intent-writer read and reply; neither lists a tool that writes or
    tests/test_autopilot.py:559:    for name in ("autopilot-planner", "intent-writer"):
    tests/test_autopilot.py:1702:        "intent-writer": {"reply": _draft("drafts-crash")},
    tests/test_autopilot.py:1730:    assert {"autopilot-planner", "intent-writer", "builder", "approver"} <= agents, agents
    tests/test_autopilot.py:2095:    entry; the intent-writer's own tier still decides (2 here, against the planner's 1)."""
    tests/test_prompts.py:377:    # intent-writer, each told its brief.
    tests/test_prompts.py:449:    "You are autopilot's intent-writer",
    tests/test_skills.py:1463:    "intent-writer": {"Read", "Grep", "Glob"},
    197:# nit's own. `Origin: host` marks a seed or bug found using the plugin in another repo, which an
    201:    "Priority", "Origin",
    8417:            # Filed upstream by a host's `/sdlc:bug`: triage writes `Origin: host` on its entry.

### Call 14

Command:
    sed -n 330,420p tests/test_autopilot.py; sed -n 630,700p tests/test_autopilot.py; sed -n 800,880p tests/test_autopilot.py; sed -n 1770,1800p tests/test_autopilot.py
Exit: 0
Output:
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        assert data["direction"] == {"goals": [], "milestones": [], "problems": []}
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "direction")
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        direction = data["direction"]
        assert [g["id"] for g in direction["goals"]] == ["G1", "G3"], "never a struck goal"
        assert direction["goals"][0]["serves"] == ["O1"]
        assert {"id", "name", "title", "serves"} <= set(direction["goals"][0])
        assert [m["id"] for m in direction["milestones"]] == ["M1", "M3"], "never a struck milestone"
        m1, m3 = direction["milestones"]
        assert m1["seeds"] == [S1, S2], "a title resolved to its id; a gone seed left out"
        assert m1["serves"] == ["G1", "O1"] and m3["seeds"] == [S3]
        assert m1["title"] == "Drafts reopen where they were left"
        assert direction["problems"] == []
        items, why = ap.status_items(root)
        assert why is None and items, "next_up is still read"

### Call 15

Command:
    grep -n "^def _draft\|^def _repo\|^SEEDS\|^S1\|^def _begin\|^def _loop\|^INBOX\|^DIRECTION" tests/test_autopilot.py; grep -n "^def _draft" -A15 tests/test_autopilot.py; grep -n "^def _repo" -A30 tests/test_autopilot.py; grep -n "serves_errors(" scripts/*.py
Exit: 0
Output:
    627-class Steps:
    628-    """The stand-in for `run_step` and `_sdlc`, and the log of every argv the loop ran."""
    629-
    630-    def __init__(self, main: Path, monkeypatch, drafts: dict, wave: list[str] | str,
    631-                 readings: dict | None = None) -> None:  # fmt: skip
    632-        self.main, self.drafts, self.wave = main, drafts, wave
    633-        self.readings = {k: list(v) for k, v in (readings or {}).items()}
    634-        self.log: list[tuple[str, list[str]]] = []
    635-        self.hooks: dict = {}
    636-        self.briefs: list[str] = []
    637-        self.items = SEEDS
    638-        monkeypatch.setattr(ap, "run_step", self)
    639-        monkeypatch.setattr(factory, "_sdlc", self.sdlc)
    640-        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    641-        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV,
    642-                           str(_common(main) / factory.AUTOPILOT_RUN_LOCK))  # fmt: skip
    643-
    644-    def sdlc(self, args, cwd):
    scripts/sdlc.py:1062:    rec["errors"] += serves_errors(rec["serves"], product, rec["stage"])
    scripts/sdlc.py:1102:def serves_errors(serves: list[str] | None, product: dict | None, stage: str | None) -> list[str]:

### Call 16

Command:
    sed -n 1740,1772p tests/test_autopilot.py; sed -n 575,594p tests/test_autopilot.py; grep -n "^REGISTER" -A20 tests/test_autopilot.py; grep -rn "PRODUCT.md\|\"product\":" scripts/sdlc.py | head -5; sed -n 1,30p .sdlc/PRODUCT.md
Exit: 0
Output:
    plugin and won't read its code; they read the skills' questions and what lands in their repo.

    ## Problem

    Claude Code will happily change a repo with no record of why, no design anyone approved, and no
    review before it lands. A process that fixes that by adding paperwork gets abandoned. The plugin's
    job is to make each change's why, design and review checkable, in the host's own repo, at a cost
    the person running it keeps paying.

    ## Outcomes

    - O1. **First closed change.** A repo that has never seen the plugin gets from `/sdlc:setup` to its
      first closed change without editing anything the plugin wrote. Measured by:
      `tests/test_adoption.py` passing, and issues filed against setup, `new` or close per release
    - O2. **Nothing lost.** No host loses a change's work or gets one number twice. Measured by: issues
      reporting either, which stays at zero
    - O3. **Few stops.** Each change stops its person at the gates its tier passes and at most one
      more (Tier 1 by hand: intent, ship and close, plus plan when plan mode ran; Tier 2: intent, spec,
      plan, ship and close). Measured by: the stops above that target close records per change, by
      tier and way of running

### Call 17

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    anchor='''    items, why = ap.status_items(root)
        assert why is None and items, "next_up is still read"
    '''
    assert s.count(anchor)==1
    new=anchor+'''

    PRODUCT = """# Product

    > The doc.

    ## Outcomes

    - O1. **Kept.** No draft is lost
    - ~~O2. **Synced.** Drafts sync~~ Dropped: not wanted
    - O3. **Small.** Logs stay small
    """


    @needs_uv
    def test_status_json_gives_the_open_outcomes(tmp_path) -> None:
        """253: `status --json` gives `outcomes`, the product doc's open outcome ids in its order,
        never a struck one, so autopilot stamps only a `serves:` that `vet` accepts; `null` with no
        product doc, where `vet` refuses any `serves:` line."""
        root = _repo(tmp_path)
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        assert data["outcomes"] is None
        (root / ".sdlc" / "PRODUCT.md").write_text(PRODUCT, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "product")
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        assert data["outcomes"] == ["O1", "O3"]
        assert ap.status_read(root)[1]["outcomes"] == ["O1", "O3"]
    '''
    s=s.replace(anchor,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py::test_status_json_gives_the_open_outcomes 2>&1 | tail -5
Exit: 0
Output:
    tests/test_autopilot.py:1822: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_status_json_gives_the_open_outcomes - Ke...
    1 failed in 0.94s

### Call 18

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''        # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1).
            cfg = load_config(home)[0]
            found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
                              "direction": direction_open(home, cfg)}))  # fmt: skip
    '''
    new='''        # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1), and
            # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
            # opens may name (253).
            cfg = load_config(home)[0]
            found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
            product = product_doc(home, cfg)
            outcomes = None if product is None else [
                i["id"] for i in product["items"] if i["status"] == "open"
            ]  # fmt: skip
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes}))  # fmt: skip
    '''
    assert s.count(old)==1
    s=s.replace(old,new); open(p,'w').write(s)
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''def status_read(main: Path) -> tuple[list[dict], dict, str | None]:
        """`sdlc.py status --json`'s `next_up` items and its `direction` (231 R1), through the
        `sdlc.py` of the factory's own version, or why they can't be read."""
        code, data, said = factory._sdlc(["status", "--json"], main)
        empty = {"goals": [], "milestones": [], "problems": []}
        if code or data is None:
            return [], empty, f"sdlc.py status couldn't be read: {said.strip()[-300:]}"
        direction = data.get("direction") if isinstance(data.get("direction"), dict) else {}
        return (list((data.get("next_up") or {}).get("items") or []),
                {k: list(direction.get(k) or []) for k in empty}, None)  # fmt: skip
    '''
    new='''def status_read(main: Path) -> tuple[list[dict], dict, str | None]:
        """`sdlc.py status --json`'s `next_up` items and its `direction` (231 R1), through the
        `sdlc.py` of the factory's own version, or why they can't be read. The direction carries the
        product doc's open `outcomes` too (253): None with no product doc, or none read."""
        code, data, said = factory._sdlc(["status", "--json"], main)
        empty = {"goals": [], "milestones": [], "problems": []}
        if code or data is None:
            return [], {**empty, "outcomes": None}, f"sdlc.py status couldn't be read: {said.strip()[-300:]}"
        direction = data.get("direction") if isinstance(data.get("direction"), dict) else {}
        outcomes = data.get("outcomes")
        return (list((data.get("next_up") or {}).get("items") or []),
                {**{k: list(direction.get(k) or []) for k in empty},
                 "outcomes": list(outcomes) if isinstance(outcomes, list) else None}, None)  # fmt: skip
    '''
    assert s.count(old)==1
    s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py::test_status_json_gives_the_open_outcomes tests/test_autopilot.py::test_goals_come_from_the_real_status_json 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 1.63s

### Call 19

Command:
    grep -rn "status_read\|\"problems\": \[\]}" tests/ | grep -v "def test" | head; grep -n "def frontmatter" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    944-
    945-
    946-def find_change(root: Path, ident: str) -> tuple[Path | None, str | None]:
    --
    7071:def frontmatter_ids(text: str, key: str) -> list[str]:
    7072-    """The register ids an intent's `key:` names (`idea: 2026-11-17-6`, `fixes: [a, b]`), read as
    7073-    text: a value naming its seed by title is skipped, never matched."""
    7074-    value = frontmatter(text).get(key, "").strip()
    7075-    if value.startswith("[") and value.endswith("]"):
    7076-        value = value[1:-1]
    7077-    found = [v.strip().strip("'\"") for v in value.split(",")]
    7078-    return [v for v in found if ENTRY_ID_RE.match(v)]
    7079-
    7080-
    7081-def accept_path(folder: Path) -> Path:
    7082-    """The change's acceptance checks as the landing ran them: beside the landing's gate files."""
    7083-    return folder / LAND_ACCEPT
    7084-
    7085-
    7086-def accept_build(root: Path, folder: Path) -> str:

### Call 20

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    anchor='''def test_a_seed_with_an_issue_is_opened_with_closes(tmp_path, capsys, monkeypatch) -> None:'''
    assert s.count(anchor)==1
    new='''SCAFFOLD = ("---\\nid: 007\\nslug: keep-drafts\\ntier: 1\\nstage: plan\\nidea:\\ndepends_on:\\n---\\n\\n"
                "# 007 — TITLE\\n")


    def test_opened_intent_stamps_serves_origin_and_number() -> None:
        """253: `opened_intent()` sets `serves:` and `origin:` by line beside `idea:`, `id:` kept as
        written, and gives the body's `# NNN` heading the change's number; a `serves` of None (no
        product doc) writes no line, since `vet` refuses one there."""
        draft = ("---\\nslug: keep-drafts\\ntier: 1\\nserves: [O9]\\n---\\n\\n# NNN — Keep drafts\\n\\n"
                 "## Problem\\n\\nNo NNN here is touched.\\n\\n# NNN — a later heading\\n")
        text = ap.opened_intent(SCAFFOLD, draft, S1, [], number="007", serves="[O1, O3]",
                                origin="host")  # fmt: skip
        head, body = text.split("---")[1], text.split("---", 2)[2]
        assert re.search(r"^id: 007$", head, re.M), head
        assert re.search(r"^serves: \\[O1, O3\\]$", head, re.M), head
        assert re.search(r"^origin: host$", head, re.M), head
        assert re.search(rf"^idea: {S1}$", head, re.M), head
        assert "serves: [O9]" not in text, "the writer's line is the script's to choose"
        assert body.lstrip().startswith("# 007 — Keep drafts\\n"), body
        assert "No NNN here is touched." in body and "# NNN — a later heading" in body
        bare = ap.opened_intent(SCAFFOLD, draft, S1, [], number="007", serves=None, origin="self")
        assert "serves:" not in bare.split("---")[1] and "origin: self" in bare


    def test_intent_serves_prefers_the_goal_then_the_writer() -> None:
        """253: the goal's outcomes when it has open ones (a goal id read through the direction's
        goals), else the writer's own ids the product doc holds open, else `none`; nothing at all
        with no product doc."""
        goals = [{"id": "G1", "serves": ["O1", "O2"]}]
        assert ap.intent_serves({"serves": ["O3"]}, "[O1]", ["O1", "O3"], goals) == "[O3]"
        assert ap.intent_serves({"serves": ["G1", "O3"]}, "", ["O1", "O3"], goals) == "[O1, O3]"
        assert ap.intent_serves({"serves": ["O2"]}, "[O1, O7]", ["O1", "O3"], goals) == "[O1]"
        assert ap.intent_serves(None, "O3, O1", ["O1", "O3"], goals) == "[O3, O1]"
        assert ap.intent_serves({"serves": []}, "none", ["O1"], goals) == "none"
        assert ap.intent_serves(None, "[O2]", ["O1"], goals) == "none", "never a struck outcome"
        assert ap.intent_serves({"serves": ["O1"]}, "[O1]", None, goals) is None


    def test_seed_origin_reads_the_register(tmp_path) -> None:
        """253: `origin:` is the seed's `Origin: host` line, never the writer's choice; else `self`."""
        root = tmp_path
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text(
            f"# Inbox\\n\\n## [{S1}] [bug] Lost\\n\\nLost it.\\n\\nOrigin: host\\n\\n"
            f"## [{S2}] [idea] Kept\\n\\nOrigin: self\\n\\n## [{S3}] [idea] Plain\\n\\nPlain.\\n",
            encoding="utf-8",
        )
        assert [ap.seed_origin(root, s) for s in (S1, S2, S3)] == ["host", "self", "self"]


    '''+anchor
    s=s.replace(anchor,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "stamps_serves or intent_serves or seed_origin" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_opened_intent_stamps_serves_origin_and_number
    FAILED tests/test_autopilot.py::test_intent_serves_prefers_the_goal_then_the_writer
    FAILED tests/test_autopilot.py::test_seed_origin_reads_the_register - Attribu...
    3 failed, 94 deselected in 0.26s

### Call 21

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''def opened_intent(
        scaffold: str, draft: str, seed: str, depends: list[str], closes: list[int] = ()
    ) -> str:
        """The scaffold `new` wrote, its frontmatter kept line for line (`id:` as it is, never through
        YAML), `idea:`, `depends_on:`, `closes:` (when the seed names issues) and
        `opened_by: autopilot` set by line, then the draft's body."""
        lines = scaffold.splitlines(keepends=True)
        close = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
        if not lines or lines[0].strip() != "---" or close is None:
            return draft
        head = lines[1:close]
        values = {"idea": seed, "depends_on": f"[{', '.join(depends)}]" if depends else "",
                  "opened_by": "autopilot"}  # fmt: skip
        if closes:
            values["closes"] = f"[{', '.join(str(n) for n in closes)}]"
    '''
    new='''# An outcome id on a goal's or the intent-writer's `serves:` line, and a goal id to read through.
    OUTCOME_ID_RE = re.compile(r"\\bO\\d+\\b")
    GOAL_REF_RE = re.compile(r"\\bG\\d+\\b")
    # The template's heading, `# NNN — TITLE`, as a draft keeps it: given the change's number.
    NNN_HEADING_RE = re.compile(r"^# NNN\\b", re.M)
    ORIGIN_LINE_RE = re.compile(r"^Origin:\\s*(\\S+)", re.M)


    def seed_origin(main: Path, seed: str) -> str:
        """The intent's `origin:` (253): `host` when the seed's register entry says `Origin: host`,
        else `self`. Read from the register, never chosen by the intent-writer."""
        m = ORIGIN_LINE_RE.search(seed_text(main, seed))
        return "host" if m and m.group(1).lower() == "host" else "self"


    def intent_serves(
        goal: dict | None, written: str, outcomes: list[str] | None, goals: list[dict]
    ) -> str | None:
        """The `serves:` value an intent autopilot opens carries (253): the run's goal's outcomes (a
        goal id read through the direction's open `goals`), else the intent-writer's own `written`
        ids, each kept only while the product doc holds it open (`outcomes`), else `none`, so a bad
        pick never fails `vet`. None, no line at all, when there is no product doc (`outcomes`
        None), where `vet` refuses one. Autopilot's call, as `opened_by: autopilot` marks it."""
        if outcomes is None:
            return None
        by_goal = {g.get("id"): g.get("serves") or [] for g in goals}
        named = " ".join((goal or {}).get("serves") or [])
        from_goal = [*OUTCOME_ID_RE.findall(named),
                     *(o for g in GOAL_REF_RE.findall(named) for o in by_goal.get(g, []))]  # fmt: skip
        for found in (from_goal, OUTCOME_ID_RE.findall(written or "")):
            kept = [o for o in dict.fromkeys(found) if o in outcomes]
            if kept:
                return f"[{', '.join(kept)}]"
        return "none"


    def opened_intent(
        scaffold: str, draft: str, seed: str, depends: list[str], closes: list[int] = (), *,
        number: str | None = None, serves: str | None = None, origin: str | None = None,
    ) -> str:  # fmt: skip
        """The scaffold `new` wrote, its frontmatter kept line for line (`id:` as it is, never through
        YAML), `idea:`, `depends_on:`, `closes:` (when the seed names issues), `serves:` (when there
        is a product doc), `origin:` and `opened_by: autopilot` set by line, then the draft's body,
        its first `# NNN` heading given the change's `number` (253)."""
        lines = scaffold.splitlines(keepends=True)
        close = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
        if not lines or lines[0].strip() != "---" or close is None:
            return draft
        head = lines[1:close]
        values = {"idea": seed, "depends_on": f"[{', '.join(depends)}]" if depends else "",
                  "opened_by": "autopilot"}  # fmt: skip
        if closes:
            values["closes"] = f"[{', '.join(str(n) for n in closes)}]"
        if serves is not None:
            values["serves"] = serves
        if origin is not None:
            values["origin"] = origin
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    body = "".join(body_lines[end + 1 :] if end is not None else body_lines)
        return "".join(["---\\n", *head, "---\\n", "\\n" if not body.startswith("\\n") else "", body])
    '''
    new='''    body = "".join(body_lines[end + 1 :] if end is not None else body_lines)
        if number:
            body = NNN_HEADING_RE.sub(f"# {number}", body, count=1)
        return "".join(["---\\n", *head, "---\\n", "\\n" if not body.startswith("\\n") else "", body])
    '''
    assert s.count(old)==1
    s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "stamps_serves or intent_serves or seed_origin" 2>&1 | tail -15
Exit: 0
Output:
            """253: the goal's outcomes when it has open ones (a goal id read through the direction's
            goals), else the writer's own ids the product doc holds open, else `none`; nothing at all
            with no product doc."""
            goals = [{"id": "G1", "serves": ["O1", "O2"]}]
            assert ap.intent_serves({"serves": ["O3"]}, "[O1]", ["O1", "O3"], goals) == "[O3]"
    >       assert ap.intent_serves({"serves": ["G1", "O3"]}, "", ["O1", "O3"], goals) == "[O1, O3]"
    E       AssertionError: assert '[O3, O1]' == '[O1, O3]'
    E
    E         - [O1, O3]
    E         + [O3, O1]

    tests/test_autopilot.py:889: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_intent_serves_prefers_the_goal_then_the_writer
    1 failed, 2 passed, 94 deselected in 0.09s

### Call 22

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''    by_goal = {g.get("id"): g.get("serves") or [] for g in goals}
        named = " ".join((goal or {}).get("serves") or [])
        from_goal = [*OUTCOME_ID_RE.findall(named),
                     *(o for g in GOAL_REF_RE.findall(named) for o in by_goal.get(g, []))]  # fmt: skip
        for found in'''
    new='''    by_goal = {g.get("id"): g.get("serves") or [] for g in goals}
        from_goal = [o for ref in (goal or {}).get("serves") or []
                     for o in (by_goal.get(ref, []) if GOAL_REF_RE.fullmatch(ref) else [ref])]  # fmt: skip
        for found in'''
    assert s.count(old)==1
    s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "stamps_serves or intent_serves or seed_origin" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 94 deselected in 0.60s

### Call 23

Command:
    sed -n 735,760p tests/test_autopilot.py
Exit: 0
Output:
    def _loop(root: Path, capsys) -> tuple[int, dict]:
        return _run(capsys, ap.cmd_autopilot, root, "run")


    def test_autopilot_end_to_end(tmp_path, capsys, monkeypatch) -> None:
        """The spec's dry run: two seeds, the second depending on the first, both opened; the second
        built only after the first's `Close` commit (R13); both landed by=autopilot; a summary naming
        both and every call."""
        root = _repo(tmp_path)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts"),
                                          S2: _draft("show-drafts", depends=f"[{S1}]")},
                      [[S1, S2], []])  # fmt: skip
        steps.items = SEEDS[:2]
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "direction")
        kept = {p: (root / p).read_bytes() for p in (".sdlc/work/inbox.md", ".sdlc/DIRECTION.md")}
        _begin(root, capsys)
        code, out = _loop(root, capsys)

### Call 24

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old='''        self.items = SEEDS
            monkeypatch.setattr(ap, "run_step", self)'''
    assert s.count(old)==1
    s=s.replace(old,'''        self.items = SEEDS
            self.outcomes: list[str] | None = None
            monkeypatch.setattr(ap, "run_step", self)''')
    old='''        if args[:2] == ["status", "--json"]:
                return 0, {"next_up": {"items": self.items}}, ""
            if args[0] == "preflight":'''
    assert s.count(old)==1
    s=s.replace(old,'''        if args[:2] == ["status", "--json"]:
                return 0, {"next_up": {"items": self.items}, "outcomes": self.outcomes}, ""
            if args[0] == "preflight":''')
    anchor='''def test_a_seed_with_an_issue_is_opened_with_closes(tmp_path, capsys, monkeypatch) -> None:'''
    new='''def test_an_opened_intent_passes_vet_with_a_product_doc(tmp_path, capsys, monkeypatch) -> None:
        """253: in a repo with a product doc, the intent autopilot files carries `serves:` (the
        writer's pick kept to the open outcomes), `origin: host` from the seed's `Origin: host` line
        and its number in the heading, and `vet` finds nothing wrong with it as soon as it is filed,
        so the change shows as building, not as needing the person."""
        root = _repo(tmp_path)
        (root / ".sdlc" / "PRODUCT.md").write_text(PRODUCT, encoding="utf-8")
        inbox = root / ".sdlc" / "work" / "inbox.md"
        inbox.write_text(REGISTER.replace("Keep them.\\n", "Keep them.\\n\\nOrigin: host\\n"), "utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "product")
        draft = _draft("keep-drafts").replace("tier: 1\\n", "tier: 1\\nserves: [O3, O2]\\n")
        draft = draft.replace("# keep-drafts\\n", "# NNN — Keep drafts\\n")
        steps = Steps(root, monkeypatch, {S1: draft}, [[S1], []], {"keep-drafts": ["stop"]})
        steps.outcomes = ["O1", "O3"]
        _begin(root, capsys)
        _loop(root, capsys)
        (name,) = ap.read_state(root)["changes"]
        folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
        text = (folder / "intent.md").read_text(encoding="utf-8")
        head = text.split("---")[1]
        assert re.search(r"^serves: \\[O3\\]$", head, re.M), head
        assert re.search(r"^origin: host$", head, re.M), head
        assert "\\n# 001 — Keep drafts\\n" in text and "NNN" not in text, text
        rec = sdlc.load_change(folder, folder.parents[2])
        assert rec["serves"] == ["O3"] and rec["origin"] == "host", rec
        assert not rec["errors"], rec["errors"]


    '''+anchor
    s=s.replace(anchor,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py::test_an_opened_intent_passes_vet_with_a_product_doc 2>&1 | grep -E "Error|assert|passed|failed" | head -8
Exit: 0
Output:
    >       assert re.search(r"^serves: \[O3\]$", head, re.M), head
    E       AssertionError:
    E       assert None
    tests/test_autopilot.py:931: AssertionError
    1 failed in 44.83s

### Call 25

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    reps=[('''def open_seed(
        main: Path, state: dict, seed: str, opened: dict[str, str], issues: list[int] | None = (),
        planned: dict | None = None,
    ) -> dict:  # fmt: skip''','''def open_seed(
        main: Path, state: dict, seed: str, opened: dict[str, str], issues: list[int] | None = (),
        planned: dict | None = None, direction: dict | None = None,
    ) -> dict:  # fmt: skip'''),
    ('''    planner's WAVE line for it, goes into the brief as `Planned:` after the entry (231 R10): the
        draft's own `tier:` still decides."""''','''    planner's WAVE line for it, goes into the brief as `Planned:` after the entry (231 R10): the
        draft's own `tier:` still decides. `direction`, `status_read()`'s, gives the open outcomes and
        goals its `serves:` is kept to (`intent_serves()`); its `origin:` is the seed's
        (`seed_origin()`) and its heading gets its number (253)."""'''),
    ('''    intent.write_text(
            opened_intent(intent.read_text(encoding="utf-8"), draft, seed, depends, list(issues)),
            encoding="utf-8", newline="\\n",
        )  # fmt: skip''','''    direction = direction or {}
        serves = intent_serves(state.get("goal"), meta.get("serves") or "",
                               direction.get("outcomes"), direction.get("goals") or [])  # fmt: skip
        intent.write_text(
            opened_intent(intent.read_text(encoding="utf-8"), draft, seed, depends, list(issues),
                          number=created.split("-")[0], serves=serves,
                          origin=seed_origin(main, seed)),
            encoding="utf-8", newline="\\n",
        )  # fmt: skip'''),
    ('''    planned = plan_wave(main, state, items, room)
        opened, done''','''    planned = plan_wave(main, state, items, room)
        # The product doc's open outcomes and the direction's goals, read once for the wave (253).
        _, direction, _ = status_read(main) if planned["wave"] else ([], {}, None)
        opened, done'''),
    ('''        got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed))''',
    '''        got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed),
                            direction)'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n 'planned\["wave"\]\|"wave":' plugins/factory/scripts/autopilot.py | head
Exit: 0
Output:
    106:    "wave": (("agent", "--task", "wave"),),
    882:        return {"wave": [], "why": "no candidate is left within the bounds"}
    890:            return {"wave": [], "why": f"the planner failed: {why}", "results": results}
    895:            return {"wave": wave, "plan": plan, "why": why, "results": results}
    896:    return {"wave": [], "why": f"the planner's plan was refused twice: {problem}",
    913:    plan: dict = {"groups": [], "wave": [], "waits": [], "leave": []}
    922:            group = {"risk": g.group(1), "wave": [], "waits": []}
    1199:    _, direction, _ = status_read(main) if planned["wave"] else ([], {}, None)
    1203:    for seed in planned["wave"]:
    1540:                if key == "wave":

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 73%]
    ..........................                                               [100%]
    98 passed in 63.04s (0:01:03)

### Call 27

Command:
    grep -rn "opened_by: autopilot\|intent-writer" --include=*.md --include=*.py plugins/factory docs README.md | grep -v "^plugins/factory/agents/intent-writer.md" | head -20
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 28

Command:
    grep -rn "opened_by: autopilot\|intent-writer\|idea:. and .opened_by" plugins/factory docs README.md 2>/dev/null | grep -v "agents/intent-writer.md\|tests/" | head -20
Exit: 0
Output:
    plugins/factory/README.md:633:and the intent-writer for each seed's intent (`agent --task intent --seed`, its brief carrying the
    plugins/factory/README.md:634:plan's tier and reason), opened by `sdlc.py new` with `idea:` and `opened_by: autopilot`; and
    plugins/factory/agents/autopilot-planner.md:49:  lines. Its tier is your read of its size, never past the level; the intent-writer's own draft
    plugins/factory/scripts/factory.py:5436:# the intent-writer drafts one seed's intent. Both read and reply alone.
    plugins/factory/scripts/factory.py:5437:AUTOPILOT_TASKS = {"wave": "autopilot-planner", "intent": "intent-writer"}
    plugins/factory/scripts/factory.py:5829:    if role in ("spec-writer", "intent-writer"):
    plugins/factory/scripts/factory.py:6633:    """The planner's (`wave`) or the intent-writer's (`intent`) prompt, naming its brief."""
    plugins/factory/scripts/factory.py:6649:    """Run autopilot's planner (`wave`) or its intent-writer (`intent --seed`) as a fresh session
    plugins/factory/prompts/autopilot.md:14:You are autopilot's intent-writer, while the person is away. Draft the intent for seed ${seed}, whose register entry is in ${brief}, in the shape of ${template}: its frontmatter first, with `slug:` a
    plugins/factory/scripts/autopilot.py:10:Write, through `factory.py agent` (the planner's `wave`, the intent-writer's `intent`, the build's
    plugins/factory/scripts/autopilot.py:268:    the run's briefs, the planner's and intent-writer's replies, `escalations.md`, `summary.md`."""
    plugins/factory/scripts/autopilot.py:1049:    """Open `seed` as a change (R12): the intent-writer drafts its intent, `sdlc.py new` makes its
    plugins/factory/scripts/autopilot.py:1051:    as its `intent.md` with `idea:` and `opened_by: autopilot` stamped in by line. `opened` maps
    plugins/factory/scripts/autopilot.py:1069:        return {"seed": seed, "hold": f"the intent-writer failed: {why}", "results": [result]}
    plugins/factory/scripts/autopilot.py:1076:        return {"seed": seed, "hold": "the intent-writer's draft has no slug or tier 1|2",
    plugins/factory/scripts/autopilot.py:1123:# An outcome id on a goal's or the intent-writer's `serves:` line, and a goal id to read through.
    plugins/factory/scripts/autopilot.py:1133:    else `self`. Read from the register, never chosen by the intent-writer."""
    plugins/factory/scripts/autopilot.py:1142:    goal id read through the direction's open `goals`), else the intent-writer's own `written`
    plugins/factory/scripts/autopilot.py:1145:    None), where `vet` refuses one. Autopilot's call, as `opened_by: autopilot` marks it."""
    plugins/factory/scripts/autopilot.py:1164:    is a product doc), `origin:` and `opened_by: autopilot` set by line, then the draft's body,

### Call 29

Command:
    sed -n 370,385p tests/test_prompts.py; sed -n 440,460p tests/test_prompts.py; ls tests | grep -i snap; sed -n 628,640p plugins/factory/README.md
Exit: 0
Output:
    @needs_files
    def test_no_prompt_prose_in_the_script() -> None:
        """164 R1: no sentence a prompt sends is left in `factory.py`."""
        source = SCRIPT.read_text(encoding="utf-8")
        assert [p for p in PROSE if p in source] == []


    budgets; takes one step for each change in flight, at most `parallel` at once, each as a
    subprocess of `factory.py`: `verdicts`' next step, through the same commands the build skill runs
    (`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its
    `Close` commit, a Tier 2's spec drafted and copied (`write-spec --by autopilot`); asks the planner
    for the next wave's plan while there is room (`agent --task wave`, its reply checked by the script)
    and the intent-writer for each seed's intent (`agent --task intent --seed`, its brief carrying the
    plan's tier and reason), opened by `sdlc.py new` with `idea:` and `opened_by: autopilot`; and
    lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.

    **No WAIT stops it, and none of its calls is yours.** An open default is answered as its default,
    a look as seen, a blocking call with its raiser's first option (`answer --by autopilot`), each
    ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's

### Call 30

Command:
    python3 - <<'EOF'
    import re
    edits={
    'plugins/factory/prompts/autopilot.md':[(
    "and `depends_on:` the change numbers or seed ids it must land after (empty when none); then",
    "`depends_on:` the change numbers or seed ids it must land after (empty when none), and `serves:` the product doc's open outcomes it serves, as `[O1, O3]`, or `none` (the script keeps only ids the doc holds open, and writes `origin:` itself); then")],
    'plugins/factory/README.md':[(
    "opened by `sdlc.py new` with `idea:` and `opened_by: autopilot`; and",
    "opened by `sdlc.py new` with `idea:`, `serves:` (the goal's open outcomes, else the writer's,\nelse `none`), the seed's `origin:`, its number in the heading and `opened_by: autopilot`; and")],
    'plugins/factory/scripts/autopilot.py':[(
    "    as its `intent.md` with `idea:` and `opened_by: autopilot` stamped in by line. `opened` maps",
    "    as its `intent.md` with `idea:`, `serves:`, `origin:` and `opened_by: autopilot` stamped in\n    by line. `opened` maps")],
    'plugins/factory/agents/intent-writer.md':[
    ("""change's `intent.md` once `sdlc.py new` has made the change, with `idea:` and `opened_by:
    autopilot` stamped in by the script.""","""change's `intent.md` once `sdlc.py new` has made the change, with `idea:`, `origin:` (from the
    seed's `Origin:` line) and `opened_by: autopilot` stamped in by the script, and the heading's
    `NNN` given the change's number."""),
    ("""- frontmatter with `slug:` (a short kebab-case name), `tier:` (`1` when its Approach can say the
      whole change; `2` when it needs numbered requirements a reviewer checks), and `depends_on:` (the
      change numbers, or seed ids, it must land after; empty when none);""","""- frontmatter with `slug:` (a short kebab-case name), `tier:` (`1` when its Approach can say the
      whole change; `2` when it needs numbered requirements a reviewer checks), `depends_on:` (the
      change numbers, or seed ids, it must land after; empty when none), and `serves:` (the open
      outcomes of the product doc, `sdlc.py config`'s `docs.product`, that it serves, as `[O1, O3]`,
      or `none`). The run's goal's outcomes take its place when the goal has them, and the script
      keeps only ids the doc holds open, so a pick it can't use becomes `none`;"""),
    ],
    }
    for p,rs in edits.items():
        s=open(p).read()
        for a,b in rs:
            assert s.count(a)==1,(p,a)
            s=s.replace(a,b)
        open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py scripts/sdlc.py tests/test_autopilot.py && uv run --group dev ruff check plugins/factory/scripts/autopilot.py scripts/sdlc.py tests/test_autopilot.py && git diff --stat
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (103 > 100)
        --> plugins/factory/scripts/autopilot.py:1155:101
         |
    1153 |     by_goal = {g.get("id"): g.get("serves") or [] for g in goals}
    1154 |     from_goal = [o for ref in (goal or {}).get("serves") or []
    1155 |                  for o in (by_goal.get(ref, []) if GOAL_REF_RE.fullmatch(ref) else [ref])]  # fmt: skip
         |                                                                                                     ^^^
    1156 |     for found in (from_goal, OUTCOME_ID_RE.findall(written or "")):
    1157 |         kept = [o for o in dict.fromkeys(found) if o in outcomes]
         |

    Found 1 error.
    [This command modified 2 files you've previously read: plugins/factory/scripts/autopilot.py, tests/test_autopilot.py. Call Read before editing.]

### Call 31

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    a='''    from_goal = [o for ref in (goal or {}).get("serves") or []
                     for o in (by_goal.get(ref, []) if GOAL_REF_RE.fullmatch(ref) else [ref])]  # fmt: skip
    '''
    b='''    from_goal = [
            o
            for ref in (goal or {}).get("serves") or []
            for o in (by_goal.get(ref, []) if GOAL_REF_RE.fullmatch(ref) else [ref])
        ]
    '''
    assert s.count(a)==1
    open(p,'w').write(s.replace(a,b))
    EOF
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py scripts/sdlc.py tests/test_autopilot.py; uv run --group dev ruff check plugins/factory/scripts/autopilot.py scripts/sdlc.py tests/test_autopilot.py; git diff scripts/sdlc.py plugins/factory/scripts/autopilot.py | head -150
Exit: 0
Output:
    +    if origin is not None:
    +        values["origin"] = origin
         for key, value in values.items():
             line = f"{key}: {value}".rstrip() + "\n"
             at = next((i for i, ln in enumerate(head) if ln.startswith(f"{key}:")), None)
    @@ -1135,6 +1194,8 @@ def opened_intent(
         body_lines = draft.splitlines(keepends=True)
         end = next((i for i, ln in enumerate(body_lines) if i and ln.strip() == "---"), None)
         body = "".join(body_lines[end + 1 :] if end is not None else body_lines)
    +    if number:
    +        body = NNN_HEADING_RE.sub(f"# {number}", body, count=1)
         return "".join(["---\n", *head, "---\n", "\n" if not body.startswith("\n") else "", body])


    @@ -1142,13 +1203,15 @@ def open_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
         """The planner's wave, each seed in it opened in its order, the budgets read before each
         (R27): an intent opened is a call, so a spent debt opens no more."""
         planned = plan_wave(main, state, items, room)
    +    # The product doc's open outcomes and the direction's goals, read once for the wave (253).
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 32

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    a='''    as its `intent.md` with `idea:`, `serves:`, `origin:` and `opened_by: autopilot` stamped in
        by line. `opened` maps
        the seeds opened before it in the run to their change, so a `depends_on:` naming one reads as
        that change.'''
    b='''    as its `intent.md` with `idea:`, `serves:`, `origin:` and `opened_by: autopilot` stamped in
        by line. `opened` maps the seeds opened before it in the run to their change, so a
        `depends_on:` naming one reads as that change.'''
    assert s.count(a)==1
    open(p,'w').write(s.replace(a,b))
    EOF
    git diff plugins/factory/prompts plugins/factory/agents plugins/factory/README.md | grep "^[+-]" 
Exit: 0
Output:
    +plan's tier and reason), opened by `sdlc.py new` with `idea:`, `serves:` (the goal's open outcomes, else the writer's,
    +else `none`), the seed's `origin:`, its number in the heading and `opened_by: autopilot`; and
    --- a/plugins/factory/agents/intent-writer.md
    +++ b/plugins/factory/agents/intent-writer.md
    -change's `intent.md` once `sdlc.py new` has made the change, with `idea:` and `opened_by:
    -autopilot` stamped in by the script. No person reads it before it is built on, so say plainly
    +change's `intent.md` once `sdlc.py new` has made the change, with `idea:`, `origin:` (from the
    +seed's `Origin:` line) and `opened_by: autopilot` stamped in by the script, and the heading's
    +`NNN` given the change's number. No person reads it before it is built on, so say plainly
    -  whole change; `2` when it needs numbered requirements a reviewer checks), and `depends_on:` (the
    -  change numbers, or seed ids, it must land after; empty when none);
    +  whole change; `2` when it needs numbered requirements a reviewer checks), `depends_on:` (the
    +  change numbers, or seed ids, it must land after; empty when none), and `serves:` (the open
    +  outcomes of the product doc, `sdlc.py config`'s `docs.product`, that it serves, as `[O1, O3]`,
    +  or `none`). The run's goal's outcomes take its place when the goal has them, and the script
    +  keeps only ids the doc holds open, so a pick it can't use becomes `none`;
    --- a/plugins/factory/prompts/autopilot.md
    +++ b/plugins/factory/prompts/autopilot.md
    -You are autopilot's intent-writer, while the person is away. Draft the intent for seed ${seed}, whose register entry is in ${brief}, in the shape of ${template}: its frontmatter first, with `slug:` a short kebab-case name, `tier:` 1 for a
    +You are autopilot's intent-writer, while the person is away. Draft the intent for seed ${seed}, whose register entry is in ${brief}, in the shape of ${template}: its frontmatter first, with `slug:` a short kebab-case name, `tier:` 1 for a

### Call 33

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    a='''plan's tier and reason), opened by `sdlc.py new` with `idea:`, `serves:` (the goal's open outcomes, else the writer's,
    else `none`), the seed's `origin:`, its number in the heading and `opened_by: autopilot`; and'''
    b='''plan's tier and reason), opened by `sdlc.py new` with `idea:`, `serves:` (the goal's open
    outcomes, else the writer's, else `none`), the seed's `origin:`, its number in the heading and
    `opened_by: autopilot`; and'''
    assert s.count(a)==1
    open(p,'w').write(s.replace(a,b))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py
Exit: 1
Output:
            """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
            told = _render(name, tmp_path, monkeypatch)
            path = RECORDED / f"{name}.txt"
            if os.environ.get("SDLC_RECORD_PROMPTS"):
                path.parent.mkdir(exist_ok=True)
                path.write_text(told, encoding="utf-8", newline="\n")
    >       assert told == path.read_text(encoding="utf-8")
    E       AssertionError: assert 'You are auto...pening `---`.' == 'You are auto...pening `---`.'
    E
    E         Skipping 391 identical leading characters in diff, use -v to show
    E         - irements, and `depends_on:` the change numbers or seed ids it must land after (empty when none); then its `## Problem` and `## Outcome` in plain words from the seed and the code, and for a Tier 1 its `## Approach`. Reply with th
    E         ?          ----
    E         + irements, `depends_on:` the change numbers or seed ids it must land after (empty when none), and `serves:` the product doc's open outcomes it serves, as `[O1, O3]`, or `none` (the script keeps only ids the doc holds open, and ..
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show

    tests/test_prompts.py:410: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[autopilot-intent]
    1 failed, 743 passed in 80.51s (0:01:20)

### Call 35

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[autopilot-intent]" 2>&1 | tail -1; git status --short
Exit: 0
Output:
    1 passed in 0.61s
     M plugins/factory/README.md
     M plugins/factory/agents/intent-writer.md
     M plugins/factory/prompts/autopilot.md
     M plugins/factory/scripts/autopilot.py
     M scripts/sdlc.py
     M tests/prompts/autopilot-intent.txt
     M tests/test_autopilot.py
    ?? .sdlc/work/253-autopilot-intent-lines/

### Call 36

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 29%]
    ........................................................................ [ 38%]
    ........................................................................ [ 48%]
    ........................................................................ [ 58%]
    ........................................................................ [ 67%]
    ........................................................................ [ 77%]
    ........................................................................ [ 87%]
    ........................................................................ [ 96%]
    ........................                                                 [100%]
    744 passed in 47.09s

### Call 37

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (119 > 100)
        --> plugins/factory/scripts/autopilot.py:1057:101
         |
    1055 |     as its `intent.md` with `idea:`, `serves:`, `origin:` and `opened_by: autopilot` stamped in
    1056 |     by line. `opened` maps the seeds opened before it in the run to their change, so a
    1057 |     `depends_on:` naming one reads as that change. `issues`, the seed's `Issue:` numbers, become its `closes:` line, as
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    1058 |     `/sdlc:intent` writes it, so the landing's `issue` signal and the issue's close still hold;
    1059 |     None (a line that can't be read) holds the seed before any agent runs (D9). `planned`, the
         |

    Found 1 error.

### Call 38

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    a='''    `depends_on:` naming one reads as that change. `issues`, the seed's `Issue:` numbers, become its `closes:` line, as
        `/sdlc:intent` writes it,'''
    b='''    `depends_on:` naming one reads as that change. `issues`, the seed's `Issue:` numbers, become
        its `closes:` line, as `/sdlc:intent` writes it,'''
    assert s.count(a)==1
    open(p,'w').write(s.replace(a,b))
    EOF
    sed -n 1050,1066p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        main: Path, state: dict, seed: str, opened: dict[str, str], issues: list[int] | None = (),
        planned: dict | None = None, direction: dict | None = None,
    ) -> dict:  # fmt: skip
        """Open `seed` as a change (R12): the intent-writer drafts its intent, `sdlc.py new` makes its
        worktree at the tier the draft says (never above the bounds' level), and the draft is written
        as its `intent.md` with `idea:`, `serves:`, `origin:` and `opened_by: autopilot` stamped in
        by line. `opened` maps the seeds opened before it in the run to their change, so a
        `depends_on:` naming one reads as that change. `issues`, the seed's `Issue:` numbers, become
        its `closes:` line, as `/sdlc:intent` writes it, so the landing's `issue` signal and the issue's close still hold;
        None (a line that can't be read) holds the seed before any agent runs (D9). `planned`, the
        planner's WAVE line for it, goes into the brief as `Planned:` after the entry (231 R10): the
        draft's own `tier:` still decides. `direction`, `status_read()`'s, gives the open outcomes and
        goals its `serves:` is kept to (`intent_serves()`); its `origin:` is the seed's
        (`seed_origin()`) and its heading gets its number (253)."""
        if issues is None:
            return {"seed": seed, "hold": "its Issue: line isn't #N, so its closes: can't be written",
                    "results": []}  # fmt: skip

### Call 39

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    a='''    its `closes:` line, as `/sdlc:intent` writes it, so the landing's `issue` signal and the issue's close still hold;
        None (a line that can't be read) holds the seed before any agent runs (D9). `planned`, the
        planner's WAVE line for it, goes into the brief as `Planned:` after the entry (231 R10): the
        draft's own `tier:` still decides.'''
    b='''    its `closes:` line, as `/sdlc:intent` writes it, so the landing's `issue` signal and the
        issue's close still hold; None (a line that can't be read) holds the seed before any agent
        runs (D9). `planned`, the planner's WAVE line for it, goes into the brief as `Planned:` after
        the entry (231 R10): the draft's own `tier:` still decides.'''
    assert s.count(a)==1
    open(p,'w').write(s.replace(a,b))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 40

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (123 > 100)
        --> plugins/factory/scripts/autopilot.py:1061:101
         |
    1059 |     issue's close still hold; None (a line that can't be read) holds the seed before any agent
    1060 |     runs (D9). `planned`, the planner's WAVE line for it, goes into the brief as `Planned:` after
    1061 |     the entry (231 R10): the draft's own `tier:` still decides. `direction`, `status_read()`'s, gives the open outcomes and
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^
    1062 |     goals its `serves:` is kept to (`intent_serves()`); its `origin:` is the seed's
    1063 |     (`seed_origin()`) and its heading gets its number (253)."""
         |

    Found 1 error.

### Call 41

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    a='''    the entry (231 R10): the draft's own `tier:` still decides. `direction`, `status_read()`'s, gives the open outcomes and
        goals its `serves:` is kept to (`intent_serves()`); its `origin:` is the seed's
        (`seed_origin()`) and its heading gets its number (253)."""'''
    b='''    the entry (231 R10): the draft's own `tier:` still decides. `direction`, `status_read()`'s,
        gives the open outcomes and goals its `serves:` is kept to (`intent_serves()`); its `origin:`
        is the seed's (`seed_origin()`) and its heading gets its number (253)."""'''
    assert s.count(a)==1
    open(p,'w').write(s.replace(a,b))
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    350 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 42

Command:
    grep -rln '"--json"' tests/ | xargs grep -ln "status" | head; grep -rn 'next_up.*direction\|== {"next_up"' tests/ | head
Exit: 0
Output:
    tests/test_update.py
    tests/test_archive.py
    tests/test_evals.py
    tests/test_autopilot.py
    tests/test_base_ci.py
    tests/test_autopilot.py:2038:        return 0, {"next_up": {"items": items}, "direction": direction}, ""

### Call 43

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_prompts.py tests/test_archive.py tests/test_evals.py tests/test_base_ci.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 49%]
    ........................................................................ [ 65%]
    ........................................................................ [ 82%]
    ........................................................................ [ 98%]
    .....                                                                    [100%]
    437 passed in 74.75s (0:01:14)

## Run 2

Session: 8cd86ac7-84b4-46e5-98bf-ece2c58862e9
Task: mend

### Call 1

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    355 files already formatted

### Call 2

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_archive.py tests/test_evals.py tests/test_base_ci.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 14%]
    ........................................................................ [ 21%]
    ........................................................................ [ 28%]
    ........................................................................ [ 35%]
    ........................................................................ [ 42%]
    ........................................................................ [ 49%]
    ........................................................................ [ 57%]
    ........................................................................ [ 64%]
    ........................................................................ [ 71%]
    ........................................................................ [ 78%]
    ........................................................................ [ 85%]
    ........................................................................ [ 92%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    1009 passed in 123.51s (0:02:03)

