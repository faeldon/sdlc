# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c77f1f65-397c-48e9-ba1e-e1842804ed22
Task: build

### Call 1

Command:
    ls .sdlc/work/453-*/ && cat .sdlc/work/453-*/intent.md .sdlc/work/453-*/spec.md .sdlc/work/453-*/plan.md && git status --short && git log --oneline -3
Exit: 1
Output:
    intent.md
    runs
    (eval):1: no matches found: .sdlc/work/453-*/spec.md

### Call 2

Command:
    cat .sdlc/work/453-*/intent.md && ls -R .sdlc/work/453-*/runs && git status --short && git log --oneline -3
Exit: 0
Output:
    - The board's code is unchanged: only its test changes.

    ## Open questions

    ## Approach

    In `_close_value()`, after `json.dumps`, replace each character whose `unicodedata.category()` is
    `Cf`, `Zl` or `Zp` with its `\uXXXX` escape (`\U%08x` past the BMP), and add a test beside 452's
    close-key tests. In `tests/test_board_browser.py`, keep the granted-clipboard case waiting for
    `Copied` alone, and add one that overrides `navigator.clipboard.writeText` with a rejecting
    function (`page.add_init_script` or `page.evaluate` before the click) and waits for
    `Copy failed` alone, so R10's failure branch is proved.

    Nits taken in: 2026-12-19-1, 2026-12-18-24.
    builder.sessions
    machine-use.jsonl
    ?? .sdlc/work/453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure/
    05256d36 File 2026-12-19-2
    113676c9 Close 452-train-questions-name-the-host-commands-a-batch-sets
    b2e26b5a A landing's question names the host commands its changes set

### Call 3

Command:
    grep -n "_close_value" -r plugins tests | head -20 && sed -n 940,980p plugins/factory/scripts/landing.py && sed -n 500,580p tests/test_board_browser.py
Exit: 0
Output:
            assert word in meta, (word, meta)
        assert "next:" in page.locator("#d-needs").inner_text()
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

### Call 4

Command:
    grep -n "Copy failed\|Copied\|clipboard" -r scripts/ tests/test_board_browser.py | head; grep -n "def chromium\|def board_url\|new_context\|permissions\|def _loaded" -A6 tests/test_board_browser.py | head -80
Exit: 0
Output:
    43-    root = tmp_path / "drafts"
    44-    subprocess.run(
    45-        ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(root)],
    46-        check=True,
    --
    62:def chromium():
    63-    sync_api = pytest.importorskip(
    64-        "playwright.sync_api", reason="playwright isn't installed: uv sync --group dev"
    65-    )
    66-    with sync_api.sync_playwright() as p:
    67-        try:
    68-            browser = p.chromium.launch()
    --
    349:def _loaded(page, url: str) -> dict:
    350-    """`url` opened in `page` once its first poll has drawn the board and the register's count;
    351-    the state it drew from."""
    352-    page.set_default_timeout(PATIENT)
    353-    page.goto(url)
    354-    page.locator("#col-needs-you").wait_for()
    355-    page.wait_for_function("() => document.getElementById('seeds').getAttribute('aria-label')")

### Call 5

Command:
    sed -n 1,80p tests/test_board_browser.py && sed -n 1435,1460p scripts/board.html && grep -n "new_context\|grant" tests/test_board_browser.py
Exit: 0
Output:
      const filter = e.target.closest("[data-filter]");
      if (filter) {
        seedFilter = filter.dataset.filter;
        paintSeeds();
        const back = $("d-doc").querySelector(`[data-filter="${CSS.escape(seedFilter)}"]`);
        if (back) back.focus();
        return;
      }
      const copy = e.target.closest("[data-copy]");
      if (copy) {
        const said = (words) => { copy.textContent = words; };
        (navigator.clipboard ? navigator.clipboard.writeText(copy.dataset.copy) : Promise.reject(new Error("no clipboard")))
          .then(() => said("Copied"), () => said("Copy failed"));
        return;
      }
      const a = e.target.closest("a[data-path]");
      if (!a) return;
      e.preventDefault();
      if (open) { show(open.change, a.dataset.path); $("d-pane").focus(); }
    });

### Call 6

Command:
    grep -rn "_close_value\|close_keys_set\|CLOSE_UNSET" tests | head; grep -n "^import\|^from" plugins/factory/scripts/landing.py
Exit: 0
Output:
    tests/test_autopilot.py:273:    monkeypatch.setattr(L, "close_keys_set", lambda tree: (sets, None))  # 452 R4
    46:from __future__ import annotations
    48:import hashlib
    49:import json
    50:import os
    51:import re
    52:import shlex
    53:import shutil
    54:import subprocess
    55:import sys
    56:import tempfile
    57:import time
    58:import tomllib
    59:from collections.abc import Iterator
    60:from contextlib import ExitStack, contextmanager, suppress
    61:from pathlib import Path

### Call 7

Command:
    grep -rln "452 R" tests | head; grep -n "452 R" tests/test_land*.py tests/test_factory*.py 2>/dev/null | head -20
Exit: 0
Output:
    tests/test_modules.py
    tests/test_land.py
    tests/test_autopilot.py
    tests/test_deploy.py
    tests/test_land.py:7139:    """452 R1, R6: a change whose own config sets `land_deploy` and `git.push` carries one
    tests/test_land.py:7170:    """452 R2: no `commands` signal for a key the base set after the change forked (the change
    tests/test_land.py:7196:    """452 R3: a change whose config won't parse is a `commands` signal saying where, never an
    tests/test_land.py:7220:    """452 R7: `land --by auto`'s recheck refuses a change that sets `land_deploy`, naming the
    tests/test_land.py:7249:    """452 R8: the base's `close_cleanup` is named in the entries (`{id}` filled), `shown` and the

### Call 8

Command:
    sed -n 7100,7200p tests/test_land.py; grep -n "^L = \|^L=\|landing = \|_load_landing\|^def _landing" tests/test_land.py | head
Exit: 0
Output:
        else:
            tree = _ready(root, "plain", "plain's")
            _deploy_main(root, "make deploy {id}")
            _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = out["batch"]
        assert "commands" not in entry["signal_kinds"] and "commands" not in entry, entry
        assert SETS_CLAUSE not in out["question"]
        if case != "other keys":
            assert "deploy" in entry["signal_kinds"], entry


    @needs_uv
    def test_an_unparsable_config_is_a_commands_signal(tmp_path, capsys) -> None:
        """452 R3: a change whose config won't parse is a `commands` signal saying where, never an
        exclusion; so is one whose base's tip won't parse, once the change edits its own."""
        root = _repo(tmp_path)
        tree = _ready(root, "broken", "broken's")
        _sets(tree, "[commands\nland_deploy = 'x'\n")
    4102:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:

### Call 9

Command:
    sed -n 7215,7300p tests/test_land.py; grep -n "^factory\b\|^factory =" tests/test_land.py
Exit: 0
Output:
            ), text
        out = check(head + f'close_cleanup = "! {cleanup}"\nclose_cleanup_runs = true\n')
        [entry] = out["batch"]
        number = entry["change"].split("-")[0]
        assert entry["cleanup"] == f"touch '{tmp_path}/cleaned' {number}"
        assert (entry["signals"], entry["signal_kinds"]) == (
            plain["batch"][0]["signals"],
            plain["batch"][0]["signal_kinds"],
        ), "never a signal"
        assert (
            f"  Deploy after its close: {deploy}\n"
            f"  Cleanup after its close: touch '{tmp_path}/cleaned' {number}"
        ) in out["shown"], out["shown"]
        clause = (
            f", each change's cleanup ({cleanup}) run from the main checkout as its close's last step"
        )
        assert "stopping at the first owed or failed" + clause in out["question"], out["question"]
        assert out["question"].replace(clause, "") == plain["question"]
        assert not (tmp_path / "deployed").exists() and not (tmp_path / "cleaned").exists()
    40:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

### Call 10

Command:
    cat templates/plan.md | head -40
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 11

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_land.py'
    s=open(p,encoding='utf-8').read()
    s=s.replace('\\u2028rm -rf / \\U000e0001"','\\u2028make other \\U000e0001"').replace('\\\\u2028rm -rf / \\\\U000e0001"','\\\\u2028make other \\\\U000e0001"')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    grep -n "make other" tests/test_land.py
Exit: 0
Output:
    7141:    hidden = "make \u202edeploy\u200b {id}\u2028make other \U000e0001"
    7143:    assert got == '"make \\u202edeploy\\u200b {id}\\u2028make other \\U000e0001"', got

### Call 12

Command:
    uv run --group dev pytest tests/test_land.py::test_a_close_value_escapes_hidden_characters -q
Exit: 1
Output:
        def test_a_close_value_escapes_hidden_characters() -> None:
            """453: a close key's value shows each Unicode format, line or paragraph separator character
            as its escape, so the question names what close runs; other values render as `json.dumps`
            does, non-ASCII letters raw."""
            hidden = "make \u202edeploy\u200b {id}\u2028make other \U000e0001"
            got = factory.landing._close_value({"commands": {"land_deploy": hidden}}, "commands", "land_deploy")
    >       assert got == '"make \\u202edeploy\\u200b {id}\\u2028make other \\U000e0001"', got
    E       AssertionError: "make ‮deploy​ {id}
    make other 󠀁"
    E       assert '"make \u202e...r \U000e0001"' == '"make \\u202... \\U000e0001"'
    E
    E         - "make \u202edeploy\u200b {id}\u2028make other \U000e0001"
    E         + "make ‮deploy​ {id}
    E
    E         + make other 󠀁"

    tests/test_land.py:7143: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_close_value_escapes_hidden_characters - Ass...
    1 failed in 1.61s

### Call 13

Command:
    uv run --group dev ruff format tests/test_land.py plugins/factory/scripts/landing.py && uv run --group dev pytest tests/test_land.py::test_a_close_value_escapes_hidden_characters -q
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    .                                                                        [100%]
    1 passed in 40.47s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 14

Command:
    grep -n '"copy"\|copy\.textContent\|className = "copy"\|"Copy"' scripts/board.html | head
Exit: 0
Output:
    916:        h("button", { type: "button", class: "copy", "data-copy": next.command }, "Copy")))
    1451:    const said = (words) => { copy.textContent = words; };

### Call 15

Command:
    uv run --group dev ruff format tests/test_board_browser.py && echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    1 file left unchanged
    SDLC_CPUS=1

### Call 16

Command:
    uv run --group dev pytest tests/test_board_browser.py -q -k "copy or seeds_drawer" -rs
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 14 deselected in 21.50s

### Call 17

Command:
    uv run --group dev pytest tests/test_board_browser.py -q -k "next_seeds_copy" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_board_browser.py:586: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board_browser.py::test_the_next_seeds_copy_says_copied - As...
    FAILED tests/test_board_browser.py::test_the_next_seeds_copy_says_when_it_failed
    2 failed, 15 deselected in 10.17s

### Call 18

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M tests/test_board_browser.py
     M tests/test_land.py
    ?? .sdlc/work/453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure/
     plugins/factory/scripts/landing.py | 17 +++++++++++--
     tests/test_board_browser.py        | 52 +++++++++++++++++++++++++++++++++++---
     tests/test_land.py                 | 17 +++++++++++++
     3 files changed, 80 insertions(+), 6 deletions(-)

### Call 19

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_board_browser.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_board_browser.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 20

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 49%]
    ........................................................................ [ 65%]
    ........................................................................ [ 81%]
    ........................................................................ [ 98%]
    ........                                                                 [100%]
    440 passed in 37.06s

### Call 21

Command:
    uv run --group dev pytest tests/test_land.py::test_a_close_value_escapes_hidden_characters -q
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.31s

### Call 22

Command:
    uv run --group dev pytest tests/test_board_browser.py -q -k "copy or seeds_drawer" -rs
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 14 deselected in 16.86s

### Call 23

Command:
    uv run --group dev pytest tests/test_land.py -q -n 1 -k "close_key or only_the_base_changed or unparsable_config or moves_the_push_remote"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 5.79s

