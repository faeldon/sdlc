# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2673fb4b-d747-49b5-919e-1b913a229698
Task: review

### Call 1

Command:
    cd .sdlc/work/521-board-page-tests-under-node; ls . build reviews reviews/*; cat intent.md checks.md decisions.md; cat build/round-1.gate.md; git -C ../../.. log --oneline -5; git -C ../../.. status --short
Exit: 75
Output:
    521-board-page-tests-under-node: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/521-board-page-tests-under-node; ls . build reviews reviews/*; cat intent.md checks.md decisions.md; cat build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (6)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/521-board-page-tests-under-node/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/521-board-page-tests-under-node; git log --oneline main..HEAD; git diff --stat main...HEAD; git status --short; ls .sdlc/work/521-board-page-tests-under-node/ .sdlc/work/521-board-page-tests-under-node/build
Exit: 0
Output:
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/521-board-page-tests-under-node/
    .sdlc/work/521-board-page-tests-under-node/:
    build
    decisions.md
    intent.md
    notes.md
    runs

    .sdlc/work/521-board-page-tests-under-node/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/521-board-page-tests-under-node; cat .sdlc/work/521-board-page-tests-under-node/notes.md .sdlc/work/521-board-page-tests-under-node/build/round-1.md; git diff
Exit: 0
Output:
    - [ ] Clicking a deploy card on the board opens nothing, and the board then misses a change. `paintDeploy()` in `scripts/board.html` writes to `$("d-needs")`, which 457 renamed `d-yours` in the markup, so it throws. `openDeploy()` has set `

    ## The harness

    `_run_page()` runs the page's whole script over one stand-in DOM (`_FAKE_DOM`), grown from the
    page's own static markup, so an id the markup lacks is `null` there as in a browser.
    `_run_cards()`, `_render_markdown()` and `_drawer()` call it, so no test cuts a function or section
    out of the script by regex to run it. The Approach said a loader of a named list of functions; the
    whole script needs no list, and runs the click and key listeners too.

    None of the 15 had to stay a text check for want of a browser: focus is run as the page sets it,
    and Tab moving real focus is already `test_board_browser.py`'s. A test that also held a contract on
    the CSS or the static markup keeps that part under its old name, still `portable`, and its
    behaviour is the node test beside it.

    ## The 15 tests and their mutations

    Each mutation is one edit to `scripts/board.html`, made in a scratch copy of the tree, never here.
    ...
    </persisted-output>

### Call 5

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" -rxs --durations=8 tests/test_board.py -k "attention_band_leads or tab_cycles_the_open or render_key_holds or rebuild_puts_focus or live_regions_change or empty_column_says or markdown_file_is_rendered or hidden_raw_toggle or border_shows_only or count_opens_the_seeds or machine_lines_are_built or wont_reload or subtitle_names_no or running_deploy_card or deploy_drawer_is_built or closing_a_deploys or needs_you_and_stalled or keeps_tab_inside or aria_live_sits or only_a_markdown or skips_a_hidden or band_shows_only or seeds_view_and_seed_cards"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................x.                                               [100%]
    ============================= slowest 8 durations ==============================
    0.31s call     tests/test_board.py::test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is
    0.11s call     tests/test_board.py::test_the_attention_band_leads_the_flow_in_the_dom
    0.10s call     tests/test_board.py::test_a_board_that_wont_reload_says_so_on_the_page
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[crashed-needs-you-deploy \xb7 close stopped]
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[running-landing-deploy \xb7 deploying]
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[stopped-needs-you-deploy \xb7 stopped]
    0.09s call     tests/test_board.py::test_a_running_deploy_card_is_in_landing[never-needs-you-deploy \xb7 stopped]
    0.09s call     tests/test_board.py::test_the_live_regions_change_only_when_their_words_do
    =========================== short test summary info ============================
    XFAIL tests/test_board.py::test_the_deploy_drawer_is_built_by_h - paintDeploy() writes to #d-needs, which the page no longer has, and throws
    25 passed, 1 xfailed in 24.96s

### Call 6

Command:
    mktemp -d /tmp/behave521.XXXXXX
Exit: 0
Output:
    /tmp/behave521.LXR8vD

### Call 7

Command:
    rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees ./ /tmp/behave521.LXR8vD/tree/; grep -nE 'ATTENTION|held|say\(|landingDeploys|yourDeploys|openCount|totals|\.md\$|hidden\]|classList.toggle|d-needs|d-yours|back\.focus|back =|shownAs\)|drafts, reg|e\.key|trapTab|seeds"\)|empty|gateQueue\(|paint(Deploy)?\(\)' scripts/board.html
Exit: 0
Output:
    1810:  paint();
    1822:  paint();
    1888:  $("d-yours").replaceChildren(...[yours, table].filter(Boolean));
    1893:  else { asking++; doc = { path: "", text: null, note: "This folder holds no file yet." }; paint(); }
    1894:  if (at === "yours" && yours) $("d-yours").focus();
    1907:  $("d-yours").replaceChildren();
    1931:  paintDeploy();
    1936:function paintDeploy() {
    1940:  $("d-needs").replaceChildren(d ? h("div", {}, d.said) : "");
    1942:    : h("p", { class: "empty" }, `No open deploy for ${open.deploy} now.`)));
    1947:  const back = open && (open.seeds ? $("seeds")
    1951:  if (back) back.focus();
    1973:$("seeds").addEventListener("click", openSeeds);
    2006:    const back = $("d-doc").querySelector(`[data-filter="${CSS.escape(seedFilter)}"]`);
    2007:    if (back) back.focus();
    2029:$("d-raw").addEventListener("click", () => { raw = !raw; paint(); });
    2034:function trapTab(e) {
    2036:  const nodes = [...$("drawer").querySelectorAll(FOCUSABLE)].filter((n) => !n.closest("[hidden]"));
    2045:  if (e.key === "Escape") closeDrawer();
    2046:  else if (e.key === "Tab") trapTab(e);

### Call 8

Command:
    cat > /tmp/behave521.LXR8vD/mutate.py <<'EOF'
    import pathlib, subprocess, sys
    tree = pathlib.Path("/tmp/behave521.LXR8vD/tree")
    page = tree / "scripts" / "board.html"
    orig = page.read_text(encoding="utf-8")
    M = [
        ("order", "return [...ATTENTION.map(", "return COLUMNS; [...ATTENTION.map(", "attention_band_leads"),
        ("tabkey", 'else if (e.key === "Tab") trapTab(e);', "", "tab_cycles_the_open"),
        ("hidden", '.filter((n) => !n.closest("[hidden]"))', "", "hidden_raw_toggle"),
        ("focus", "if (held && !open) {", "if (false) {", "rebuild_puts_focus"),
        ("deployfocus", "if (heldDeploy && !open) {", "if (false) {", "rebuild_puts_focus"),
        ("say", "say(line.text, line.stale);", "say(line.text, false);", "wont_reload"),
        ("emptyicon", 'icon("empty", "empty"))', '"-")', "empty_column_says"),
        ("md", r"/\.md$/i", r"/\.md/i", "markdown_file_is_rendered"),
        ("subtitle", "`${openCount} open`", "`${openCount} open ${st.trunk}`", "subtitle_names_no"),
        ("landing", "deploys.filter((d) => d.running)", "[]", "running_deploy_card"),
        ("key", "[st.changes, drafts, reg, deploys], shownAs", "[st.changes, drafts, reg], shownAs", "render_key_holds"),
        ("border", "Boolean(a && a.running)", "Boolean(a)", "border_shows_only"),
        ("seedsclick", '$("seeds").addEventListener("click", openSeeds);', "", "count_opens_the_seeds"),
        ("pool", "gateQueue(st.gate_queue, st.machine, st.at)", "gateQueue(st.gate_queue, null, st.at)", "machine_lines_are_built"),
        ("closedeploy", 'open && (open.seeds ? $("seeds")', 'open && (open.deploy ? null : open.seeds ? $("seeds")', "closing_a_deploys"),
        ("dfix", '$("d-needs")', '$("d-yours")', "deploy_drawer_is_built"),
    ]
    for name, old, new, test in M:
        n = orig.count(old)
        if not n:
            print(name, "NOMATCH"); continue
        page.write_text(orig.replace(old, new), encoding="utf-8", newline="\n")
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", str(tree),
                            "-c", str(tree / "pyproject.toml"), str(tree / "tests" / "test_board.py"), "-k", test],
                           capture_output=True, encoding="utf-8", cwd=tree)
        print(name, n, r.returncode, r.stdout.strip().splitlines()[-1])
    page.write_text(orig, encoding="utf-8", newline="\n")
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/behave521.LXR8vD/mutate.py
Exit: 0
Output:
    order 1 1 1 failed, 710 deselected in 0.32s
    tabkey 1 1 1 failed, 710 deselected in 0.32s
    hidden 1 1 1 failed, 710 deselected in 0.29s
    focus 1 1 1 failed, 710 deselected in 0.34s
    deployfocus 1 1 1 failed, 710 deselected in 0.29s
    say 1 1 1 failed, 710 deselected in 0.33s
    emptyicon 1 1 1 failed, 710 deselected in 0.29s
    md 1 1 1 failed, 1 passed, 709 deselected in 0.43s
    subtitle 1 1 1 failed, 710 deselected in 0.28s
    landing 1 1 1 failed, 3 passed, 707 deselected in 0.59s
    key 1 1 1 failed, 710 deselected in 0.27s
    border 1 1 1 failed, 710 deselected in 0.27s
    seedsclick 1 1 1 failed, 710 deselected in 0.27s
    pool 1 1 1 failed, 710 deselected in 0.26s
    closedeploy 1 1 1 failed, 710 deselected in 0.29s
    dfix 1 1 1 failed, 710 deselected in 0.18s

### Call 9

Command:
    cat > /tmp/behave521.LXR8vD/xpass.py <<'EOF'
    import pathlib, subprocess, sys
    tree = pathlib.Path("/tmp/behave521.LXR8vD/tree")
    page = tree / "scripts" / "board.html"
    orig = page.read_text(encoding="utf-8")
    page.write_text(orig.replace('$("d-needs")', '$("d-yours")'), encoding="utf-8", newline="\n")
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir", str(tree),
                        "-c", str(tree / "pyproject.toml"), str(tree / "tests" / "test_board.py"), "-k", "deploy_drawer_is_built"],
                       capture_output=True, encoding="utf-8", cwd=tree)
    print(r.stdout[-600:])
    page.write_text(orig, encoding="utf-8", newline="\n")
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/behave521.LXR8vD/xpass.py
Exit: 0
Output:
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _____________________ test_the_deploy_drawer_is_built_by_h _____________________
    [XPASS(strict)] paintDeploy() writes to #d-needs, which the page no longer has, and throws
    =========================== short test summary info ============================
    FAILED ../../../../tmp/behave521.LXR8vD/tree/tests/test_board.py::test_the_deploy_drawer_is_built_by_h
    1 failed, 710 deselected in 0.17s

### Call 10

Command:
    git diff --stat -- scripts .github; git grep -nE '_page_parts\(\)|script = |\.search\(.*script|in script|_CARDS_DOM|_DRAWER_RUN' -- tests/test_board.py
Exit: 0
Output:
    tests/test_board.py:1404:def _page_parts() -> tuple[str, str]:
    tests/test_board.py:1408:    script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
    tests/test_board.py:1416:    css, _ = _page_parts()
    tests/test_board.py:2418:    css, _ = _page_parts()
    tests/test_board.py:2601:    css, script = _page_parts()
    tests/test_board.py:2613:    assert 'h("h2", {}, col.label), h("span", { class: "who" }, col.who)' in script, "DOM order"
    tests/test_board.py:2839:    _, script = _page_parts()
    tests/test_board.py:2974:    style, _ = _page_parts()
    tests/test_board.py:3013:    css, _ = _page_parts()
    tests/test_board.py:3057:    css, _ = _page_parts()
    tests/test_board.py:3557:    css, _ = _page_parts()
    tests/test_board.py:5231:    css, _ = _page_parts()
    tests/test_board.py:5683:    css, _ = _page_parts()
    tests/test_board.py:6556:    css, _ = _page_parts()
    tests/test_board.py:6613:    css, _ = _page_parts()
    tests/test_board.py:6825:    _, script = _page_parts()
    tests/test_board.py:6826:    builder = re.search(r"^function svgEl\(tag, attrs, \.\.\.children\) \{.*?^\}$", script,
    tests/test_board.py:6830:    assert 'const SVG_NS = "http://www.w3.org/2000/svg";' in script
    tests/test_board.py:6833:        r"\bsvgEl\(", re.search(r"^function icon\(name, label\) \{.*?^\}$", script,
    tests/test_board.py:7186:    css, _ = _page_parts()

### Call 11

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/behave521.LXR8vD/mutate.py
Exit: 0
Output:
    order 1 1 1 failed, 710 deselected in 0.33s
    tabkey 1 1 1 failed, 710 deselected in 0.27s
    hidden 1 1 1 failed, 710 deselected in 0.34s
    focus 1 1 1 failed, 710 deselected in 0.31s
    deployfocus 1 1 1 failed, 710 deselected in 0.30s
    say 1 1 1 failed, 710 deselected in 0.33s
    emptyicon 1 1 1 failed, 710 deselected in 0.28s
    md 1 1 1 failed, 1 passed, 709 deselected in 0.42s
    subtitle 1 1 1 failed, 710 deselected in 0.28s
    landing 1 1 1 failed, 3 passed, 707 deselected in 0.61s
    key 1 1 1 failed, 710 deselected in 0.33s
    border 1 1 1 failed, 710 deselected in 0.28s
    seedsclick 1 1 1 failed, 710 deselected in 0.27s
    pool 1 1 1 failed, 710 deselected in 0.28s
    closedeploy 1 1 1 failed, 710 deselected in 0.27s
    dfix 1 1 1 failed, 710 deselected in 0.17s

### Call 12

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/behave521.LXR8vD/xpass.py
Exit: 0
Output:
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _____________________ test_the_deploy_drawer_is_built_by_h _____________________
    [XPASS(strict)] paintDeploy() writes to #d-needs, which the page no longer has, and throws
    =========================== short test summary info ============================
    FAILED ../../../../tmp/behave521.LXR8vD/tree/tests/test_board.py::test_the_deploy_drawer_is_built_by_h
    1 failed, 710 deselected in 0.17s

