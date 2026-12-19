# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 64fd2398-13bc-40e9-b17e-08e4285455d3
Task: build

### Call 1

Command:
    ls .sdlc/work/463-owed-deploy-steps-and-card/ && cat .sdlc/work/463-owed-deploy-steps-and-card/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    463-owed-deploy-steps-and-card: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/463-owed-deploy-steps-and-card/ && git status --short && git log --oneline -3
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md
    ?? .sdlc/work/463-owed-deploy-steps-and-card/
    a967ec6e File 2026-12-19-20
    592ba40e Close 459-machine-reading-says-its-age
    86302094 The Machine strip says how old its reading is, and never shows a stale one as current

### Call 3

Command:
    grep -n "deploy\|DEPLOY" scripts/closing.py | head -120
Exit: 0
Output:
    1583:        entry = {"state": "pending", "command": c.deploy["command"], "at": sdlc._checked_now()}
    1584:        c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
    1586:            c.report["deploy_record_failed"] = c.unrecorded
    1648:def _step_deploy(c: _Close) -> None:
    1652:    plan, report = c.deploy, c.report
    1653:    entry = sdlc.deploy_record(c.main).get(c.branch)
    1656:        owed = "the deploy record couldn't be written"
    1665:        report["deploy"] = {**plan, "ran": False, "why": "its record holds no pending deploy"}
    1668:        outcome = _run_deploy(c.main, plan["command"])
    1669:    report["deploy"] = outcome
    1671:        report["done"].append("deploy")
    1676:        if err := sdlc._write_deploy_record(c.main, c.branch, kept):
    1677:            report["deploy_record_failed"] = err
    1680:def _run_deploy(main: Path, command: str) -> dict:
    1681:    """Run the host's deploy once from the main checkout and read its outcome
    1682:    (`deploy_outcome()`); a timeout or a command that can't start is `failed`."""
    1686:            errors="replace", timeout=DEPLOY_TIMEOUT, stdin=subprocess.DEVNULL,
    1690:        return {"state": "failed", "exit": None, "line": f"timed out after {DEPLOY_TIMEOUT}s"}
    1692:        return {"state": "failed", "exit": None, "line": f"didn't run: {e}"[:DEPLOY_LINE]}
    1693:    return deploy_outcome(ran.returncode, ran.stdout or "", ran.stderr or "")

### Call 4

Command:
    sed -n 1075,1130p scripts/closing.py; echo ----; sed -n 1640,1700p scripts/closing.py
Exit: 0
Output:
        """Run the host's deploy once from the main checkout and read its outcome
        (`deploy_outcome()`); a timeout or a command that can't start is `failed`."""
        try:
            ran = subprocess.run(
                sdlc._sh(command), cwd=main, capture_output=True, encoding="utf-8",
                errors="replace", timeout=DEPLOY_TIMEOUT, stdin=subprocess.DEVNULL,
                env=sdlc.host_env(),
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return {"state": "failed", "exit": None, "line": f"timed out after {DEPLOY_TIMEOUT}s"}
        except OSError as e:
            return {"state": "failed", "exit": None, "line": f"didn't run: {e}"[:DEPLOY_LINE]}
        return deploy_outcome(ran.returncode, ran.stdout or "", ran.stderr or "")


    def _step_cleanup(c: _Close) -> None:
        # Never a refusal, like the push: the change has landed and its worktree is gone, so a
        # rerun can't find it to run this twice. In `done` only once it exited 0.
        err = None
        try:

### Call 5

Command:
    grep -n "def deploy_line\|def deploys_of\|def deploy_record\|def _write_deploy_record\|DEPLOY_RECORD\|deploy_line(\|deploys_of(\|factory_records\.\(TRAIN\|train\)\|def git_common_dir\|train_run_held" scripts/sdlc.py | head -50
Exit: 0
Output:
    1227:def git_common_dir(root: Path) -> Path | None:
    4314:def train_run_held(home: Path) -> bool:
    4315:    """Whether another process holds the train's run lock now (`factory_records.TRAIN_RUN_LOCK`
    4320:    return common is not None and _ticket_alive(common / factory_records.TRAIN_RUN_LOCK)
    4333:            held.append(train_run_held(home))
    4352:    an `autopilot --run`'s for its whole life), tried as `train_run_held()` tries the train's."""
    4751:DEPLOY_RECORD = "sdlc-deploy.json"
    4754:def deploy_record(home: Path) -> dict[str, dict]:
    4759:        data = json.loads((where / DEPLOY_RECORD).read_text(encoding="utf-8")) if where else {}
    4767:def _write_deploy_record(home: Path, change: str, entry: dict | None) -> str | None:
    4778:    path = where / DEPLOY_RECORD
    4783:        tmp = path.with_name(f"{DEPLOY_RECORD}.{os.getpid()}.tmp")
    4791:def deploy_line(change: str, entry: dict) -> str:
    4810:def deploys_of(home: Path) -> list[dict]:
    4816:         "said": deploy_line(name, entry)}
    4823:    entry from `DEPLOY_RECORD`, under `_main_lock()` so it never races a close's write. It never
    7595:    no process holds the train's run lock, `train_run_held()`, 401). The one place the rules
    14107:                          "deploys": deploys_of(home)}))  # fmt: skip
    14110:    a["deploys"] = deploys_of(home)

### Call 6

Command:
    sed -n 4305,4330p scripts/sdlc.py; echo ----; sed -n 4745,4870p scripts/sdlc.py; echo ----; sed -n 14090,14160p scripts/sdlc.py
Exit: 75
Output:
    463-owed-deploy-steps-and-card: memory stayed short for 301.9s, so the command didn't run

### Call 7

Command:
    grep -n "TRAIN_RUN_LOCK\|TRAIN_STATE\|^def \|^import\|^from" scripts/factory_records.py | head -60; echo ----; grep -n "TRAIN_STATE\s*=\|def read_train\|def _deploy_stop" -A25 plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -120
Exit: 0
Output:
    plugins/factory/scripts/factory.py-12615-        data = json.loads(path.read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py-12616-    except (OSError, ValueError):
    plugins/factory/scripts/factory.py-12617-        return None
    plugins/factory/scripts/factory.py-12618-    ok = isinstance(data, dict) and isinstance(data.get("order"), list)
    plugins/factory/scripts/factory.py-12619-    return data if ok and isinstance(data.get("changes"), dict) else None
    plugins/factory/scripts/factory.py-12620-
    plugins/factory/scripts/factory.py-12621-
    plugins/factory/scripts/factory.py-12622-def _conflicted(root: Path) -> list[str]:
    plugins/factory/scripts/factory.py-12623-    """The files a rebase left unmerged in `root`, each as it is named (`-z`): never git's quoted
    plugins/factory/scripts/factory.py-12624-    form of a path holding non-ASCII characters, which no file is called (bug 2026-11-18-73), and
    plugins/factory/scripts/factory.py-12625-    never through `_git()`, whose strip would take a leading space. Empty when git fails."""
    plugins/factory/scripts/factory.py-12626-    try:
    plugins/factory/scripts/factory.py-12627-        done = subprocess.run(
    plugins/factory/scripts/factory.py-12628-            ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
    plugins/factory/scripts/factory.py-12629-            capture_output=True, encoding="utf-8", check=True, env=git_env(),
    plugins/factory/scripts/factory.py-12630-        )  # fmt: skip
    plugins/factory/scripts/factory.py-12631-    except (subprocess.CalledProcessError, FileNotFoundError):
    plugins/factory/scripts/factory.py-12632-        return []
    plugins/factory/scripts/factory.py-12633-    return [p for p in done.stdout.split("\0") if p]
    plugins/factory/scripts/factory.py-12634-

### Call 8

Command:
    grep -n '"order"' plugins/factory/scripts/landing.py | head -10; grep -n "def deploy_stop" -A30 plugins/factory/scripts/autopilot.py; sed -n 205,225p scripts/factory_records.py; sed -n 1,41p scripts/factory_records.py
Exit: 0
Output:
    subprocess and nothing done at load but defining names. It reads files on disk in a change folder.
    A record that must come from git history (close's measure step reads the branch, the
    retrospective a closed change's own commit) comes in through the caller's callables:
    `show(rel) -> str | None` reads `<folder>/<rel>`, and `listing(rel) -> str` lists every path under
    `<folder>/<rel>`, one a line, relative to the folder. The module never runs git.

    Two readers of the ledger sit side by side, as they were before they moved: `reading()`, what
    `status` and `needs_of()` read, and `card_reading()`, a board card's. Merging them would change a
    card's fields; that is for a change that means to. A third, `open_ledger()`, is ship's: the same
    rule over open lines, with each default's alternatives and line number, which ship shows, asks
    about and ticks (254). A fourth, `ledger_reasons()`, is core's own and no copy: the reason a
    question gives (442), read for the retrospective alone, which `factory.py` files and never reads.

    A rework run's spend is shared by what sent the build back (`rework_causes()`, 344), from the
    records alone: a `rework` run by its round's KEPT lines, counted by reviewer role; a later round's
    `decided` and `direct` runs wholly under `answer` and `direction`; a later round's `build`,
    `review` and `arbitrate` runs equally among the runs that sent the round before back. What the
    records can't say is `unattributed`, never dropped or folded into a cause, and every share is in
    whole units with leftovers by largest remainder, so a run's shares sum to it exactly.
    """

### Call 9

Command:
    wc -l tests/test_deploy.py; grep -n "^def test_\|^@pytest" tests/test_deploy.py; grep -n "deploy" tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py | head -60
Exit: 0
Output:
    tests/test_train.py:5358:        ({"state": "owed", "command": "./admin.sh 2"}, "its deploy is owed: ./admin.sh 2",
    tests/test_train.py:5360:        ({"state": "failed", "exit": 4, "line": "it broke"}, "its deploy failed (exit 4): it broke",
    tests/test_train.py:5361:         "fix its deploy and run it by hand"),
    tests/test_train.py:5364:def test_train_run_stops_after_a_close_whose_deploy_is_open(
    tests/test_train.py:5365:    tmp_path, capsys, monkeypatch, deploy, said, way
    tests/test_train.py:5367:    """448 R13: a `land --close` whose `deploy` is owed or failed stops the loop with the change
    tests/test_train.py:5369:    `sdlc.py deployed`, then the landing again; and the exit JSON lists each close's deploy."""
    tests/test_train.py:5370:    result = {"out": {"done": ["merge"], "deploy": deploy}}
    tests/test_train.py:5376:    assert way in stopped["way_on"] and "sdlc.py deployed 002" in stopped["way_on"], stopped
    tests/test_train.py:5378:    assert out["deploys"] == [{"change": "002-bb", **deploy}]
    tests/test_train.py:5382:def test_a_refused_push_and_an_owed_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:5384:    deploy = {"state": "owed", "command": "make deploy 002", "why": "the push was refused"}
    tests/test_train.py:5385:    result = {"out": {"done": ["merge"], "push_failed": "rejected", "deploy": deploy}}
    tests/test_train.py:5389:    assert "make deploy 002" in stopped["reason"], stopped
    tests/test_train.py:5390:    assert "rejected" in stopped["way_on"] and "sdlc.py deployed 002" in stopped["way_on"]
    tests/test_train.py:5394:def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:5395:    result = {"out": {"done": ["merge", "deploy"], "deploy": {"state": "done"}}}
    tests/test_train.py:5398:    assert out["deploys"] == [{"change": "002-bb", "state": "done"}]
    tests/test_autopilot.py:271:    monkeypatch.setattr(L, "base_deploy", lambda tree: "make deploy {id}")  # 448 R12
    tests/test_autopilot.py:312:    assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1

### Call 10

Command:
    sed -n 120,165p tests/test_status.py; echo ----; sed -n 4910,4945p tests/test_board.py; echo -----; sed -n 5560,5640p tests/test_board.py; grep -n "def _run_cards\|def _node\|shutil.which(\"node\")" tests/test_board.py | head
Exit: 0
Output:
                                               "said": "run ./admin.sh 290"})  # fmt: skip
        assert got["attrs"]["class"] == "card deploy needs-you", got["attrs"]


    @pytest.mark.portable
    def test_icons_are_built_never_parsed() -> None:
        """455 R14: one SVG builder makes every SVG node by name in the SVG namespace and sets each
        attribute alone; every icon comes through `icon()` with a label; no sink is used."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        _, script = _page_parts()
        builder = re.search(r"^function svgEl\(tag, attrs, \.\.\.children\) \{.*?^\}$", script,
                            re.S | re.M).group(0)  # fmt: skip
        assert "document.createElementNS(SVG_NS, tag)" in builder and "setAttribute" in builder
        assert script.count("createElementNS") == 1, "only the builder makes an SVG node"
        assert 'const SVG_NS = "http://www.w3.org/2000/svg";' in script
        outside = script.replace(builder, "")
        assert outside.count("svgEl(") == len(re.findall(r"\bsvgEl\(", outside)) and re.findall(
    2386:def _nodes(tree, tag: str | None = None) -> list[dict]:
    2405:    not shutil.which("node"), reason="needs node to run the page's script"
    5114:def _run_cards(call: str, given: object) -> object:

### Call 11

Command:
    sed -n 2330,2420p tests/test_board.py; echo ----; sed -n 5100,5140p tests/test_board.py; grep -n "_run_drawer\|def _run_\|openSeeds\|paintSeeds" tests/test_board.py | head -30
Exit: 0
Output:
        ])  # fmt: skip
        out = subprocess.run(
            ["node", "-e", program], input=json.dumps(given), capture_output=True,
            encoding="utf-8", check=True,
        )  # fmt: skip
        return json.loads(out.stdout)


    CARD = {
        "change": "008-reopen-drafts", "id": "008", "slug": "reopen-drafts",
        "title": "008 — Reopen drafts", "tier": 1, "stage": "build", "column": "building",
        "mode": "factory", "artifacts": ["intent.md"], "unfilled": [], "open_questions": 0,
        "undone": [], "checks": 0, "accept": None, "behind": None, "touched_ago": 60, "problems": [],
        "needs": [], "pending": [], "rounds": [], "assumed": [], "cost": None, "progress": None,
    822:def _run_at(
    2756:def _run_lock_path(root: Path) -> Path:
    4571:    assert re.search(r'\$\("seeds"\)\.addEventListener\("click", openSeeds\)', script)
    4572:    opener = re.search(r"function openSeeds\(\) \{(.*?)\n\}", script, re.S)
    4574:    assert "seedsView(" in opener.group(1) or "paintSeeds()" in opener.group(1)
    5114:def _run_cards(call: str, given: object) -> object:

### Call 12

Command:
    grep -n "^// ---- \|function deployCard\|function copyable\|function openSeeds\|function paintSeeds\|function seedsView\|function closeDrawer\|function openChange\|data-change\|dataset.change\|open.seeds\|d-files\|d-raw\|d-meta\|d-title\|d-needs\|d-doc\|let open\b\|let open =" scripts/board.html | head -80
Exit: 0
Output:
    1626:  $("d-needs").replaceChildren(
    1629:  $("d-files").replaceChildren(...fileList(c));
    1639:function openSeeds() {
    1644:  $("d-meta").replaceChildren();
    1645:  $("d-needs").replaceChildren();
    1646:  $("d-title").textContent = "The register";
    1648:  $("d-files").hidden = true;
    1649:  $("d-raw").hidden = true;
    1655:function paintSeeds() {
    1656:  $("d-doc").replaceChildren(h("div", { class: "seeds-view" }, seedsView(shown.register)));
    1659:function closeDrawer() {
    1661:  const back = open && (open.seeds ? $("seeds")
    1662:    : document.querySelector(`[data-change="${CSS.escape(open.change)}"]`));
    1677:  if (b && b.dataset.change) openDrawer(b.dataset.change);
    1693:$("d-files").addEventListener("click", (e) => {
    1694:  const fold = e.target.closest("[data-fold-files]");
    1699:    for (const b of $("d-files").querySelectorAll("[data-early]")) b.hidden = !opening;
    1707:$("d-doc").addEventListener("click", (e) => {
    1712:    const back = $("d-doc").querySelector(`[data-filter="${CSS.escape(seedFilter)}"]`);
    1734:$("d-raw").addEventListener("click", () => { raw = !raw; paint(); });

### Call 13

Command:
    grep -n "let shown\|shown = \|^\.card\b\|^\.card \|button\.card\|\.card\.deploy\|\.deploy\b\|^function h(" scripts/board.html | head -30; sed -n 1000,1012p scripts/board.html
Exit: 0
Output:
    256:.card-wrap:has(> .fold:not([hidden])) > .card { border-bottom-left-radius: 0; border-bottom-right-radius: 0; }
    266:.card-wrap:has(> .card.needs-you) .fold { border-left: 3px solid var(--stop); }
    426:.card.seed { cursor: default; border-style: dashed; }
    427:.card.seed:hover { border-color: var(--line); }
    499:function h(tag, attrs, ...children) {
    1313:let shown = null;
    1315:  shown = st;
        state ? h("div", { class: "state" }, state) : null,
        flags,
        needs.length ? h("div", { class: "needs" }, `needs you: ${needs.join(" · ")}`) : null,
        // A step its supervisor owes, with nothing running on it (435): the step and its command.
        c.stalled ? h("div", { class: "needs" }, `stalled at ${c.stalled.step} since ${c.stalled.since.slice(11, 16)} UTC: `,
          h("code", {}, c.stalled.command)) : null,
        h("div", { class: "foot" },
          h("div", { class: "next" }, "next: ", h("code", {}, c.next)),
          footEnd(c)));
      const button = h("button", { class: `card ${c.column}`, type: "button", "data-change": c.change },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, c.id),
          h("span", { class: `badge ${c.mode}` }, factory ? "factory" : "by hand"),

### Call 14

Command:
    sed -n 125,136p scripts/board.html; sed -n 495,527p scripts/board.html
Exit: 0
Output:
        if (c === null || c === undefined || c === false) continue;
        el.append(c instanceof Node ? c : document.createTextNode(String(c)));
      }
      return el;
    }

    // The one maker of SVG nodes (455 R14): each by name in the SVG namespace, each attribute set
    // alone. It parses no markup; its children are nodes it made.
    const SVG_NS = "http://www.w3.org/2000/svg";
    function svgEl(tag, attrs, ...children) {
      const el = document.createElementNS(SVG_NS, tag);
      for (const [k, v] of Object.entries(attrs || {})) {
        if (v === null || v === undefined || v === false) continue;
        el.setAttribute(k, String(v));
      }
      for (const c of children.flat()) {
        if (c) el.append(c);
      }
      return el;
    }

### Call 15

Command:
    sed -n 5340,5400p tests/test_train.py; grep -n "test_land_batch_reads_a_deploy_stop" -A30 tests/test_autopilot.py
Exit: 0
Output:
    3423-            "train": {"landed": [name], "stopped": stopped, "deploys": deploys}}  # fmt: skip
    3424-
    3425-    def step(main, argv, cwd):
    3426-        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}
    3427-
    3428-    monkeypatch.setattr(ap, "run_step", step)
    3429-    got = ap.land_batch(tmp_path, state, [name])
    3430-    assert got["landed"] == [name] and "./admin.sh 8" in got["deploy_stop"], got
    3431-    assert name in got["deploy_stop"]
    3432-    ap.apply_landing(tmp_path, state, got)
    3433-    assert state["deploy_stop"] == got["deploy_stop"]
    3434-    assert ap.end_reason(state).endswith(got["deploy_stop"]) and "deploy" in ap.end_reason(state)
    3435-    outs["train"] = {"landed": [name], "deploys": [{"change": name, "state": "done"}]}
    3436-    assert "deploy_stop" not in ap.land_batch(tmp_path, state, [name])
    3437-
    3438-
    3439-def test_a_deploy_stop_ends_the_run_and_begins_no_train_after(
    3440-    tmp_path, capsys, monkeypatch
    3441-) -> None:
    3442-    """448 R14: a landing whose train stopped on a deploy ends the run once the steps in flight

### Call 16

Command:
    grep -n "SDLC-OWED\|deploy\.command\|deploy\.state\|deploy\.line\|deploy\.exit" docs/REFERENCE.md plugins/factory/README.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md AGENTS.md docs/*.md skills/*/*.md plugins/factory/skills/*/*.md 2>/dev/null | sort -u
Exit: 0
Output:
    AGENTS.md:155:the push and before the cleanup, never retried: owed (`SDLC-OWED:`) or failed is a report key,
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried: done, owed (its
    docs/REFERENCE.md:161:- a last non-empty stdout line `SDLC-OWED: <command>`, whatever the exit, is `owed`: a step only a
    plugins/factory/README.md:197:  command. A deploy that is owed (its last line `SDLC-OWED: <command>`) or failed stops the train
    skills/close/SKILL.md:119:`deploy`, put `, then run its deploy <deploy.command> from the main checkout` after the push and
    skills/close/SKILL.md:180:`deploy` in `done` (`deploy.state` `done`), say the deploy ran and exited 0. With `deploy.state`
    skills/close/SKILL.md:181:`owed`, say the change has landed and a person's step is owed: show `deploy.command` for the human
    skills/close/SKILL.md:183:<NNN>` once it is done; no other change closes until then. With `deploy.state` `failed`, say the
    skills/close/SKILL.md:184:deploy failed (`deploy.exit`, `deploy.line`), the change has landed all the same and close never

### Call 17

Command:
    sed -n 150,180p docs/REFERENCE.md; echo ----; sed -n 192,202p plugins/factory/README.md; echo ----; sed -n 176,190p skills/close/SKILL.md; echo ----; grep -n "deploy" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    (the change brought the plugin's scripts, so its own code ran the steps after the merge). With
    `deploy` in `done` (`deploy.state` `done`), say the deploy ran and exited 0. With `deploy.state`
    `owed`, say the change has landed and a person's step is owed: show `deploy.command` for the human
    to run (and `deploy.why` when set: a refused push never ran the deploy), then `sdlc.py deployed
    <NNN>` once it is done; no other change closes until then. With `deploy.state` `failed`, say the
    deploy failed (`deploy.exit`, `deploy.line`), the change has landed all the same and close never
    runs it again: the human fixes and runs it, then `sdlc.py deployed <NNN>`. With
    `deploy_record_failed`, say the record couldn't be written, so the deploy didn't run. With
    `cleanup` in `done`, say close ran `cleanup.command` and it exited 0. With `cleanup_failed`, say
    why, that the change has landed all the same, and end with `! <cleanup.command>` for the human
    to run once the cause is fixed: close won't run it again, since the change is gone. With
    `cleanup.runs` false, as before: if `close_list` found something, end with
    ----
    109:`How to recover:` lines; the entry's `deploy` and `cleanup`, the base branch's deploy and, while
    152:the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
    153:(`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    170:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    325:deploy owed or failed (the change has landed, and `sdlc.py close` ran its deploy once and never
    327:failure's line, then `sdlc.py deployed <NNN>` for the person to run, then `/sdlc-factory:land`
    328:again; the JSON's `deploys` lists each close's deploy state), a

### Call 18

Command:
    sed -n 320,332p plugins/factory/skills/land/SKILL.md; grep -n "factory_records\|train run lock\|TRAIN_RUN_LOCK" AGENTS.md | head; grep -n "TRAIN_RUN_LOCK" tests/test_board.py tests/test_modules.py | head
Exit: 0
Output:
    `commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    deploy owed or failed (the change has landed, and `sdlc.py close` ran its deploy once and never
    runs it again: report the stop's `reason` and `way_on` as they are, the command to run or the
    failure's line, then `sdlc.py deployed <NNN>` for the person to run, then `/sdlc-factory:land`
    again; the JSON's `deploys` lists each close's deploy state), a
    command that refuses or an agent session that fails, a cancel, or the same step named twice with
    nothing changed.

    **When the harness says the loop has exited**, read its JSON: `landed`, `live`, `moves`,
    69:`upstream.py`, `metrics.py`, `indicators.py`, `factory_records.py` and the trackers are loaded by
    75:way to `factory.py`'s, as `factory.<name>`. `metrics.py`, `indicators.py` and `factory_records.py`
    77:`factory_records.py` through their binding, as `sdlc.factory_records`. `closing.py` and `landing.py`
    211:`scripts/factory_records.py`, as `status`, the hand gate and close do, its copies of `factory.py`'s
    351:dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in
    379:`scripts/factory_records.py` alone, under `factory.py`'s names, and no other core file names a
    408:lock (`TRAIN_RUN_LOCK` in the git common dir, passed to its children by `TRAIN_RUN_ENV`) that a
    496:backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a
    tests/test_board.py:2758:        factory.landing.TRAIN_RUN_LOCK
    tests/test_board.py:2787:    assert sdlc.factory_records.TRAIN_RUN_LOCK == factory.landing.TRAIN_RUN_LOCK
    tests/test_modules.py:156:    "TRAIN_RUN_LOCK",

### Call 19

Command:
    sed -n 140,175p tests/test_modules.py; sed -n 2740,2800p tests/test_board.py; grep -n "and reads the\s*$\|train's run lock, for the board" AGENTS.md
Exit: 0
Output:
    @pytest.mark.portable
    def test_the_run_lock_name_is_a_pinned_copy() -> None:
        """167 R12: core's copy of the run lock's name, which the board and `status` try (401), is
        `landing.py`'s."""
        assert sdlc.factory_records.TRAIN_RUN_LOCK == factory.landing.TRAIN_RUN_LOCK


    @pytest.mark.portable
    def test_a_held_run_lock_marks_a_train_card_unattended(repo) -> None:
        """167 R7: with the run lock held by another descriptor, a train card that isn't stopped reads
        `unattended`; an ejected train card and a landing outside a train never do."""
        _in_train(repo, "stack", 1, "030-draft-land")
        _in_train(repo, "eject", 2, "031-draft-eject", after="gate")
        _landing_at(repo, "gate", name="032-draft-plain")
        fd = _hold_run_lock(repo)
        try:
            cards = _cards(repo)
        finally:
    365:the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git

### Call 20

Command:
    grep -n "^def test_\|^[A-Z_]* = \[\|^[A-Z_]* = (\|^[A-Z_]* = {" tests/test_modules.py | head -40; grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py | head -60
Exit: 0
Output:
    1889-    """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
    1890-    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    1891-    records = _load("factory_records_park_pins", RECORDS_PY)
    1892-    factory = _load("factory_park_pins_theirs", FACTORY_PY)
    1893-    shared = {
    1894-        name
    1895-        for name in set(vars(records)) & set(vars(factory))
    1896-        if not name.startswith("__") and _comparable(getattr(records, name))
    1897-    }
    1898-    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
    1899-            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    1900-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1901-
    1902-
    1903-def test_the_hold_records_names_stay_pinned() -> None:
    1904-    """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
    1905-    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    1906-    records = _load("factory_records_hold_pins", RECORDS_PY)
    1907-    factory = _load("factory_hold_pins_theirs", FACTORY_PY)
    1908-    shared = {

### Call 21

Command:
    grep -n '"deploys"\]\|\["deploys"\]\|a\.get("deploys")\|for d in .*deploys' scripts/sdlc.py scripts/board.py | head
Exit: 0
Output:
    scripts/sdlc.py:14028:    deploys = a.get("deploys") or []
    scripts/sdlc.py:14032:    for d in deploys:
    scripts/sdlc.py:14110:    a["deploys"] = deploys_of(home)

### Call 22

Command:
    sed -n 14020,14040p scripts/sdlc.py; grep -n "deploys_of\|deploy" scripts/board.py | head
Exit: 0
Output:
        # Last, so the answer to "what needs me?" is the line the eye ends on: the board's last state.
        recs, closing = states["needs-you"]
        # A landed change's open deploy (448 R11) is the person's too: no change, just its line.
        deploys = a.get("deploys") or []
        print(f"\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")
        if not recs and not closing and not deploys:
            print("    nothing")
        for d in deploys:
            print(f"  ⧗ {d['said']}")
        indent = " " * 30
        for rec in recs + closing:
            lines = _change_lines(rec, a) if rec in recs else [_close_line(rec, a)]
            for line in lines:
                print(line)
            needs = ", ".join(rec.get("needs") or []) or f"stage {rec.get('stage') or '?'}"
            step = decide_step(rec)
    44:`deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448):
    45:the deploy record read, never written, each a card the page puts under Needs you, never a change.
    179:        # Each landed change's open deploy (448 R11), as `status` lists them: a card under Needs
    181:        "deploys": sdlc.deploys_of(home),

### Call 23

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "every_shape or tail or hung or cannot_start" -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED: ./a\r\nSDLC-OWED: ./b\r\n--want3]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[77-SDLC-OWED: ./a\n\n  \nSDLC-OWED: ./b\n\n--want4]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED: ./a\nran\nSDLC-OWED: ./b\n--want5]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED:   \n--want8]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED: ./a\nSDLC-OWED:\n--want9]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[5-SDLC-OWED:\nSDLC-OWED: ./b\n--want10]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[2-out\n-first\nlast \n\n-want11]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[2-out only\n--want12]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[1---want13]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[1--xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
    FAILED tests/test_deploy.py::test_the_tail_is_kept_and_bounded[0] - KeyError:...
    FAILED tests/test_deploy.py::test_the_tail_is_kept_and_bounded[3] - KeyError:...
    FAILED tests/test_deploy.py::test_a_hung_deploy_times_out_and_the_close_stands
    FAILED tests/test_deploy.py::test_a_deploy_that_cannot_start_keeps_an_empty_tail
    17 failed, 2 passed, 14 deselected in 2.50s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "every_shape or tail or hung or cannot_start" -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed, 14 deselected in 1.75s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "keeps_its_command or never_runs_twice or refused_push" -p no:randomly 2>&1 | grep -E "passed|failed|Error" | tail -5
Exit: 0
Output:
            `push_failed`, with no exit or tail: it never ran."""
            assert code == 0 and "push_failed" in out, out
    <path-to-clone>/.claude/worktrees/463-owed-deploy-steps-and-card/tests/test_deploy.py:303: AssertionError
    FAILED tests/test_deploy.py::test_a_failed_deploy_never_runs_twice - assert {...
    3 failed, 30 deselected in 3.37s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "refused_push" -p no:randomly 2>&1 | grep -E "^E " | head -20
Exit: 0
Output:
    E       assert {'state': 'ow... was refused'} == {'state': 'ow...refused', ...}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Right contains 2 more items:
    E         {'deploy_command': 'sh '
    E                            '"<tmp>/pytest-of-<user>/pytest-2551/test_a_refused_push_never_runs0/deploy.sh" '
    E                            '001',
    E          'steps': ['sh '...
    E
    E         ...Full output truncated (3 lines hidden), use '-vv' to show

### Call 27

Command:
    uv run --group dev pytest -q tests/test_deploy.py -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    .................................                                        [100%]
    33 passed in 10.39s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_board.py -k "train_state_name or train_order_reads" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_board.py::test_train_order_reads_as_read_train[] - Attribut...
    FAILED tests/test_board.py::test_train_order_reads_as_read_train[not json] - ...
    10 failed, 576 deselected in 1.57s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_board.py -k "train_state_name or train_order_reads" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 576 deselected in 0.15s

### Call 30

Command:
    sed -n 1,60p tests/test_status.py | grep -n "def _repo\|def _common\|def _status\|^import\|^from" ; grep -n "def _common" -A8 tests/test_status.py
Exit: 0
Output:
    6:from __future__ import annotations
    8:import importlib.util
    9:import json
    10:import subprocess
    11:import sys
    12:from pathlib import Path
    56:def _repo(tmp_path: Path) -> Path:
    83:def _common(root: Path) -> dict[str, bytes]:
    84-    common = root / ".git"
    85-    return {p.name: p.read_bytes() for p in common.iterdir() if p.name.startswith("sdlc")}
    86-
    87-
    88-def _status(root: Path, capsys, monkeypatch, *flags: str) -> str:
    89-    monkeypatch.chdir(root)
    90-    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status", *flags])
    91-    capsys.readouterr()

### Call 31

Command:
    uv run --group dev pytest -q tests/test_status.py tests/test_deploy.py -k "open_deploy or train_holds or said_in_order or what_it_said or from_before" -p no:randomly 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_status.py::test_status_shows_each_open_deploy_under_needs_you
    FAILED tests/test_status.py::test_status_names_the_landing_when_a_train_holds_the_deploy
    FAILED tests/test_deploy.py::test_several_owed_steps_are_said_in_order - asse...
    FAILED tests/test_deploy.py::test_a_deploy_record_from_before_still_reads - A...
    4 failed, 1 passed, 35 deselected in 0.54s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_status.py tests/test_deploy.py -p no:randomly 2>&1 | tail -6
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed in 12.11s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "every_owed_step or land_batch_reads_a_deploy_stop" -p no:randomly 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_train_stop_names_every_owed_step_in_order
    FAILED tests/test_autopilot.py::test_land_batch_reads_a_deploy_stop - assert ...
    2 failed, 418 deselected in 1.04s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "deploy" -p no:randomly 2>&1 | tail -4
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 413 deselected in 0.75s

### Call 35

Command:
    grep -n "open\.\|open &&\|!open" scripts/board.html | grep -v "^.*//" | head -30; grep -n '"deploy \|deploy owed\|deploy failed\|`deploy ' tests/test_board.py | head
Exit: 0
Output:
    1372:  if (open && open.seeds) paintSeeds();
    1419:  if (heldFold && !open) {
    1423:  if (held && !open) {
    1427:  if (heldToggle && !open) {
    1525:    ? h("div", { class: "md" }, renderMarkdown(doc.text, { base: doc.path, files: open ? open.files : [] }))
    1661:  const back = open && (open.seeds ? $("seeds")
    1662:    : document.querySelector(`[data-change="${CSS.escape(open.change)}"]`));
    1699:    for (const b of $("d-files").querySelectorAll("[data-early]")) b.hidden = !opening;
    1703:  if (b && open) show(open.change, b.dataset.path);
    1732:  if (open) { show(open.change, a.dataset.path); $("d-pane").focus(); }
    1749:  if (!open) return;

### Call 36

Command:
    uv run --group dev pytest -q tests/test_board.py -k "deploy" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_an_owed_deploy_stripes_as_needs_you[owed-deploy \xb7 your steps]
    FAILED tests/test_board.py::test_an_owed_deploy_stripes_as_needs_you[failed-deploy \xb7 failed]
    FAILED tests/test_board.py::test_an_owed_deploy_stripes_as_needs_you[pending-deploy \xb7 pending]
    FAILED tests/test_board.py::test_a_failed_deploy_card_names_the_owed_marker
    FAILED tests/test_board.py::test_a_deploy_card_opens_a_drawer_on_its_steps - ...
    FAILED tests/test_board.py::test_the_deploy_drawer_is_built_by_h - AssertionE...
    6 failed, 1 passed, 584 deselected in 2.05s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_board.py -k "deploy" -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E       TypeError: 'NoneType' object is not subscriptable
    E           AssertionError: openDeploy
    E           assert None
    2 failed, 5 passed, 584 deselected in 0.99s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_board.py -k "opens_a_drawer" -p no:randomly 2>&1 | grep -B5 "TypeError" | head -20
Exit: 0
Output:
                return tree
            if isinstance(tree, list):
                return "".join(_text(n) for n in tree)
    >       return _text(tree["kids"])
                         ^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_board.py:2401: TypeError

### Call 39

Command:
    sed -n 1360,1372p scripts/board.html; grep -n "seeds-view\|^\.flag\|\.next\.cmd\|^pre\b\|\.doc pre" scripts/board.html | head
Exit: 0
Output:
    let lastQueue = "";
    let lastInstructions = "";
    let changes = [];
    let shown = null;
    function render(st) {
      shown = st;
      $("repo").textContent = st.repo;
      document.title = `${st.repo} · board`;
      // The collapse switch is this repo's, read once its id is known.
      if (collapseKey === null) {
        collapseKey = `${COLLAPSE_KEY}${st.repo_id || ""}`;
        collapsedAll = stored(collapseKey) === "1";
    218:.flag { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    351:.doc pre { margin: 0; white-space: pre-wrap; overflow-wrap: anywhere; font: 12.5px/1.5 ui-monospace, Menlo, monospace; }
    429:.seeds-view { max-width: 72ch; overflow-wrap: anywhere; }
    430:.seeds-view h4 { margin: 1.2em 0 .4em; font-size: 14px; display: flex; align-items: baseline; }
    431:.seeds-view h4 .n { margin-left: auto; color: var(--muted); font-weight: 400; font-size: 12px; }
    432:.seeds-view h5 { margin: .8em 0 .3em; font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: .04em; }
    433:.seeds-view ul { list-style: none; margin: 0; padding: 0; }
    1714:  $("d-doc").replaceChildren(h("div", { class: "seeds-view" }, seedsView(shown.register)));

### Call 40

Command:
    uv run --group dev pytest -q tests/test_board.py -p no:randomly -n 4 2>&1 | tail -6
Exit: 0
Output:
    s.s..................................................................... [ 60%]
    ........................................................................ [ 73%]
    ........................................................................ [ 85%]
    ........................................................................ [ 97%]
    ...............                                                          [100%]
    523 passed, 68 skipped in 31.01s

### Call 41

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest -q tests/test_board.py -k "deploy" -p no:randomly -rs 2>&1 | tail -4
Exit: 0
Output:
    SDLC_CPUS=1
    .......                                                                  [100%]
    7 passed, 584 deselected in 1.02s

### Call 42

Command:
    ! uv run --quiet --script scripts/sdlc.py accept 463 2>&1 | tail -20
Exit: 1
Output:
          "command": "grep -q 'deploy.steps' skills/close/SKILL.md && grep -q 'deploy.tail' skills/close/SKILL.md && grep -q 'deploy.steps' plugins/factory/skills/land/SKILL.md",
          "exit": 1,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs state the several-steps form",
          "command": "tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'each line one step' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'One such line is one step' && grep -qF 'deploy_command' docs/REFERENCE.md && tr -s '[:space
          "exit": 1,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "problems": []
    }

### Call 43

Command:
    grep -n "train's run lock, for the board and \`status\` (\`train_run_held()\`)" AGENTS.md; sed -n 363,367p AGENTS.md
Exit: 0
Output:
    365:the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git
    gate's own, and, at ship's yes alone, ticks a run's open
    defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
    the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git
    common dir (`TRAIN_LOG`), for
    close's split of `ready_wait` by cause (`_ready_split()`, 308), the supervisor ledger in the git

### Call 44

Command:
    uv run --quiet --script scripts/sdlc.py accept 463
Exit: 0
Output:
          "command": "grep -q 'deploy.steps' skills/close/SKILL.md && grep -q 'deploy.tail' skills/close/SKILL.md && grep -q 'deploy.steps' plugins/factory/skills/land/SKILL.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs state the several-steps form",
          "command": "tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'each line one step' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'One such line is one step' && grep -qF 'deploy_command' docs/REFERENCE.md && tr -s '[:space
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 45

Command:
    uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py && uv run --group dev ruff format --check scripts/closing.py scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py
Exit: 1
Output:
    401 |     only when a train names the change."""
    402 |     entry = {"state": "owed", "steps": ["./a 9", "./b"], "command": "./a 9", "why": "x"}
    403 |     said = "009-other's deploy is owed (x): your steps, in order: 1. ./a 9; 2. ./b; then sdlc.py deployed 009"
        |                                                                                                     ^^^^^^^^^^
    404 |     assert sdlc.deploy_line("009-other", entry) == said
    405 |     assert sdlc.deploy_line("009-other", entry, train=True) == said + ", then /sdlc-factory:land"
        |

    E501 Line too long (103 > 100)
       --> tests/test_status.py:189:101
        |
    187 |     state.write_text(json.dumps({"order": ["292-open-four"], "changes": {}}), encoding="utf-8")
    188 |     before = _common(root)
    189 |     got = {d["change"]: d for d in json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"]}
        |                                                                                                     ^^^
    190 |     assert got["292-open-four"]["train"] is True and got["290-open-two"]["train"] is False
    191 |     assert got["292-open-four"]["said"].endswith(", then /sdlc-factory:land")
        |

    Found 5 errors.

### Call 46

Command:
    uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py && uv run --group dev ruff format --check scripts/closing.py scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    All checks passed!
    10 files already formatted

### Call 47

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 463
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/463-owed-deploy-steps-and-card/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 48

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py tests/test_board.py -k "deploy or train_order or train_state_name or train_holds"
Exit: 0
Output:
    .......................................................                  [100%]
    55 passed, 576 deselected in 15.14s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "deploy"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 413 deselected in 0.74s

### Call 50

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_deploy.py
     M tests/test_status.py
     M tests/test_train.py
    ?? .sdlc/work/463-owed-deploy-steps-and-card/
    a967ec6e File 2026-12-19-20

