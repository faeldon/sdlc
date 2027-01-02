"""The board, driven in a real browser: what `tests/test_board.py`'s stand-in DOM, which lays
nothing out and moves no focus by itself, can't show. The drawer's keyboard behaviour; a card's one
row and the drawer's Yours section, where a stop's and a card's problems are listed (457), a stop
early's reasons folded (283) and a fold the person opened kept open across a poll (260); and the
register's seeds view (287 R9). Each runs against `scripts/board.html` as `board.py` serves it
(read against both by 339). Playwright is a
`dev`-group dependency of this repo alone; no plugin script declares or imports it. Without the
library or its Chromium the test skips, saying which, so
`./check.sh` stays green on a machine that has neither (docs/CONTRIBUTING.md, *The gate*); with
`SDLC_BROWSER=required`, as on every remote gate shard, it fails instead (653)."""

from __future__ import annotations

import importlib.util
import os
import re
import subprocess
import sys
import threading
import types
from pathlib import Path
from typing import NoReturn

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


def _no_executable() -> types.ModuleType:
    """A stand-in `playwright` whose `sync_api` launch fails as Playwright's does when the
    Chromium build it needs isn't installed."""

    class Error(Exception):
        pass

    class Playwright:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        @property
        def chromium(self):
            return self

        def launch(self):
            raise Error("BrowserType.launch: Executable doesn't exist at /nowhere/chrome")

    module = types.ModuleType("playwright")
    module.sync_api = types.SimpleNamespace(Error=Error, sync_playwright=Playwright)
    return module


@pytest.mark.portable
@pytest.mark.parametrize(
    "playwright, reason",
    [
        (None, "playwright isn't installed: uv sync --group dev"),
        (_no_executable(), f"Chromium isn't installed: {INSTALL}"),
    ],
    ids=["no-library", "no-chromium"],
)
def test_a_missing_browser_fails_where_it_is_required(monkeypatch, playwright, reason) -> None:
    """653: the `chromium` fixture, with no Playwright or no Chromium, fails a browser test under
    `SDLC_BROWSER=required`, as every remote gate shard sets it; unset, or anything else, it
    skips, with the same reason."""
    monkeypatch.setitem(sys.modules, "playwright", playwright)
    outcomes = (pytest.fail.Exception, pytest.skip.Exception)
    for value, want in (
        ("required", "Failed"),
        (None, "Skipped"),
        ("", "Skipped"),
        ("no", "Skipped"),
    ):
        if value is None:
            monkeypatch.delenv("SDLC_BROWSER", raising=False)
        else:
            monkeypatch.setenv("SDLC_BROWSER", value)
        try:
            next(chromium.__wrapped__())
        except outcomes as e:
            assert (type(e).__name__, e.msg) == (want, reason), value
        else:
            raise AssertionError(value)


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
    with sync_api.sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except sync_api.Error as e:
            # Headless runs its own build, so only a launch says whether the one it needs is here.
            if "Executable doesn't exist" not in str(e):
                raise
            _missing(f"Chromium isn't installed: {INSTALL}")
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

    # 457 R11: the card's row opens the drawer at Yours; anywhere else, as its number, at close.
    card.locator(".num").click()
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

# The problems the drawer's Yours section lists, each in its record's words: each shortened code
# span read as its `title` (457 R11).
IN_YOURS = """() => [...document.querySelectorAll('#d-yours .yours-problems li')]
  .map((li) => [...li.childNodes].map((n) => n.title ? '`' + n.title + '`'
    : n.nodeName === 'CODE' ? '`' + n.textContent + '`' : n.textContent).join(''))"""


def _problems(root: Path, name: str) -> list[str]:
    stopped = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}/runs/stopped.md"))
    lines = stopped.read_text(encoding="utf-8").splitlines()
    return [line.removeprefix("- PROBLEM: ") for line in lines if line.startswith("- PROBLEM: ")]


@pytest.mark.browser
def test_a_stop_is_one_line_and_its_problems_fold(board_url, chromium) -> None:
    """260, 457 R9, R11: a card being mended says so in one line, not red, and has no row; a
    stopped card's one red text is its row's words; no problems fold under either; a stopped
    card's problems are in its drawer's Yours section, in their words, a long command cut to its
    first words with the whole as its title."""
    root, url = board_url
    page = chromium.new_page()
    page.set_default_timeout(PATIENT)
    page.goto(url)
    page.locator('.card[data-change="013-draft-rename"]').wait_for()

    mending = page.locator('.card[data-change="013-draft-rename"]')
    assert mending.locator(".state").inner_text() == (
        "mending the builder: asking it again for round 1's reply"
    )
    assert mending.locator(".flag").count() == 0 and mending.locator("[data-yours]").count() == 0
    assert page.evaluate(RED_LINES, "013-draft-rename") == []

    name = "006-draft-purge"
    red = page.evaluate(RED_LINES, name)
    assert len(red) == 1 and red[0][0] == "yours-words", red
    assert red[0][1].startswith("stopped: "), red
    for each in (name, "013-draft-rename"):
        assert page.locator(f'details.fold[data-fold="{each}"]').count() == 0, each

    page.locator(f'.card[data-change="{name}"] [data-yours]').click()
    assert page.evaluate(IN_YOURS) == _problems(root, name)
    cut = page.locator("#d-yours code[title]").first
    assert cut.inner_text().endswith("…") and len(cut.inner_text()) < 48
    assert "git diff --stat" in cut.get_attribute("title")


@pytest.mark.browser
def test_an_open_fold_stays_open_across_a_poll(board_url, chromium) -> None:
    """260, 457 R9: a poll that rebuilds the cards keeps a fold the person opened open, its focus
    kept: a run's stopped-early reasons, the one fold left under a card."""
    root, url = board_url
    page = chromium.new_page()
    page.set_default_timeout(PATIENT)
    page.goto(url)
    name = "014-draft-notify"
    summary = page.locator(f'details.fold[data-fold="{name} early"] summary')
    summary.wait_for()
    summary.click()
    old = summary.element_handle()
    folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
    page.wait_for_function("(el) => !el.isConnected", arg=old)
    fold = page.locator(f'details.fold[data-fold="{name} early"]')
    assert fold.get_attribute("open") is not None
    held = "() => document.activeElement.closest('details.fold')?.dataset.fold"
    assert page.evaluate(held) == f"{name} early"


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

    one = """() => progressNotes({kind: "build", steps: [], round: 2, limit: 3, fraction: null,
      elapsed: null, early: {stuck: [], untestable: ["R1: judged by eye"]}})
      .find((n) => n.className === "state").textContent"""
    assert page.evaluate(one) == "stopped early: no test can show R1: judged by eye"


@pytest.mark.browser
def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
    """283, 457 R9, R11: a card's problems (a file that won't read) put it under Needs you; its one
    red text is its row's words, naming them by count; nothing folds under it; its drawer's Yours
    section lists each in full."""
    root, url = board_url
    page = chromium.new_page()
    page.set_default_timeout(PATIENT)
    page.goto(url)
    name = "011-draft-preview"
    card = page.locator(f'.card[data-change="{name}"]')
    card.wait_for()
    assert card.get_attribute("class").split() == ["card", "needs-you"]
    assert card.locator(".flag").count() == 0
    assert page.evaluate(RED_LINES, name) == [["yours-words", "fix its 2 problems"]]
    assert page.locator(f'details.fold[data-fold="{name}"]').count() == 0

    card.locator("[data-yours]").click()
    listed = page.evaluate(IN_YOURS)
    assert len(listed) == 2 and listed[0].startswith("findings.md: '## F1 `uv run")
    assert listed[0].endswith("isn't `## F<n>. [rank] [pass] title`"), listed
    assert listed[1].startswith("reviews/round-1/code.md holds no VERDICT"), listed
    cut = page.locator("#d-yours code[title]").first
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
    # 450 R5: the button says `Seeds` and the count, and is named by the count in words.
    page.wait_for_function(
        "() => /not started/.test(document.getElementById('seeds').getAttribute('aria-label'))"
    )
    # 675 R11: every open entry nothing holds, the waiting idea counted.
    assert count.get_attribute("aria-label") == "4 seeds not started"

    seed = page.locator('section.designing .card.seed[data-seed="2026-11-20-1"]')
    assert seed.locator(".state").inner_text().startswith("the spec-writer is running")
    assert seed.locator(".title").inner_text() == "Folders for drafts"

    count.click()
    assert page.evaluate("() => document.activeElement.id") == "d-close"
    assert page.evaluate("() => document.getElementById('d-files').hidden")
    marked = page.locator(".seed-row.next-up")
    assert marked.count() == 1 and marked.get_attribute("aria-current") == "true"
    # 455 R25: the row leads with its kind, a bug's severity beside it.
    assert "2026-11-02-1" in marked.inner_text() and "bug · high" in marked.inner_text()
    assert "Drafts lose their title on save" in page.locator("#d-doc p").first.inner_text()
    # 675 R7, R8: it opens on Not started, counted as the button is, a waiting seed among them.
    assert page.locator('#d-doc [aria-pressed="true"]').inner_text() == "Not started 4"
    assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()
    page.locator('#d-doc [data-filter="all"]').click()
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
    token, fd = factory.machine_pool._take_ticket(
        common, "001-draft-labels", "normal", 0, "gate", 3
    )
    try:
        factory.machine_pool._note_cause(common, token, "memory")
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        line = page.locator('.card[data-change="001-draft-labels"] .machine-wait')
        line.wait_for()
        # 455 R21: one line, its icons labelled, the whole wait in words its title.
        assert re.fullmatch(
            r"waiting for the machine: place 1 · gate · .+ · memory pressure",
            line.get_attribute("title"),
        ), line.get_attribute("title")
        assert re.fullmatch(r"#1 · 3 slots ·\s*\S+", line.inner_text()), line.inner_text()
        labels = line.locator("svg").evaluate_all(
            "(ns) => ns.map((n) => n.getAttribute('aria-label'))"
        )
        assert labels == ["waiting for the machine", "memory pressure"], labels
        assert page.locator(".machine-wait").count() == 1
        strip = page.locator("#gate-queue")
        meter = strip.locator(".meter")
        assert re.fullmatch(r"\d+ of \d+ slots used", meter.get_attribute("aria-label"))
        assert "slots in use" not in strip.inner_text()
        assert "memory pressure" in strip.inner_text()
    finally:
        factory.machine_pool._drop_ticket(common, token, fd)


# ---------------------------------------------------------------- 450: the redesign

STATE = "() => fetch('/state.json').then((r) => r.json())"
LINKS = """() => [...document.querySelectorAll('#states a')]
  .map((a) => [a.textContent, a.getAttribute('href')])"""
# 455 R10: Needs you and Stalled share the attention band.
ANCHORS = ["needs-you", "needs-you", "planned", "designing", "building", "ready", "landing"]
SECTIONS = """() => [...document.querySelectorAll('#board section.col')]
  .map((s) => [s.getAttribute('aria-label'), s.id])"""
HEADS = """() => [...document.querySelectorAll('#d-files h5, #d-files .fold-files')]
  .map((n) => n.textContent)"""
ORDER = ["Needs you", "Stalled", "Planned", "Designing", "Building", "Ready", "Landing"]
KEYS = ["needs-you", "stalled", "planned", "designing", "building", "ready", "landing"]


def _loaded(page, url: str) -> dict:
    """`url` opened in `page` once its first poll has drawn the board and the register's count;
    the state it drew from."""
    page.set_default_timeout(PATIENT)
    page.goto(url)
    page.locator("#col-needs-you").wait_for()
    page.wait_for_function("() => document.getElementById('seeds').getAttribute('aria-label')")
    return page.evaluate(STATE)


def _counts(st: dict) -> dict[str, int]:
    """Each column's cards in `st`, seed drafts counted under Designing as the column shows them."""
    counts = {key: sum(c["column"] == key for c in st["changes"]) for key in KEYS}
    counts["designing"] += len(st["seed_drafts"])
    return counts


@pytest.mark.browser
def test_the_header_reads_in_order(board_url, chromium) -> None:
    """450 R5, 455 R3, R10: the header's Seeds button first, named by its count; the repo over its
    open count; a link per state, Needs you first, each with its column's count and its anchor,
    Needs you's and Stalled's the attention band; then the collapse and theme switches."""
    root, url = board_url
    page = chromium.new_page()
    st = _loaded(page, url)
    kids = page.evaluate(
        "() => [...document.querySelector('header').children].map((n) => n.id || n.className)"
    )
    assert kids == ["seeds", "where", "states", "collapse-all", "theme"], kids
    assert page.get_by_role("button", name="4 seeds not started").count() == 1
    assert page.locator("#seeds").inner_text().split() == ["Seeds", "4"]
    open_count = sum(c["stage"] not in ("shipped", "dropped") for c in st["changes"])
    # 455 R3: the open count alone, never the base branch.
    assert page.locator("#totals").inner_text() == f"{open_count} open"
    counts = _counts(st)
    want = [
        [f"{label} {counts[key]}", f"#col-{anchor}"]
        for label, key, anchor in zip(ORDER, KEYS, ANCHORS, strict=True)
    ]
    assert page.evaluate(LINKS) == want
    assert all(counts[key] for key in ("needs-you", "stalled")), counts


@pytest.mark.browser
def test_the_attention_band_leads_the_flow(board_url, chromium) -> None:
    """450 R6, 455 R10, R11: at a desktop's width and a phone's, one attention section leads the
    board, headed by both counts, its one gallery the Needs you cards and then the Stalled ones,
    each told by its stripe; then a divider counting the flow, then the flow's five columns, in
    one row on the desktop."""
    root, url = board_url
    flow_keys = KEYS[2:]
    for width in (1280, 600):
        page = chromium.new_page(viewport={"width": width, "height": 900})
        st = _loaded(page, url)
        sections = page.evaluate(SECTIONS)
        assert sections == [["Needs you and Stalled", "col-needs-you"]] + [
            [label, f"col-{key}"] for label, key in zip(ORDER[2:], flow_keys, strict=True)
        ], sections
        counts = _counts(st)
        band = page.locator("#col-needs-you")
        needing = counts["needs-you"] + len(st["deploys"])
        assert band.locator("h2").text_content() == (
            f"Needs you {needing} · Stalled {counts['stalled']}"
        )  # fmt: skip
        classes = band.locator(".cards > *").evaluate_all(
            "(ns) => ns.map((n) => (n.querySelector('.card') || n).className)"
        )
        assert classes == sorted(classes, key=lambda c: "stalled" in c), "Needs you, then Stalled"
        assert sum("stalled" in c for c in classes) == counts["stalled"], classes
        stripes = band.locator(".card").evaluate_all(
            "(ns) => ns.map((n) => [getComputedStyle(n).borderLeftWidth, "
            "getComputedStyle(n).backgroundColor === getComputedStyle(document.body.querySelector("
            "'.flow .card') || n).backgroundColor])"
        )
        assert all(w == "3px" for w, _ in stripes), stripes
        flow = sum(n for key, n in counts.items() if key not in ("needs-you", "stalled"))
        assert page.locator("#board .divider").inner_text().upper() == f"WORKFLOW · {flow} IN FLOW"
        boxes = {key: page.locator(f"#col-{key}").bounding_box() for key in flow_keys}
        assert all(boxes[key]["y"] > band.bounding_box()["y"] for key in flow_keys)
        if width == 1280:
            tops = {boxes[key]["y"] for key in flow_keys}
            assert len(tops) == 1, f"the flow in one row: {tops}"
        page.close()


@pytest.mark.browser
def test_an_empty_attention_band_is_one_quiet_line(board_url, chromium) -> None:
    """455 R10, R13: with nothing needing the person and nothing stalled, the band is its heading
    alone, `quiet`; an empty flow column shows its dashed-card icon, labelled, and no sentence."""
    _, url = board_url
    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    _loaded(page, url)
    seen = page.evaluate("""() => fetch('/state.json').then((r) => r.json()).then((st) => {
      st.deploys = [];
      st.changes = st.changes.filter((c) => c.column !== "needs-you" && c.column !== "stalled"
        && c.column !== "planned");
      render(st);
      const band = document.getElementById("col-needs-you");
      const empty = document.querySelector("#col-planned .empty svg");
      return [band.className, band.textContent, band.children.length,
              empty && empty.getAttribute("aria-label"),
              document.getElementById("col-planned").textContent];
    })""")
    assert seen[:3] == ["col needs-you attention quiet", "Needs you 0 · Stalled 0", 1], seen
    assert seen[3] == "empty" and "nothing waiting here" not in seen[4], seen


@pytest.mark.browser
def test_the_strip_names_what_waits_on_others(board_url, chromium) -> None:
    """450 R7, 455 R7: the Machine strip is one row of the pool, the gate queue and, for the
    fixture's held change, a Waiting on others row naming what it waits on, why, and since its
    hold."""
    root, url = board_url
    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    _loaded(page, url)
    strip = page.locator("#gate-queue")
    # 455 R4: the heading line's memory word; R7: how long the held change has waited.
    assert "mem " in strip.locator(".m-headline").inner_text(), strip.inner_text()
    row = strip.locator(".m-part", has_text="Waiting on others").locator("li")
    words = row.inner_text().split()
    # 455 R32: a plain hold, with no `APPROVES:` line, asks when they land.
    assert row.count() == 1 and words[:5] == ["018", "waits", "on", "005", "paused"], words
    assert "paused · asks when they land" in row.inner_text(), row.inner_text()
    assert row.locator(".waited").get_attribute("title") == "waiting since it was held"
    assert row.get_attribute("title").startswith("next: waits on 005 to land")
    parts = strip.locator(":scope > .m-part")
    tops = {parts.nth(i).bounding_box()["y"] for i in range(parts.count())}
    assert parts.count() == 3 and len(tops) == 1, "one row"


@pytest.mark.browser
def test_cards_collapse_and_expand(board_url, chromium) -> None:
    """450 R8, 457 R10: cards render expanded; the switch collapses every card to one line, folds
    too, a waiting card's row still shown and its pill never repeating it; one chevron expands
    its card alone, opening no drawer; the switch's next change clears that."""
    root, url = board_url
    page = chromium.new_page()
    _loaded(page, url)
    cards = page.locator(".card-wrap")
    n = cards.count()
    assert n and page.locator(".card-body[hidden]").count() == 0, "expanded on a fresh page"
    assert page.locator(".card-line:not([hidden])").count() == 0
    assert page.locator("#collapse-all").get_attribute("aria-pressed") == "false"

    page.locator("#collapse-all").click()
    assert page.locator("#collapse-all").get_attribute("aria-pressed") == "true"
    assert page.locator(".card-body[hidden]").count() == n
    assert page.locator(".card-wrap > details.fold:not([hidden])").count() == 0
    lines = page.locator(".card-line")
    # A card with no needs, step, badge, clock or cost has an empty line: its top and title say it.
    assert lines.count() == n and page.locator(".card-line[hidden]").count() == 0
    heights = [(lines.nth(i).bounding_box() or {"height": 0})["height"] for i in range(n)]
    assert max(heights) < 30, f"one line each: {heights}"
    stopped = page.locator('.card[data-change="006-draft-purge"]')
    assert stopped.locator("[data-yours]").is_visible(), "the row shows while collapsed"
    assert stopped.locator("[data-yours]").inner_text().startswith("stopped: ")
    pill = stopped.locator(".card-line .pill")
    assert pill.count() == 0 or not pill.inner_text().startswith("stopped: "), pill.inner_text()

    name = "014-draft-notify"
    chevron = page.locator(f'.chev[data-toggle="{name}"]')
    assert chevron.get_attribute("aria-expanded") == "false"
    assert chevron.get_attribute("aria-label") == f"Details of {name}"
    chevron.click()
    assert page.evaluate("() => document.getElementById('drawer').hidden"), "no drawer"
    assert chevron.get_attribute("aria-expanded") == "true"
    assert page.locator(f'.card[data-change="{name}"] .card-body').is_visible()
    assert page.locator(".card-body[hidden]").count() == n - 1, "that card alone"

    page.locator("#collapse-all").click()
    assert page.locator(".card-body[hidden]").count() == 0, "expand all"
    page.locator("#collapse-all").click()
    assert page.locator(".card-body[hidden]").count() == n, "the override was cleared"


THEME = """() => [document.documentElement.getAttribute('data-theme'),
  getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()]"""


@pytest.mark.browser
def test_the_theme_switch_is_remembered(board_url, chromium) -> None:
    """450 R9: with nothing stored the page follows the system; the switch sets the root's theme
    and stores it, a reload keeps it; storage that throws leaves the system's choice, no error."""
    root, url = board_url
    page = chromium.new_page(color_scheme="light")
    _loaded(page, url)
    assert page.evaluate(THEME) == [None, "#f4f5f7"]
    switch = page.locator("#theme")
    assert switch.get_attribute("aria-pressed") == "false" and switch.get_attribute("aria-label")
    switch.click()
    assert page.evaluate(THEME) == ["dark", "#111418"]
    assert page.evaluate("() => localStorage.getItem('sdlc-board-theme')") == "dark"
    assert switch.get_attribute("aria-pressed") == "true"
    page.reload()
    page.locator("#col-needs-you").wait_for()
    assert page.evaluate(THEME) == ["dark", "#111418"]

    denied = chromium.new_page(color_scheme="dark")
    errors: list[str] = []
    denied.on("pageerror", lambda e: errors.append(str(e)))
    denied.add_init_script(
        "Object.defineProperty(window, 'localStorage', { get() { throw new Error('denied'); } });"
    )
    _loaded(denied, url)
    assert denied.evaluate(THEME) == [None, "#111418"], "the system's choice"
    denied.locator("#theme").click()
    assert denied.evaluate(THEME) == ["light", "#f4f5f7"] and errors == [], errors


@pytest.mark.browser
def test_the_seeds_drawer_filters_from_the_left(board_url, chromium) -> None:
    """450 R10, 675 R7, R12: the register opens from the left; its pills show the seeds not
    started, those in progress and every seed, a waiting seed in its theme's group, and the pill
    chosen holds across a poll; Next up is boxed with a copy button."""
    root, url = board_url
    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    st = _loaded(page, url)
    page.locator("#seeds").click()
    drawer = page.locator("#drawer")
    assert "left" in drawer.get_attribute("class").split()
    assert drawer.bounding_box()["x"] == 0
    rows = [r for g in st["register"]["groups"] for r in [*g["items"], *g["waiting"], *g["held"]]]
    for key in ("not-started", "in-progress", "all"):
        page.locator(f'[data-filter="{key}"]').click()
        assert page.locator(f'[data-filter="{key}"]').get_attribute("aria-pressed") == "true"
        want = [r["id"] for r in rows
                if key == "all" or (key == "in-progress") == bool(r.get("taken_by"))]  # fmt: skip
        got = page.locator("#d-doc .seed-group .seed-row .seed-id").all_inner_texts()
        assert got == want, (key, got)
        assert page.locator("#d-doc .seed-waiting").count() == 0, key
    assert page.locator("#d-doc .empty").count() == 0
    # The fixture's one seed in progress is its seed draft's own lead (846: a draft's seeds are open
    # entries, held by it); the empty filter's words are `test_board.py`'s to check.
    page.locator('[data-filter="in-progress"]').click()
    got = page.locator("#d-doc .seed-group .seed-row .seed-id").all_inner_texts()
    assert got == ["2026-11-20-1"], got

    old = page.locator('[data-filter="in-progress"]').element_handle()
    name = "006-draft-purge"
    folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
    page.wait_for_function("(el) => !el.isConnected", arg=old)
    assert page.locator('[data-filter="in-progress"]').get_attribute("aria-pressed") == "true"
    assert page.evaluate("() => document.activeElement.dataset.filter") == "in-progress"

    box = page.locator("#d-doc .next-box")
    assert st["register"]["next"]["command"] in box.inner_text()
    assert box.locator("button.copy").get_attribute("aria-label") == "Copy command"


# A rejecting `writeText`, set before the board's own script reads `navigator.clipboard`.
REJECT_COPY = (
    "navigator.clipboard.writeText = () => Promise.reject(new DOMException('denied', "
    "'NotAllowedError'));"
)


def _copy_says(
    chromium, url: str, permissions: list[str], init: str | None
) -> tuple[str, str | None, str]:
    """The register drawer's Next up copy button, clicked in a context granted `permissions` and
    running `init` before the page: its label once it no longer says `Copy command`, what the
    clipboard then holds (`None` unless it said `Copied`), and the next seed's command it copies.
    455 R27: the live region says the same, and the button keeps its icon."""
    context = chromium.new_context(viewport={"width": 1280, "height": 900}, permissions=permissions)
    if init:
        context.add_init_script(init)
    page = context.new_page()
    st = _loaded(page, url)
    page.locator("#seeds").click()
    button = page.locator("#d-doc .next-box button.copy")
    assert button.get_attribute("aria-label") == "Copy command" and button.inner_text() == ""
    button.click()
    page.wait_for_function(
        "() => document.querySelector('.next-box .copy')"
        ".getAttribute('aria-label') !== 'Copy command'"
    )
    said = button.get_attribute("aria-label")
    assert button.get_attribute("title") == said
    assert page.locator("#d-live").inner_text() == said
    assert button.locator("svg").count() == 1, "the icon stays"
    held = page.evaluate("() => navigator.clipboard.readText()") if said == "Copied" else None
    return said, held, st["register"]["next"]["command"]


@pytest.mark.browser
def test_the_next_seeds_copy_says_copied(board_url, chromium) -> None:
    """450 R10, 455 R27: with the clipboard granted, the copy button puts the next seed's command
    on it and says `Copied`, never `Copy failed`."""
    _, url = board_url
    said, held, command = _copy_says(chromium, url, ["clipboard-read", "clipboard-write"], None)
    assert said == "Copied", said
    assert held == command, (held, command)


@pytest.mark.browser
def test_the_next_seeds_copy_says_when_it_failed(board_url, chromium) -> None:
    """450 R10, 455 R27: a clipboard that rejects the write makes the copy button say `Copy
    failed`, never `Copied`."""
    _, url = board_url
    said, _, _ = _copy_says(chromium, url, ["clipboard-read", "clipboard-write"], REJECT_COPY)
    assert said == "Copy failed", said


@pytest.mark.browser
def test_the_row_opens_the_drawer_at_yours(board_url, chromium) -> None:
    """457 R11: a click on a card's row opens its drawer with focus in the Yours section, which
    comes before the rounds table; a click elsewhere on the card focuses the close button; a card
    with no row, and the register's view, show no section."""
    _, url = board_url
    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    _loaded(page, url)
    name = "006-draft-purge"
    page.locator(f'.card[data-change="{name}"] [data-yours]').click()
    held = "() => document.activeElement.closest('#d-yours') !== null"
    assert page.evaluate(held), page.evaluate("() => document.activeElement.outerHTML")
    yours = page.locator("#d-yours section.yours-section")
    assert yours.locator("h4").inner_text().strip().lower() == "yours"
    command = "rerun /sdlc-factory:build 006, or /sdlc:ship 006"
    assert yours.locator(".next.cmd code").inner_text() == command
    kids = page.evaluate(
        "() => [...document.getElementById('d-yours').children].map((n) => n.className)"
    )
    assert kids[0] == "yours-section", kids
    page.keyboard.press("Escape")
    page.locator(f'.card[data-change="{name}"] .title').click()
    assert page.evaluate("() => document.activeElement.id") == "d-close"
    page.keyboard.press("Escape")
    page.locator('.card[data-change="013-draft-rename"]').click()
    assert page.locator("#d-yours section.yours-section").count() == 0, "no row, no section"
    page.keyboard.press("Escape")
    page.locator("#seeds").click()
    assert page.evaluate("() => document.getElementById('d-yours').children.length") == 0


@pytest.mark.browser
def test_the_yours_command_copies(board_url, chromium) -> None:
    """457 R12: the Yours section's copy button puts its command on the clipboard and says
    `Copied`, its label, title and the drawer's live region alike."""
    _, url = board_url
    context = chromium.new_context(
        viewport={"width": 1280, "height": 900}, permissions=["clipboard-read", "clipboard-write"]
    )
    page = context.new_page()
    st = _loaded(page, url)
    name = "006-draft-purge"
    command = next(c for c in st["changes"] if c["change"] == name)["yours"]["command"]
    page.locator(f'.card[data-change="{name}"] [data-yours]').click()
    button = page.locator("#d-yours button.copy")
    assert button.get_attribute("data-copy") == command
    button.click()
    page.wait_for_function(
        "() => document.querySelector('#d-yours .copy').getAttribute('aria-label') !== "
        "'Copy command'"
    )
    assert button.get_attribute("aria-label") == "Copied" == button.get_attribute("title")
    assert page.locator("#d-live").inner_text() == "Copied"
    assert page.evaluate("() => navigator.clipboard.readText()") == command


@pytest.mark.browser
def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
    """450 R11, 457 R13: a change's drawer heads with its number and its mode and column as
    lowercase pills, its size line under the title, never its stage or rounds, and groups its
    files, the earlier review rounds folded behind one button, each file saying its note in
    words."""
    root, url = board_url
    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    st = _loaded(page, url)
    name = "014-draft-notify"
    column = next(c for c in st["changes"] if c["change"] == name)["column"]
    page.locator(f'.card[data-change="{name}"]').click()
    pills = page.locator("#d-meta .d-pill").all_inner_texts()
    label = dict(zip(KEYS, ORDER, strict=True))[column].lower()
    assert page.locator("#d-meta .num").inner_text() == "014" and pills == ["factory", label]
    head = page.locator(".d-head").inner_text()
    for word in ("stage:", "2 rounds", "next:"):
        assert word not in head, (word, head)
    assert page.locator("#d-row .size").count() == 1, "the card's size line"
    heads = page.evaluate(HEADS)
    assert heads == ["Documents", "Build", "Review round 2", "▸ Earlier rounds (2)", "Runs"], heads
    early = page.locator('#d-files button[data-path="reviews/round-1/code.md"]')
    assert early.is_hidden()
    fold = page.locator("#d-files .fold-files")
    assert fold.get_attribute("aria-expanded") == "false"
    fold.click()
    assert early.is_visible() and fold.get_attribute("aria-expanded") == "true"
    assert "CHANGES 1" in early.inner_text()
    gate = page.locator('#d-files button[data-path="build/round-1.gate.md"]')
    assert "FAIL→PASS" in gate.inner_text()
    assert (
        page.locator("#d-files .tone[aria-hidden='true']").count()
        == page.locator("#d-files button[data-path]").count()
    )
    gate.click()
    assert gate.get_attribute("aria-current") == "true"
    assert early.get_attribute("aria-current") == "false"


# Each step cell's text and computed background on a card's round rows, as `[row, text, bg]`, and
# the backgrounds `--changes-bg` and `--pass-bg` resolve to.
TONES = """(name) => {
  const bg = (v) => {
    const probe = document.createElement('span');
    probe.style.background = `var(${v})`;
    document.body.append(probe);
    const got = getComputedStyle(probe).backgroundColor;
    probe.remove();
    return got;
  };
  const rows = document.querySelectorAll(`.card[data-change="${name}"] .round-row`);
  const cells = [...rows].flatMap((row) => [...row.querySelectorAll('.step')].map((s) =>
    [row.querySelector('.r').textContent, s.textContent, getComputedStyle(s).backgroundColor]));
  return { cells, changes: bg('--changes-bg'), pass: bg('--pass-bg') };
}"""


@pytest.mark.browser
def test_a_round_that_sent_work_back_reads_amber(board_url, chromium) -> None:
    """568: the fixture's 008 sent work back in B1 (code said CHANGES, the arbiter kept it) and
    passed clean in B2: B1's reviews and arbitrate cells are drawn in the changes background, B2's
    reviews cell in the plain done one, each still saying `✓`, B1's saying what sent work back
    (849 R9); in the drawer's rounds table the CHANGES cell takes the changes background too."""
    _, url = board_url
    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    _loaded(page, url)
    got = page.evaluate(TONES, "008-draft-import")
    tone = {(row, text): bg for row, text, bg in got["cells"]}
    assert got["changes"] != got["pass"], got
    assert tone[("B1", "✓ reviews 1 · 1 asked for changes")] == got["changes"], got
    assert tone[("B1", "✓ arbiter kept 1")] == got["changes"], got
    [clean] = [bg for (row, text), bg in tone.items() if row == "B2" and text.startswith("✓ rev")]
    assert clean == got["pass"], got["cells"]
    page.locator('.card[data-change="008-draft-import"] .num').click()
    table = page.locator("#drawer .rounds-table td").evaluate_all(
        "(ns) => ns.map((n) => [n.textContent, getComputedStyle(n).backgroundColor])"
    )
    assert ["CHANGES 1", got["changes"]] in table, table
    assert ["PASS", got["changes"]] not in table, table


@pytest.mark.browser
def test_a_cards_size_line_names_its_builder(board_url, chromium) -> None:
    """455 R15, R16: the fixture's building run shows its tier, review depth and the builder's
    model from its session's start row, each icon labelled in words."""
    _, url = board_url
    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    _loaded(page, url)
    size = page.locator('.card[data-change="005-draft-sharing"] .size')
    labels = size.locator("svg").evaluate_all("(ns) => ns.map((n) => n.getAttribute('aria-label'))")
    assert labels[0].startswith("Tier "), labels
    assert labels[2:] == ["light review", "builder model opus, high effort"], labels
    assert "opus" in size.inner_text() and "light" in size.inner_text()


# Each step cell of a card's round rows that reaches past the card's right edge, and whether the
# page scrolls sideways, at the viewport the page was opened in.
SPILLS = """(name) => {
  const card = document.querySelector(`.card[data-change="${name}"]`);
  const edge = card.getBoundingClientRect().right;
  const cells = [...card.querySelectorAll('.round-row .step')];
  const shown = cells.filter((s) => s.getBoundingClientRect().width > 0);
  const out = shown.filter((s) => s.getBoundingClientRect().right > edge + 0.5)
    .map((s) => [s.textContent, s.getBoundingClientRect().right, edge]);
  const root = document.documentElement;
  return { shown: shown.length, out, sideways: root.scrollWidth > root.clientWidth };
}"""


@pytest.mark.browser
@pytest.mark.parametrize("size", [(1101, 900), (390, 844)], ids=["narrowest-column", "phone"])
def test_the_card_fits_at_its_narrowest_and_on_a_phone(board_url, chromium, size) -> None:
    """849 R13: the fixture's 019, mid-landing with two build rounds, a stopped and a done patch
    round and a landing gate the done one answered, keeps every step cell inside its card at the
    narrowest a column gets (five columns at 1101 wide) and at phone width, and the page never
    scrolls sideways."""
    _, url = board_url
    page = chromium.new_page(viewport={"width": size[0], "height": size[1]})
    _loaded(page, url)
    got = page.evaluate(SPILLS, "019-draft-pins")
    assert got["shown"] >= 10, got
    assert got["out"] == [] and not got["sideways"], got
