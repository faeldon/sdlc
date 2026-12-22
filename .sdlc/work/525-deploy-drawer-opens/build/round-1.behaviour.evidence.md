# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 97210498-51e0-405c-81de-e737dae4bcc0
Task: review

### Call 1

Command:
    ls .sdlc/work/525-deploy-drawer-opens .sdlc/work/525-deploy-drawer-opens/build .sdlc/work/525-deploy-drawer-opens/reviews 2>&1; git log --oneline -8; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    .sdlc/work/525-deploy-drawer-opens/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/525-deploy-drawer-opens/reviews:
    round-1
    217e4355 File 2026-12-22-12
    0557a75b Close 522-handover-is-a-close-key
    0ed6a1c2 A change that sets `land_deploy_handover` is a `commands` signal at its landing
    438ee483 Close 521-board-page-tests-under-node
    6f695d18 The board's page-text tests that still read the page's source run its code under node instead
    dba21484 Close 520-autopilot-ranking-file-safe
    677c6d54 Autopilot's ranking file is ignored before it is written, and its ranking never pushes the bounds out of the dialog
    5d37c5e0 Close 519-patch-round-lifecycle
     M scripts/board.html
     M tests/test_board.py
    ?? .sdlc/work/525-deploy-drawer-opens/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/525-deploy-drawer-opens/.sdlc/work/525-deploy-drawer-opens && cat intent.md decisions.md build/round-1.gate.md build/round-1.md; ls . reviews/round-1; cat checks.md 2>/dev/null; git diff HEAD
Exit: 0
Output:
    +    """
    +    st = _state(_card("008", "building"), deploys=[DEPLOYS["stopped"]])
    +    before, after = _run_page(drive, st)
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

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/525-deploy-drawer-opens && sed -n 1,140p tests/test_board_browser.py; grep -n "DEPLOY_RECORD\|def deploy\|deploys" scripts/board.py scripts/closing.py scripts/sdlc.py | head -50; echo cpus=$SDLC_CPUS
Exit: 0
Output:
    scripts/closing.py:1436:        report["refusals"] += _open_deploys(c)
    scripts/closing.py:1594:    if not c.landed and (held := _open_deploys(c)):
    scripts/sdlc.py:4835:DEPLOY_RECORD = "sdlc-deploy.json"
    scripts/sdlc.py:4842:def deploy_running(home: Path, change: str) -> bool:
    scripts/sdlc.py:4849:def deploy_record(home: Path) -> dict[str, dict]:
    scripts/sdlc.py:4854:        data = json.loads((where / DEPLOY_RECORD).read_text(encoding="utf-8")) if where else {}
    scripts/sdlc.py:4873:    path = where / DEPLOY_RECORD
    scripts/sdlc.py:4878:        tmp = path.with_name(f"{DEPLOY_RECORD}.{os.getpid()}.tmp")
    scripts/sdlc.py:4886:def deploy_ended(entry: dict) -> str:
    scripts/sdlc.py:4899:def deploy_line(change: str, entry: dict, train: bool = False, running: bool = False) -> str:
    scripts/sdlc.py:4941:def deploys_of(home: Path) -> list[dict]:
    scripts/sdlc.py:4973:    `DEPLOY_RECORD`, in any state, under `_main_lock()` so it never races a close's write. It
    scripts/sdlc.py:14106:    running = [d for d in a.get("deploys") or [] if d.get("running")]
    scripts/sdlc.py:14326:    deploys = [d for d in a.get("deploys") or [] if not d.get("running")]
    scripts/sdlc.py:14327:    print(f"\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")
    scripts/sdlc.py:14328:    if not recs and not closing and not deploys:
    scripts/sdlc.py:14330:    for d in deploys:
    scripts/sdlc.py:14411:                          "deploys": deploys_of(home)}))  # fmt: skip
    scripts/sdlc.py:14414:    a["deploys"] = deploys_of(home)
    cpus=1

### Call 4

Command:
    sed -n 4835,4975p scripts/sdlc.py
Exit: 0
Output:
                if entry is None:
                    continue
            train = bool(order) and name in order
            shown = {"change": name, "state": entry.get("state"), "command": entry.get("command"),
                     "since": entry.get("at"), "running": running, "train": train}  # fmt: skip
            kept = ("exit", "line", "tail", "why", "person_command")
            shown |= {k: entry[k] for k in kept if k in entry}
            # A stop a crashed close left may have run: its start says so (`deploy_ended()`).
            if entry.get("state") == "stopped" and entry.get("started"):
                shown["started"] = entry["started"]
            shown["said"] = deploy_line(name, entry, train, running)
            out.append(shown)
        return out


    def cmd_deployed(root: Path, ident: str) -> int:
        """The person's word that a change's deploy is done (448 R10, 488 R12): remove its entry from
        `DEPLOY_RECORD`, in any state, under `_main_lock()` so it never races a close's write. It
        never runs the deploy. No entry, or one whose deploy is running (its lock held), is a refusal,
        and nothing is written."""

### Call 5

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, json, pathlib, subprocess, sys, tempfile, threading
    from playwright.sync_api import sync_playwright
    ROOT = pathlib.Path(sys.argv[1])
    def load(n, p):
        s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    F = ROOT / "tests/fixtures/board"
    root = pathlib.Path(tempfile.mkdtemp()) / "drafts"
    subprocess.run(["sh", str(F / "build.sh"), str(F / "changes"), str(root)], check=True, capture_output=True)
    rec = root / ".git" / "sdlc-deploy.json"
    def write(line):
        rec.write_text(json.dumps({"291-open-three": {"state": "stopped", "command": "./deploy.sh", "exit": 1, "line": line, "tail": "<b>raw</b> tail", "at": "2026-12-22T01:00:00Z"}}))
    write("first failure")
    sdlc = load("sdlc_e2e", ROOT / "scripts/sdlc.py")
    server = sdlc._load_board().serve(root, 0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); page = b.new_page(); errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(f"http://127.0.0.1:{server.server_address[1]}/")
        card = page.locator('[data-deploy="291-open-three"]'); card.wait_for()
        show = lambda tag: print(tag, page.evaluate("() => ({hidden: document.getElementById('drawer').hidden, title: document.getElementById('d-title').textContent, yours: document.getElementById('d-yours').textContent, row: document.getElementById('d-row').textContent, files: document.getElementById('d-files').hidden, raw: document.getElementById('d-raw').hidden, focus: document.activeElement.id, b: document.querySelectorAll('#drawer b').length, doc: document.getElementById('d-doc').textContent})"))
        page.locator(".card[data-change] .num").first.click()
        show("change drawer:")
        page.keyboard.press("Escape")
        card.click(); show("deploy drawer:")
        write("second <b>failure</b>")
        page.wait_for_function("() => document.getElementById('d-yours').textContent.includes('second')", timeout=60000)
        show("after poll:")
        rec.unlink()
        page.wait_for_function("() => document.getElementById('d-doc').textContent.includes('No open deploy')", timeout=60000)
        show("gone:")
        page.keyboard.press("Escape")
        print("closed", page.evaluate("() => document.getElementById('drawer').hidden"), "errors", errors)
        b.close()
    server.shutdown()
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py" "$PWD"
Exit: 1
Output:
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/525-deploy-drawer-opens/.venv/lib/python3.14/site-packages/playwright/_impl/utils/zones.py", line 58, in run_async
        return await func()
               ^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/525-deploy-drawer-opens/.venv/lib/python3.14/site-packages/playwright/_impl/browser_type.py", line 176, in launch
        await self._channel.launch(
        ...<2 lines>...
        )
      File "<path-to-clone>/.claude/worktrees/525-deploy-drawer-opens/.venv/lib/python3.14/site-packages/playwright/_impl/channel_owner.py", line 398, in _mapped
        return mapper(await awaitable)
                      ^^^^^^^^^^^^^^^
    playwright._impl._errors.Error: BrowserType.launch: Executable doesn't exist at <home>/Library/Caches/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-mac-arm64/chrome-headless-shell
    ╔════════════════════════════════════════════════════════════╗
    ║ Looks like Playwright was just installed or updated.       ║
    ║ Please run the following command to download new browsers: ║
    ║                                                            ║
    ║     playwright install                                     ║
    ║                                                            ║
    ║ <3 Playwright Team                                         ║
    ╚════════════════════════════════════════════════════════════╝

### Call 6

Command:
    ls -d "/Applications/Google Chrome.app" ~/<dir>/Caches/ms-playwright/* 2>&1
Exit: 0
Output:
    /Applications/Google Chrome.app
    <home>/Library/Caches/ms-playwright/chromium_headless_shell-1223
    <home>/Library/Caches/ms-playwright/chromium_headless_shell-1259
    <home>/Library/Caches/ms-playwright/chromium_headless_shell-1260
    <home>/Library/Caches/ms-playwright/chromium-1223
    <home>/Library/Caches/ms-playwright/chromium-1259
    <home>/Library/Caches/ms-playwright/chromium-1260
    <home>/Library/Caches/ms-playwright/ffmpeg-1011
    <home>/Library/Caches/ms-playwright/ffmpeg-1013

### Call 7

Command:
    S=<tmp>/tmp.UH8tv12FKY; sed -i '' 's/p.chromium.launch()/p.chromium.launch(channel="chrome")/' "$S/e2e.py" && PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py" "$PWD"
Exit: 0
Output:
    change drawer: {'hidden': False, 'title': 'Purge drafts', 'yours': "Yoursstopped: rerun to ask an agent againbuild/round-1.md cites uv run --group dev pytest -q …, whose last run in the session failed (exit 1): a chain's exit is its last co
    deploy drawer: {'hidden': False, 'title': 'Deploy of 291-open-three', 'yours': "291-open-three's deploy stopped (exit 1): first failure; once you've done what it says, sdlc.py deployed 291", 'row': '', 'files': True, 'raw': True, 'focus': '
    after poll: {'hidden': False, 'title': 'Deploy of 291-open-three', 'yours': "291-open-three's deploy stopped (exit 1): second <b>failure</b>; once you've done what it says, sdlc.py deployed 291", 'row': '', 'files': True, 'raw': True, 'focu
    gone: {'hidden': False, 'title': 'Deploy of 291-open-three', 'yours': '', 'row': '', 'files': True, 'raw': True, 'focus': 'd-close', 'b': 0, 'doc': 'No open deploy for 291-open-three now.'}
    closed True errors []

### Call 8

Command:
    uv run --group dev pytest -q -rs -n 1 tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 40.62s

