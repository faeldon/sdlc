# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1831afa5-c436-460c-a4c5-51b6cf0c77bd
Task: review

### Call 1

Command:
    git status --short | head; cat .sdlc/work/653-*/build/round-*.gate.md | tail -20; ls .sdlc/work/653-*; sed -n 1,140p tests/test_board_browser.py
Exit: 0
Output:
            yield root, f"http://127.0.0.1:{server.server_address[1]}/"
        finally:
            server.shutdown()
            server.server_close()


    def _missing(reason: str) -> NoReturn:
        """Skip the test for `reason`, or fail it where `SDLC_BROWSER` is `required`, as on every
        remote gate shard (`remote_gate.shard_command()`, 653)."""
        if os.environ.get("SDLC_BROWSER") == "required":
            pytest.fail(reason)
        pytest.skip(reason)


    @pytest.fixture
    def chromium():
        try:
            from playwright import sync_api
        except ImportError:
            _missing("playwright isn't installed: uv sync --group dev")

### Call 2

Command:
    sed -n 140,175p tests/test_board_browser.py; ls .sdlc/work/653-*/checks.md; SDLC_CPUS=2 uv run --group dev pytest tests/test_board_browser.py -q -p no:cacheprovider -k "missing_browser or no_plugin" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    # How long the page may take to load, show a card or poll again, in ms: a bound on a hang, never
    # on speed. A gate beside others, or a machine that stalls, can hold a poll past any tight bound
    # (seed 2026-11-19-45); the focus each step asserts is set in the event's own handler, so it is
    # read at once.
    PATIENT = 120_000


    @pytest.mark.browser
    def test_the_drawer_holds_focus_and_returns_it_to_its_card(board_url, chromium) -> None:
        root, url = board_url
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        card = page.locator(".card").first
        card.wait_for()
        name = card.get_attribute("data-change")

    (eval):1: no matches found: .sdlc/work/653-*/checks.md
    ...                                                                      [100%]
    3 passed, 21 deselected in 0.06s

