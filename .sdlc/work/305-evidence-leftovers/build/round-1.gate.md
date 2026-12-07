GATE: PASS

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: bc29c96db47bd3d0
Exit: 1
Seconds: 576.0
Waited: 1123.8
Tree: unchanged

Last 80 lines of its output:

                ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(repo)],
                capture_output=True, encoding="utf-8", errors="replace",
            )  # fmt: skip
            assert done.returncode == 0, done.stdout + done.stderr
            st = board.state(repo)
            cards = {c["change"]: c for c in st["changes"]}
            assert set(cards) == {p.name for p in (FIXTURE / "changes").iterdir() if p.is_dir()}
            # 287: a register for the header's count and view, and a seed whose spec-writer runs.
            assert st["register"]["count"] == 4 and st["register"]["next"]["id"] == "2026-11-02-1"
            assert any(g["waiting"] for g in st["register"]["groups"]), "a waiting seed"
            assert [(d["seed"], d["state"]) for d in st["seed_drafts"]] == [("2026-11-20-1", "specifying")]
            columns = {c["column"] for c in cards.values()}
            assert columns == {"planned", "designing", "building", "ready", "landing", "needs-you"}, columns
            factory_cards = [c for c in cards.values() if c["mode"] == "factory"]
            assert any(c.get("progress") and c["progress"]["steps"] for c in factory_cards), "a step track"
            assert any(c.get("stopped") for c in factory_cards), "a stopped run"
            # 260: a stop the supervisor is mending, and one waiting on the person, each with long
            # problems, so the shots show the one-line state and the fold.
            long = [c for c in factory_cards if len((c.get("stopped") or {}).get("problems", [])) >= 2]
            assert any(c["column"] == "needs-you" for c in long), "a stopped card with long problems"
            assert any(
                (c.get("progress") or {}).get("step") == "mend" and c["column"] == "building" for c in long
            ), "a card being mended"
            landing = [c for c in factory_cards if (c.get("progress") or {}).get("kind") == "land"]
            assert any(c["column"] == "landing" for c in landing), "a landing under way, tracked"
            assert any(c.get("pending") and c["column"] == "needs-you" for c in factory_cards)
            assert any(
                c["stage"] == "test" and c["decision"] == "ESCALATE" and c["column"] == "needs-you"
                for c in factory_cards
            ), "an escalated change at test"
            assert any(
                c["stage"] in ("shipped", "dropped") and c["decision"] == "ESCALATE" for c in factory_cards
            ), "a card that was ESCALATE"
            gates = {c["gate"]["verdict"] for c in cards.values() if (c.get("gate") or {}).get("current")}
            assert gates == {"PASS", "FAIL"}, "a green and a red gate badge"
            assert any(c["problems"] for c in cards.values()), "a file that won't read"
            # 283: a run stopped early with more than one reason, still the approver's, and a card whose
            # problems are many and long, so the shots show both folds.
            early = [(c.get("progress") or {}).get("early") or {} for c in factory_cards]
            reasons = [len(e.get("stuck", []) + e.get("untestable", [])) for e in early]
            assert max(reasons) >= 2, "a run stopped early, with reasons to fold"
    >       assert any(
                len(c["problems"]) >= 2 and max(map(len, c["problems"])) > 120 for c in cards.values()
            ), "a card with long problems"
    E       AssertionError: a card with long problems
    E       assert False
    E        +  where False = any(<generator object test_the_board_fixture_shows_every_card_state.<locals>.<genexpr> at 0x1113e7b50>)
    
    tests/test_board.py:1794: AssertionError
    _____________________ test_a_cards_problems_fold_under_it ______________________
    [gw11] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/305-evidence-leftovers/.venv/bin/python
    
    board_url = (PosixPath('<tmp>/pytest-of-<user>/pytest-3065/popen-gw11/test_a_cards_problems_fold_und0/drafts'), 'http://127.0.0.1:63003/')
    chromium = <Browser type=<BrowserType name=chromium executable_path=<home>/Library/Caches/ms-playwright/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing> version=159.0.8154.6>
    
        @pytest.mark.browser
        def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
            """283: a card's problems (a file that won't read) fold as a stop's do, one line naming how
            many, opening to each in full; the card's one red line is its `needs you:`, naming them by
            count, since a problem puts it under Needs you."""
            root, url = board_url
            page = chromium.new_page()
            page.set_default_timeout(PATIENT)
            page.goto(url)
            name = "011-draft-preview"
            card = page.locator(f'.card[data-change="{name}"]')
            card.wait_for()
            assert card.get_attribute("class").split() == ["card", "needs-you"]
            assert card.locator(".flag").count() == 0
    >       assert page.evaluate(RED_LINES, name) == [["needs", "needs you: fix its 2 problems"]]
    E       AssertionError: assert [['needs', 'n...s 1 problem']] == [['needs', 'n... 2 problems']]
    E         
    E         At index 0 diff: ['needs', 'needs you: fix its 1 problem'] != ['needs', 'needs you: fix its 2 problems']
    E         Use -v to get more diff
    
    tests/test_board_browser.py:251: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_board_fixture_shows_every_card_state - A...
    FAILED tests/test_board_browser.py::test_a_cards_problems_fold_under_it - Ass...
    2 failed, 4874 passed, 30 skipped in 575.38s (0:09:35)

## Attempt 2

Verdict: PASS
Command: ./check.sh
Build: e82c746e875542f6
Exit: 0
Seconds: 383.4
Waited: 2224.2
Tree: unchanged

Last 80 lines of its output:

      ❯ skills: sdlc:drop
      ❯ skills: sdlc:health
      ❯ skills: sdlc:idea
      ❯ skills: sdlc:intent
      ❯ skills: sdlc:publish
      ❯ skills: sdlc:release
      ❯ skills: sdlc:retro
      ❯ skills: sdlc:setup
      ❯ skills: sdlc:ship
      ❯ skills: sdlc:spec
      ❯ skills: sdlc:status
      ❯ skills: sdlc:triage
      ❯ skills: sdlc:uninstall
      ❯ skills: sdlc:update
      ❯ agents: sdlc:docs
      ❯ agents: sdlc:insight
      ❯ agents: sdlc:reviewer
      ❯ agents: sdlc:security
      ❯ agents: sdlc:ui
      ❯ agents: sdlc:ux
    
    Hosts not read for: hooks (1), skills (17)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/305-evidence-leftovers. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    About these checks:
    
      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin's folder.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
    Validating plugin manifest: <path-to-clone>/.claude/worktrees/305-evidence-leftovers/plugins/factory/.claude-plugin/plugin.json
    
    Provides:
    
      ❯ skills: sdlc-factory:autopilot
      ❯ skills: sdlc-factory:build
      ❯ skills: sdlc-factory:decide
      ❯ skills: sdlc-factory:eval
      ❯ skills: sdlc-factory:land
      ❯ skills: sdlc-factory:review
      ❯ skills: sdlc-factory:spec
      ❯ agents: sdlc-factory:approver
      ❯ agents: sdlc-factory:arbiter
      ❯ agents: sdlc-factory:autopilot-planner
      ❯ agents: sdlc-factory:builder
      ❯ agents: sdlc-factory:intent-writer
      ❯ agents: sdlc-factory:resolver
      ❯ agents: sdlc-factory:reviewer-behaviour
      ❯ agents: sdlc-factory:reviewer-code
      ❯ agents: sdlc-factory:reviewer-docs
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer
    
    Hosts not read for: skills (7)
    
    Plugin directory checks for <path-to-clone>/.claude/worktrees/305-evidence-leftovers/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    
    ⚠ Found 1 plugin directory warning:
    
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may become the listing icon only once: the first time the plugin is saved or submitted in the developer portal. Adding or changing it later does not change the icon.
    
    These plugin directory checks do not change the result below.
    
    The directory also runs a safety scan and a policy review that this command does not.
    
    ✔ Validation passed
