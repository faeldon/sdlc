"""The board, driven in a real browser: what `tests/test_board.py` can only read in the page's
source. The drawer's keyboard behaviour; a stop's, a stop early's and a card's problems, each
folded (260, 283), a fold the person opened kept open across a poll; and the register's seeds
view (287 R9). Each runs against `scripts/board.html` as `board.py` serves it (read against both
by 339). Playwright is a `dev`-group dependency of this repo alone; no plugin script declares or
imports it. Without the library or its Chromium the test skips, saying which, so
`./check.sh` stays green on a machine that has neither (docs/CONTRIBUTING.md, *The gate*)."""

from __future__ import annotations

import importlib.util
import re
import subprocess
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "board"
INSTALL = "uv run --group dev playwright install --only-shell chromium"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_no_plugin_script_names_playwright() -> None:
    # A host runs these through `uv run --script`: Playwright there would reach every host.
    scripts = [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins").glob("*/scripts/**/*.py")]
    assert scripts
    named = [p for p in scripts if re.search("playwright", p.read_text("utf-8"), re.IGNORECASE)]
    assert named == []


@pytest.fixture
def board_url(tmp_path: Path):
    """The fixture board (`tests/fixtures/board/`) served on 127.0.0.1, on a port the OS picks,
    and shut down however the test ends."""
    root = tmp_path / "drafts"
    subprocess.run(
        ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(root)],
        check=True,
        capture_output=True,
        encoding="utf-8",
    )
    sdlc = _load("sdlc_board_browser", ROOT / "scripts" / "sdlc.py")
    server = sdlc._load_board().serve(root, 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield root, f"http://127.0.0.1:{server.server_address[1]}/"
    finally:
        server.shutdown()
        server.server_close()


@pytest.fixture
def chromium():
    sync_api = pytest.importorskip(
        "playwright.sync_api", reason="playwright isn't installed: uv sync --group dev"
    )
    with sync_api.sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except sync_api.Error as e:
            # Headless runs its own build, so only a launch says whether the one it needs is here.
            if "Executable doesn't exist" not in str(e):
                raise
            pytest.skip(f"Chromium isn't installed: {INSTALL}")
        try:
            yield browser
        finally:
            browser.close()


IN_DRAWER = "() => document.getElementById('drawer').contains(document.activeElement)"
FOCUSABLE = """() => [...document.getElementById('drawer').querySelectorAll(
  'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])')]
  .filter((n) => !n.closest('[hidden]')).length"""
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

    card.click()
    assert page.evaluate("() => document.activeElement.id") == "d-close"

    # Once round the drawer and past its last node: focus never leaves it.
    for _ in range(page.evaluate(FOCUSABLE) + 1):
        page.keyboard.press("Tab")
        assert page.evaluate(IN_DRAWER)
    page.keyboard.press("Shift+Tab")
    assert page.evaluate(IN_DRAWER)

    # A poll that finds the change moved rebuilds every card: the node the drawer opened from is
    # gone, and focus has to find the new one.
    old = card.element_handle()
    folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
    page.wait_for_function("(el) => !el.isConnected", arg=old)

    page.keyboard.press("Escape")
    assert page.evaluate("() => document.getElementById('drawer').hidden")
    assert page.evaluate("() => document.activeElement.dataset.change") == name


# The text nodes a card and its fold draw in the stop colour, as `[class, text]`: each element
# with text of its own whose computed colour is `--stop`'s.
RED_LINES = """(name) => {
  const probe = document.createElement('span');
  probe.style.color = 'var(--stop)';
  document.body.append(probe);
  const stop = getComputedStyle(probe).color;
  probe.remove();
  const card = document.querySelector(`.card[data-change="${name}"]`);
  const root = card.closest('.card-wrap') || card;
  return [...root.querySelectorAll('*')]
    .filter((el) => [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()))
    .filter((el) => getComputedStyle(el).color === stop)
    .map((el) => [el.className, el.textContent]);
}"""

# A folded problem's words as recorded: each shortened code span read as its `title`.
UNFOLDED = """(name) => [...document.querySelectorAll(`details.fold[data-fold="${name}"] li`)]
  .map((li) => [...li.childNodes].map((n) => n.title ? '`' + n.title + '`'
    : n.nodeName === 'CODE' ? '`' + n.textContent + '`' : n.textContent).join(''))"""


def _problems(root: Path, name: str) -> list[str]:
    stopped = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}/runs/stopped.md"))
    lines = stopped.read_text(encoding="utf-8").splitlines()
    return [line.removeprefix("- PROBLEM: ") for line in lines if line.startswith("- PROBLEM: ")]


@pytest.mark.browser
def test_a_stop_is_one_line_and_its_problems_fold(board_url, chromium) -> None:
    """260: a card being mended says so in one line, not red; a stopped card's one red line is
    its `needs you:`; each card's problems fold closed, open to their words, a long command cut to
    its first words with the whole as its title, and the fold opens no drawer."""
    root, url = board_url
    page = chromium.new_page()
    page.set_default_timeout(PATIENT)
    page.goto(url)
    page.locator('.card[data-change="013-draft-rename"]').wait_for()

    mending = page.locator('.card[data-change="013-draft-rename"]')
    assert mending.locator(".state").inner_text() == (
        "mending the builder: asking it again for round 1's reply"
    )
    assert mending.locator(".flag").count() == 0
    assert page.evaluate(RED_LINES, "013-draft-rename") == []

    red = page.evaluate(RED_LINES, "006-draft-purge")
    assert len(red) == 1 and red[0][0] == "needs", red
    assert red[0][1].startswith("needs you: stopped: "), red

    for name in ("006-draft-purge", "013-draft-rename"):
        fold = page.locator(f'details.fold[data-fold="{name}"]')
        assert fold.get_attribute("open") is None
        assert fold.locator("summary").inner_text().strip() == "3 problems"
        fold.locator("summary").click()
        assert fold.get_attribute("open") is not None
        assert page.evaluate("() => document.getElementById('drawer').hidden")
        assert page.evaluate(UNFOLDED, name) == _problems(root, name)
        cut = fold.locator("code[title]").first
        assert cut.inner_text().endswith("…") and len(cut.inner_text()) < 48
        assert "git diff --stat" in cut.get_attribute("title")


@pytest.mark.browser
def test_an_open_fold_stays_open_across_a_poll(board_url, chromium) -> None:
    """260: a poll that rebuilds the cards keeps a fold the person opened open, its focus kept."""
    root, url = board_url
    page = chromium.new_page()
    page.set_default_timeout(PATIENT)
    page.goto(url)
    name = "006-draft-purge"
    summary = page.locator(f'details.fold[data-fold="{name}"] summary')
    summary.wait_for()
    summary.click()
    old = summary.element_handle()
    folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
    page.wait_for_function("(el) => !el.isConnected", arg=old)
    fold = page.locator(f'details.fold[data-fold="{name}"]')
    assert fold.get_attribute("open") is not None
    held = "() => document.activeElement.closest('details.fold')?.dataset.fold"
    assert page.evaluate(held) == name


@pytest.mark.browser
def test_a_stop_early_is_a_state_line_and_folds(board_url, chromium) -> None:
    """283: a run stopped early is the approver's to weigh, so nothing on its card is red; its
    reasons are one neutral line naming how many, folded open to each; one reason alone is one
    neutral line in full, and no fold."""
    root, url = board_url
    page = chromium.new_page()
    page.set_default_timeout(PATIENT)
    page.goto(url)
    name = "014-draft-notify"
    early = page.locator(f'.card[data-change="{name}"]')
    early.wait_for()
    assert early.locator(".flag").count() == 0
    assert early.locator(".state").inner_text() == "stopped early, for the approver: 2 reasons"
    assert page.evaluate(RED_LINES, name) == []

    fold = page.locator(f'details.fold[data-fold="{name} early"]')
    assert fold.get_attribute("open") is None
    assert fold.locator("summary").inner_text().strip() == "2 reasons it stopped early"
    fold.locator("summary").click()
    assert page.evaluate("() => document.getElementById('drawer').hidden")
    assert fold.locator("li").all_inner_texts() == [
        "kept two rounds running: code: src/notify.py:8: send once per reader",
        "no test can show R1: the notification reads well in a mail client, judged by eye",
    ]
    assert page.locator(f'details.fold[data-fold="{name}"]').count() == 0, "no problems to fold"

    one = """() => progressRow({kind: "build", steps: [], round: 2, limit: 3, fraction: null,
      elapsed: null, early: {stuck: [], untestable: ["R1: judged by eye"]}})
      .querySelector('.state').textContent"""
    assert page.evaluate(one) == "stopped early: no test can show R1: judged by eye"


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
    assert page.evaluate(RED_LINES, name) == [["needs", "needs you: fix its 2 problems"]]

    fold = page.locator(f'details.fold[data-fold="{name}"]')
    assert fold.get_attribute("open") is None
    assert fold.locator("summary").inner_text().strip() == "2 problems"
    fold.locator("summary").click()
    unfolded = page.evaluate(UNFOLDED, name)
    assert len(unfolded) == 2 and unfolded[0].startswith("findings.md: '## F1 `uv run")
    assert unfolded[0].endswith("isn't `## F<n>. [rank] [pass] title`"), unfolded
    assert unfolded[1].startswith("reviews/round-1/code.md holds no VERDICT"), unfolded
    cut = fold.locator("code[title]").first
    assert cut.inner_text().endswith("…") and len(cut.inner_text()) < 48


@pytest.mark.browser
def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
    """287 R9: the header's count opens the register in the drawer, `status`'s next seed marked
    and named at the top, focus kept inside and back on the count once it closes; a seed being
    drafted is a card in Designing saying its spec-writer runs."""
    root, url = board_url
    page = chromium.new_page()
    page.set_default_timeout(PATIENT)
    page.goto(url)
    count = page.locator("#seeds")
    page.wait_for_function("() => /open seed/.test(document.getElementById('seeds').textContent)")
    assert count.inner_text() == "4 open seeds"

    seed = page.locator('section.designing .card.seed[data-seed="2026-11-20-1"]')
    assert seed.locator(".state").inner_text().startswith("the spec-writer is running")
    assert seed.locator(".title").inner_text() == "Folders for drafts"

    count.click()
    assert page.evaluate("() => document.activeElement.id") == "d-close"
    assert page.evaluate("() => document.getElementById('d-files').hidden")
    marked = page.locator(".seed-row.next-up")
    assert marked.count() == 1 and marked.get_attribute("aria-current") == "true"
    assert "2026-11-02-1" in marked.inner_text() and "severity high" in marked.inner_text()
    assert "Drafts lose their title on save" in page.locator("#d-doc p").first.inner_text()
    assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()

    for _ in range(page.evaluate(FOCUSABLE) + 1):
        page.keyboard.press("Tab")
        assert page.evaluate(IN_DRAWER)
    page.keyboard.press("Escape")
    assert page.evaluate("() => document.getElementById('drawer').hidden")
    assert page.evaluate("() => document.activeElement.id") == "seeds"


@pytest.mark.browser
def test_a_machine_wait_shows_on_its_card(board_url, chromium) -> None:
    """359 R8: a card whose change waits for the machine's slots says so on one line, with its
    place, kind, wait and cause; the band above the columns says the slots in use."""
    root, url = board_url
    factory = _load(
        "factory_board_browser", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    )
    common = Path(subprocess.run(
        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
        capture_output=True, encoding="utf-8", check=True,
    ).stdout.strip())  # fmt: skip
    token, fd = factory._take_ticket(common, "001-draft-labels", "normal", 0, "gate", 3)
    try:
        factory._note_cause(common, token, "memory")
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        line = page.locator('.card[data-change="001-draft-labels"] .machine-wait')
        line.wait_for()
        assert re.fullmatch(
            r"waiting for the machine: place 1 · gate · .+ · memory pressure", line.inner_text()
        ), line.inner_text()
        assert page.locator(".machine-wait").count() == 1
        strip = page.locator("#gate-queue")
        assert re.search(r"\d+ of \d+ slots in use", strip.inner_text()), strip.inner_text()
        assert "memory pressure" in strip.inner_text()
    finally:
        factory._drop_ticket(common, token, fd)
