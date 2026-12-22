# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9cdf355b-5cda-43ec-8a47-2036b4ebc818
Task: build

### Call 1

Command:
    cd .sdlc/work/525-deploy-drawer-opens && ls -R . && cat intent.md spec.md plan.md; cat notes.md decisions.md 2>/dev/null; git log --oneline -3; git status --short
Exit: 75
Output:
    525-deploy-drawer-opens: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 2

Command:
    grep -n -i "deploy" scripts/board.py | head -120; ls scripts tests | head -120; grep -n -i "drawer" -r scripts tests docs README.md | head -100
Exit: 0
Output:
    tests/test_board_browser.py:665:def test_the_row_opens_the_drawer_at_yours(board_url, chromium) -> None:
    tests/test_board_browser.py:666:    """457 R11: a click on a card's row opens its drawer with focus in the Yours section, which
    tests/test_board_browser.py:698:    `Copied`, its label, title and the drawer's live region alike."""
    tests/test_board_browser.py:721:def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
    tests/test_board_browser.py:722:    """450 R11, 457 R13: a change's drawer heads with its number and its mode and column as
    tests/test_board.py:451:    """120 (2026-11-17-82): the record's body holds the longer sentence, for the drawer, and the
    tests/test_board.py:1469:def test_the_open_drawer_keeps_tab_inside_it() -> None:
    tests/test_board.py:1470:    """099 (2026-11-17-25): the scrolling pane is a stop of the drawer's focus trap, not a way out.
    tests/test_board.py:1471:    The trap runs under node in `test_tab_cycles_the_open_drawer_and_escape_closes_it`, and in a
    tests/test_board.py:1478:def test_tab_cycles_the_open_drawer_and_escape_closes_it() -> None:
    tests/test_board.py:1479:    """099 (2026-11-17-25): the drawer is aria-modal, so Tab past its last focusable node goes to
    tests/test_board.py:1481:    pulled back in, and Escape closes it and returns focus to its card. With the drawer closed,
    tests/test_board.py:1503:      return [closed, open_, $("drawer").hidden, $("scrim").hidden, back];
    tests/test_board.py:2496:    rebuild, a fold the person opened still open (260), unless the drawer is open, which keeps its
    tests/test_board.py:2520:      openDrawer("008-change");
    tests/test_board.py:2530:    assert kept == [True] * 4, "an open drawer keeps its focus"
    tests/test_board.py:2535:    """R15: the page's live regions are the status line and, 455 R27, the drawer's, which says a
    tests/test_board.py:2552:    node alone. The drawer's region stays silent but for a copy's result (455 R27)."""
    tests/test_board.py:2570:      openDrawer("008-change");
    tests/test_board.py:2638:# ---------------------------------------------------------------- the drawer's markdown (124)

### Call 3

Command:
    cat .sdlc/work/525-deploy-drawer-opens/*.md; ls -R .sdlc/work/525-deploy-drawer-opens; git status --short; git log --oneline -3
Exit: 0
Output:
    ## Approach

    Point `paintDeploy()`'s write at the element the markup has (`d-yours`, or the head, as the
    test's `.d-head` assertion and 501 settle), and remove the `xfail` mark from
    `test_the_deploy_drawer_is_built_by_h`, so the test fails on any throw again. If it is cheap, add a
    test that every id the page's script looks up with `$("…")` exists in the markup.

    Nits taken in: 2026-12-22-11.
    intent.md
    runs

    .sdlc/work/525-deploy-drawer-opens/runs:
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    ?? .sdlc/work/525-deploy-drawer-opens/
    217e4355 File 2026-12-22-12
    0557a75b Close 522-handover-is-a-close-key
    0ed6a1c2 A change that sets `land_deploy_handover` is a `commands` signal at its landing

### Call 4

Command:
    sed -n 1180,1300p scripts/board.html; echo -------; sed -n 1780,2060p scripts/board.html; echo; grep -n -i "deploy" scripts/board.html tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
      ].filter(Boolean);
    }

    // How a stopped deploy ended, from its own fields, as `sdlc.py`'s `deploy_ended()` says it; a
    // waiting one was handed to the person by its exit (516 R8).
    function deployEnded(d) {
      if (d.state === "waiting") return `handed to you (exited ${d.exit})`;
      if (d.exit !== null && d.exit !== undefined) return `exited ${d.exit}`;
      if (d.why) return d.started ? d.why : `never ran: ${d.why}`;
      return String(d.line || "").startsWith("timed out") ? "timed out" : "no exit";
    }

    // What a deploy said, under its stream's label: its kept lines as text, never parsed.
    function tailBlock(label, lines) {
      return [h("h5", {}, label), lines.length ? h("pre", { class: "deploy-tail" }, lines.join("\n"))
        : h("p", { class: "empty" }, "nothing")];
    }

    ...
    </persisted-output>

### Call 5

Command:
    sed -n 335,440p scripts/board.html; sed -n 510,560p scripts/board.html; sed -n 1872,1945p scripts/board.html
Exit: 0
Output:
      asking++;
      $("drawer").classList.remove("left");
      $("d-links").replaceChildren("");
      $("d-files").hidden = true;
      $("d-raw").hidden = true;
      paintDeploy();
      $("scrim").hidden = $("drawer").hidden = false;
      $("d-close").focus();
    }

    function paintDeploy() {
      const d = (shown.deploys || []).find((x) => x.change === open.deploy);
      $("d-title").textContent = `Deploy of ${open.deploy}`;
      $("d-meta").replaceChildren(...(d ? deployMeta(d) : []));
      $("d-needs").replaceChildren(d ? h("div", {}, d.said) : "");
      $("d-doc").replaceChildren(h("div", { class: "deploy-view" }, d ? deployView(d)
        : h("p", { class: "empty" }, `No open deploy for ${open.deploy} now.`)));
    }

    function closeDrawer() {

### Call 6

Command:
    sed -n 1222,1262p scripts/board.html; sed -n 1625,1645p scripts/board.html; grep -n 'd-needs\|d-yours\|d-head' -r scripts tests docs plugins README.md; grep -n 'test_the_deploy_drawer_is_built_by_h' -r . --include=*.py --include=*.md
Exit: 0
Output:
    tests/test_board_browser.py:183:    cut = page.locator("#d-yours code[title]").first
    tests/test_board_browser.py:265:    cut = page.locator("#d-yours code[title]").first
    tests/test_board_browser.py:674:    held = "() => document.activeElement.closest('#d-yours') !== null"
    tests/test_board_browser.py:676:    yours = page.locator("#d-yours section.yours-section")
    tests/test_board_browser.py:681:        "() => [...document.getElementById('d-yours').children].map((n) => n.className)"
    tests/test_board_browser.py:689:    assert page.locator("#d-yours section.yours-section").count() == 0, "no row, no section"
    tests/test_board_browser.py:692:    assert page.evaluate("() => document.getElementById('d-yours').children.length") == 0
    tests/test_board_browser.py:708:    button = page.locator("#d-yours button.copy")
    tests/test_board_browser.py:712:        "() => document.querySelector('#d-yours .copy').getAttribute('aria-label') !== "
    tests/test_board_browser.py:735:    head = page.locator(".d-head").inner_text()
    tests/test_board.py:2420:                 ".foot .next", ".d-needs"):  # fmt: skip
    tests/test_board.py:2572:        $("d-yours").querySelector("[data-copy]").click();
    tests/test_board.py:2981:    title = px(".d-head h3")
    tests/test_board.py:6773:    reason="paintDeploy() writes to #d-needs, which the page no longer has, and throws",
    tests/test_board.py:6785:        head: $("drawer").querySelector(".d-head").textContent, doc: copyOf($("d-doc")),
    tests/test_board.py:6775:def test_the_deploy_drawer_is_built_by_h() -> None:
    .sdlc/work/525-deploy-drawer-opens/intent.md:34:`test_the_deploy_drawer_is_built_by_h` in `tests/test_board.py`, landed marked
    .sdlc/work/525-deploy-drawer-opens/intent.md:41:  repaints it, as 463 R13 and 501 say: `test_the_deploy_drawer_is_built_by_h` passes with no
    .sdlc/work/525-deploy-drawer-opens/intent.md:79:`test_the_deploy_drawer_is_built_by_h`, so the test fails on any throw again. If it is cheap, add a
    .sdlc/work/inbox.md:46:pre-existing: scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked

### Call 7

Command:
    n=$(grep -n 'def test_the_deploy_drawer_is_built_by_h' tests/test_board.py | cut -d: -f1); sed -n "$((n-12)),$((n+75))p" tests/test_board.py; grep -n '^def \(_node\|node\|_page\|_script\|_run\)\|^PAGE\|^HTML\|board.html\|xfail\|getElementById\|const \$ ' tests/test_board.py scripts/board.html
Exit: 0
Output:
    tests/test_board.py:2538:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:2760:  getElementById(id) { return this.all().find((n) => n.id === id) ?? null; }
    tests/test_board.py:2831:def _run_page(drive: str, given: object = None) -> object:
    tests/test_board.py:2836:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:2860:def _nodes(tree, tag: str | None = None) -> list[dict]:
    tests/test_board.py:3014:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:3292:def _run_lock_path(root: Path) -> Path:
    tests/test_board.py:3850:    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:4937:    html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:5230:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:5883:def _run_cards(call: str, given: object) -> object:
    tests/test_board.py:6064:    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:6104:    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:6163:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:6194:    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:6291:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:6770:@pytest.mark.xfail(
    tests/test_board.py:6824:    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    tests/test_board.py:7665:    css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    scripts/board.html:533:const $ = (id) => document.getElementById(id);

### Call 8

Command:
    git log --oneline -6 -- scripts/board.html; git log -S'd-needs' --oneline -- scripts/board.html; grep -oE '\$\([^")][^)]*\)' scripts/board.html | sort | uniq -c; grep -oE '\$\("[^"]+"\)' scripts/board.html | sort -u; grep -oE '\bid="[^"]+"' scripts/board.html | sort
Exit: 0
Output:
    id="d-links"
    id="d-live"
    id="d-meta"
    id="d-pane"
    id="d-raw"
    id="d-row"
    id="d-title"
    id="d-yours"
    id="dot"
    id="drawer"
    id="gate-queue"
    id="instructions"
    id="polled"
    id="repo"
    id="scrim"
    id="seeds"
    id="states"
    id="status"
    id="theme"
    id="totals"

### Call 9

Command:
    sed -n 1945,1975p scripts/board.html; sed -n 1400,1425p tests/test_board.py; sed -n 2405,2430p tests/test_board.py; sed -n 2825,2860p tests/test_board.py; sed -n 6700,6712p tests/test_board.py; grep -n '^def _state\|^def _change\|^def _card\|openDrawer("008' tests/test_board.py; sed -n 2490,2532p tests/test_board.py; git log --all --oneline -S'463 R13' -- scripts/board.html | tail -2; git log -S'openDeploy' --oneline -- scripts/board.html
Exit: 0
Output:
            moved();
            const at = document.activeElement;
            return [was.isConnected, at !== was && at.matches(selector),
                    $("board").querySelector("details.fold").open];
          });
          openDrawer("008-change");
          const kept = input.held.map((selector) => {
            $("board").querySelector(selector).focus();
            moved();
            return document.activeElement === document.body;
          });
          return [back, kept];
        """
        back, kept = _run_page(drive, {"st": st, "held": held})
        assert back == [[False, True, True]] * 4, dict(zip(held, back, strict=True))
        assert kept == [True] * 4, "an open drawer keeps its focus"


    c20ca07b3 An owed deploy lists the person's steps, and its card opens on them
    c20ca07b3 An owed deploy lists the person's steps, and its card opens on them

### Call 10

Command:
    c=$(git log --format=%h --diff-filter=A -- '.sdlc/work/463-*/spec.md' | tail -1); git log --format='%h %s' -- '.sdlc/work/463-*/spec.md' '.sdlc/work/501-*/spec.md' '.sdlc/work/501-*/intent.md' | head; [ -n "$c" ] && git show $c -- '.sdlc/work/463-*/spec.md' | grep -n -A14 'R13'; grep -n -i 'deploy.*drawer\|deploy.*card' -r docs README.md plugins/factory/README.md | head; ls .sdlc/templates templates 2>/dev/null
Exit: 1
Output:
    143-+- **Merging stderr into stdout** to keep one interleaved tail. A stderr line written after the markers would then hide them, and `failed`'s "stderr's last line, else stdout's" would change meaning. Two labelled tails cost nothing.
    144-+- **Keeping the whole output, or a log file a change.** An unbounded entry in the git common dir, or a second file that `deployed` would also have to clear. Twenty lines a stream are enough to see what happened; the host keeps its own
    145-+- **Ticking steps done in the drawer.** The board writes nothing, and that is its contract. A `deployed --step` command would be a feature the intent didn't ask for. `deployed` clears the whole deploy, as today.
    146-+- **Close recording "in a train" on the entry** (a flag or an environment variable from `land --close`). The flag would go stale when the person stops the train, and it would offer `/sdlc-factory:land` with nothing to land. Reading the
    147-+- **The subtraction: replacing `command` with `steps` outright.** That would break the records already written and every reader at once (close's skill, autopilot, the land skill). Keeping `command` as the first step costs one key and k
    docs/REFERENCE.md:211:card in Landing (`deploy · deploying`), and every other is a card in the attention band (`deploy ·
    docs/REFERENCE.md:212:stopped`, or `deploy · waiting on you`), whose drawer shows the command, how it ended (`exited
    docs/REFERENCE.md:1141:Stalled 1`, holding the deploys waiting on the person, then Needs you cards, then Stalled cards, and only that heading,
    templates:
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 11

Command:
    cat > /tmp/e525.py <<'E'
    from pathlib import Path
    p=Path("tests/test_board.py"); s=p.read_text(encoding="utf-8")
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''@needs_node
    @pytest.mark.xfail(
        raises=RuntimeError,
        strict=True,
        reason="paintDeploy() writes to #d-needs, which the page no longer has, and throws",
    )
    def test_the_deploy_drawer_is_built_by_h''','''@pytest.mark.portable
    def test_every_id_the_script_looks_up_is_in_the_markup() -> None:
        """525: each `$("<id>")` in the page's script names an id its markup has, so a renamed id fails
        here even where no test drives the line that looks it up."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        _, script = _page_parts()
        ids = set(re.findall(r'\\sid="([^"]+)"', page[page.index("<body>") : page.index("<script>")]))
        looked_up = set(re.findall(r'(?<![\\w$])\\$\\("([^"]+)"\\)', script))
        assert "d-yours" in looked_up, "the pattern reads the page's lookups"
        assert looked_up <= ids, f"no such id: {sorted(looked_up - ids)}"


    @needs_node
    def test_the_deploy_drawer_is_built_by_h''')
    r('''

    @needs_node
    def test_closing_a_deploys_drawer_returns_to_its_card() -> None:
        """463 R13: closing a deploy's drawer returns focus to the deploy's card. The drawer is set
        open here, not clicked open, while the test above can't pass."""
        drive = """
          render(input);
          $("scrim").hidden = $("drawer").hidden = false;
          open = { deploy: "291-open-three", change: null, files: [] };
          $("d-close").focus();
    ''','''

    @needs_node
    def test_a_deploys_drawer_keeps_nothing_of_the_change_before_it() -> None:
        """525: a deploy's drawer opened after a change's shows none of that change's row."""
        drive = """
          render(input);
          openDrawer("008-change");
          const before = $("d-row").textContent;
          press("Escape");
          $("board").querySelector("[data-deploy]").click();
          return [before, $("d-row").textContent];
        """
        before, after = _run_page(drive, _state(_card("008", "building"), deploys=[DEPLOYS["stopped"]]))
        assert before and after == "", (before, after)


    @needs_node
    def test_closing_a_deploys_drawer_returns_to_its_card() -> None:
        """463 R13: closing a deploy's drawer returns focus to the deploy's card."""
        drive = """
          render(input);
          $("board").querySelector('[data-deploy="291-open-three"]').click();
    ''')
    p.write_text(s,encoding="utf-8",newline="\n")
    E
    python3 /tmp/e525.py && uv run --group dev pytest -q tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer" 2>&1 | grep -v '^    ' | tail -60
Exit: 75
Output:
    525-deploy-drawer-opens: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 12

Command:
    git status --short; ls -la /tmp/e525.py; tail -3 .sdlc/work/525-deploy-drawer-opens/runs/machine-waits.jsonl; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    ?? .sdlc/work/525-deploy-drawer-opens/
    ls: /tmp/e525.py: No such file or directory
    {"step": "command", "kind": "agent", "since": "2026-12-22T06:11:16Z", "until": "2026-12-22T06:12:21Z", "pool": 65.4, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-22T06:12:46Z", "until": "2026-12-22T06:17:49Z", "pool": 302.6, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-22T06:17:52Z", "until": "2026-12-22T06:20:13Z", "pool": 141.2, "memory": 0.0, "took": true}
    cpus=1

### Call 13

Command:
    uv run --group dev pytest -q --tb=short tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
Exit: 1
Output:
    E
    E   TypeError: Cannot read properties of null (reading 'replaceChildren')
    E       at paintDeploy ([stdin]:1576:15)
    E       at openDeploy ([stdin]:1567:3)
    E       at [stdin]:1607:35
    E       at El.fire ([stdin]:104:78)
    E       at El.click ([stdin]:107:25)
    E       at [stdin]:1689:66
    E       at [stdin]:1693:3
    E       at Script.runInThisContext (node:vm:122:12)
    E       at Object.runInThisContext (node:vm:300:38)
    E       at node:internal/process/execution:83:21
    E
    E   Node.js v20.0.0
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_every_id_the_script_looks_up_is_in_the_markup
    FAILED tests/test_board.py::test_the_deploy_drawer_is_built_by_h - RuntimeErr...
    FAILED tests/test_board.py::test_a_deploys_drawer_keeps_nothing_of_the_change_before_it
    FAILED tests/test_board.py::test_closing_a_deploys_drawer_returns_to_its_card
    4 failed, 710 deselected in 40.26s

### Call 14

Command:
    uv run --group dev pytest -q --tb=short tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
Exit: 1
Output:
    ..F.                                                                     [100%]
    =================================== FAILURES ===================================
    _________ test_a_deploys_drawer_keeps_nothing_of_the_change_before_it __________
    tests/test_board.py:6824: in test_a_deploys_drawer_keeps_nothing_of_the_change_before_it
        assert before and after == "", (before, after)
    E   AssertionError: ('T1–––', 'T1–––')
    E   assert ('T1–––' and 'T1–––' == ''
    E
    E     + T1–––)
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_deploys_drawer_keeps_nothing_of_the_change_before_it
    1 failed, 3 passed, 710 deselected in 0.41s

### Call 15

Command:
    uv run --group dev pytest -q --tb=short tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
Exit: 1
Output:
    .F..                                                                     [100%]
    =================================== FAILURES ===================================
    _____________________ test_the_deploy_drawer_is_built_by_h _____________________
    tests/test_board.py:6805: in test_the_deploy_drawer_is_built_by_h
        assert d["said"] in opened["head"] and "its deploy moved" in moved["head"]
    E   assert ('291-open-three\'s deploy stopped (exit 77): {"run": "./admin.sh 291"}; once you\'ve done what it says, sdlc.py deployed 291' in '291-open-threedeploy · stoppedexit 77Deploy of 291-open-threeRaw×')
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_deploy_drawer_is_built_by_h - assert ('2...
    1 failed, 3 passed, 710 deselected in 0.41s

### Call 16

Command:
    uv run --group dev pytest -q --tb=short tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
Exit: 1
Output:
    .F..                                                                     [100%]
    =================================== FAILURES ===================================
    _____________________ test_the_deploy_drawer_is_built_by_h _____________________
    tests/test_board.py:6805: in test_the_deploy_drawer_is_built_by_h
        assert d["said"] in opened["head"] and "its deploy moved" in moved["head"]
    E   assert ('291-open-three\'s deploy stopped (exit 77): {"run": "./admin.sh 291"}; once you\'ve done what it says, sdlc.py deployed 291' in '291-open-threedeploy · stoppedexit 77Deploy of 291-open-threeRaw×291-open-three\'s deploy stopped
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_deploy_drawer_is_built_by_h - assert ('2...
    1 failed, 3 passed, 710 deselected in 0.41s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_board.py -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ..........sss.........ss.................................ss...s.ssssssss [ 20%]
    s..s.........................s.......................................... [ 30%]
    s...s.s.....sss..s.......sssssssss..s..ss.........ss.....s.........ss... [ 40%]
    ...........ss......sssssssss..s................sssss.ss..s......sss..s.. [ 50%]
    ...sss..s....sss..s...sss..s..sss..s..ss..s..s.......................... [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    ..................................................................       [100%]
    627 passed, 87 skipped in 131.75s (0:02:11)

### Call 18

Command:
    uv run --group dev pytest -q -rs tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
Exit: 75
Output:
    525-deploy-drawer-opens: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 19

Command:
    uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py
Exit: 75
Output:
    525-deploy-drawer-opens: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 20

Command:
    ! git grep -n 'd-needs")' -- scripts tests docs README.md
Exit: 75
Output:
    525-deploy-drawer-opens: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 21

Command:
    git diff; git status --short; git grep -n "xfail" -- tests docs AGENTS.md | head
Exit: 75
Output:
    525-deploy-drawer-opens: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 22

Command:
    uv run --group dev pytest -q -rs tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 710 deselected in 37.48s

### Call 23

Command:
    uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 24

Command:
    ! git grep -n 'd-needs")' -- scripts tests docs README.md
Exit: 1
Output:
    tests/test_board.py:2420:                 ".foot .next", ".d-needs"):  # fmt: skip

### Call 25

Command:
    ! git grep -nF '$("d-needs")' -- scripts tests docs README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    git diff; git status --short
Exit: 0
Output:
    +    assert before and after == "", (before, after)
    +
    +
     @needs_node
     def test_closing_a_deploys_drawer_returns_to_its_card() -> None:
    -    """463 R13: closing a deploy's drawer returns focus to the deploy's card. The drawer is set
    -    open here, not clicked open, while the test above can't pass."""
    +    """463 R13: closing a deploy's drawer returns focus to the deploy's card."""
         drive = """
           render(input);
    -      $("scrim").hidden = $("drawer").hidden = false;
    -      open = { deploy: "291-open-three", change: null, files: [] };
    -      $("d-close").focus();
    +      $("board").querySelector('[data-deploy="291-open-three"]').click();
           press("Escape");
           return [$("drawer").hidden, $("scrim").hidden, document.activeElement.dataset.deploy];
         """
     M scripts/board.html
     M tests/test_board.py
    ?? .sdlc/work/525-deploy-drawer-opens/

