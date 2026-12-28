# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 98889654-833f-4cd1-9041-3f17425e4215
Task: build

### Call 1

Command:
    ls .sdlc/work/653-chromium-on-the-browser-shard && cat .sdlc/work/653-chromium-on-the-browser-shard/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Set `SDLC_BROWSER: required` in `check.yml`'s Linux job too? Recommended, not decided: yes; one
      line, it saves nothing but closes the same hollow green in CI and makes CONTRIBUTING.md's "they
      always run there" true.
    - Count the install's ~20 s as shard 1's starting weight, so the split rebalances? Recommended,
      not decided: yes, if it is one line in `split()`; shard 1 also runs ruff.

    ## Approach

    Test first. In `tests/remote_gate.py`, add `BROWSER_FILES = ("tests/test_board_browser.py",)` and
    `BROWSER_SHARD = 1`; `split()` seats those files on that shard before dealing the rest greedily, and
    `shard_command()` puts `SDLC_BROWSER=required` in `run_env`. The fixture fails rather than skips
    under it, same reason text. In `gate.yml`, name the step `playwright install` and wrap its `run` in
    the shell guard, with a comment saying why not `if:`; update `STEP_NAMES` and the workflow test.
    Then CONTRIBUTING.md's two paragraphs. The change's own remote gates fall back to local until the
    mirror's `gate.yml` is updated at its landing; say so in the report, and name a by-hand
    `./check.sh --remote` from the base branch after that update as the proof it runs.
    ?? .sdlc/work/653-chromium-on-the-browser-shard/
    c4b5465d File 2026-12-28-15, 2026-12-28-16, 2026-12-28-17, 2026-12-28-18
    417eb328 Close 646-check-runs-static-tests-first
    2a9a2b75 check.sh runs its static budget and shape tests first

### Call 2

Command:
    cat .github/workflows/gate.yml && sed -n 1,80p tests/remote_gate.py && grep -n "def \|^[A-Z_]* = " tests/remote_gate.py
Exit: 0
Output:
    875:    def gh(self, *args: str) -> subprocess.CompletedProcess:
    878:    def tail(self, done: subprocess.CompletedProcess) -> str:
    883:    def attempt(self) -> int:
    918:    def scratch_commit(self, ident: str) -> tuple[str, str]:
    946:    def times_file(self) -> Path:
    954:    def carry_times(self, folder: Path, env: dict) -> None:
    974:    def keep_times(self) -> None:
    999:    def log_billed(self, run: dict) -> None:
    1013:    def check_workflow(self, tree: str) -> None:
    1030:    def sweep(self, login: str) -> None:
    1050:    def push(self, commit: str, ref: str) -> None:
    1063:    def dispatch(self, commit: str, ident: str) -> None:
    1075:    def find(self, ident: str, dispatched: float) -> None:
    1097:    def poll(self, pushed_at: float) -> int:
    1130:    def report_red(self, why: str) -> None:
    1140:    def cleanup(self) -> None:
    1158:SIGNALS = [
    1163:def _interrupt(signum: int, _frame: object) -> None:
    1169:def run(root: Path, env: dict[str, str], mode: str = "round") -> int:
    1200:def main(argv: list[str] | None = None) -> int:

### Call 3

Command:
    sed -n 1,100p tests/test_board_browser.py && grep -n "browser\|STEP_NAMES\|def test_.*workflow\|def test_.*split\|install\|run_env" tests/test_remote_gate.py | head -80
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.browser
    def test_the_drawer_holds_focus_and_returns_it_to_its_card(board_url, chromium) -> None:
        root, url = board_url
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        card = page.locator(".card").first
        card.wait_for()
    127:STEP_NAMES = [
    133:    "Run uv run --group dev playwright install --with-deps --only-shell chromium",
    146:    for number, name in enumerate(STEP_NAMES, 1):
    479:def test_a_stale_mirror_workflow_falls_back(world, capsys, fake_time, answer, says) -> None:
    564:def test_the_split_is_deterministic() -> None:
    592:def test_no_times_is_todays_split() -> None:
    1002:def test_the_install_step_times_out_before_the_job() -> None:
    1003:    """600: `gate.yml`'s playwright install step has a `timeout-minutes` of its own, under its
    1004:    job's, so a stalled install fails its step, a 75, and the run ends with the other shards."""
    1007:        [step] = [s for s in job["steps"] if "playwright install" in s.get("run", "")]
    1231:def test_the_gate_workflow_is_read_only_and_dispatch_only() -> None:

### Call 4

Command:
    sed -n 240,345p tests/remote_gate.py && sed -n 370,440p tests/remote_gate.py && sed -n 1,60p tests/test_remote_gate.py && sed -n 120,160p tests/test_remote_gate.py && sed -n 555,640p tests/test_remote_gate.py && sed -n 995,1012p tests/test_remote_gate.py && sed -n 1225,1260p tests/test_remote_gate.py
Exit: 0
Output:
        assert set(on["workflow_dispatch"]["inputs"]) == {"ref", "id", "changed", "changed_set"}
        assert flow["permissions"] == {"contents": "read"}
        assert "secrets." not in text
        assert flow["run-name"] == "gate ${{ inputs.id }}"
        [job] = flow["jobs"].values()
        assert job["strategy"]["fail-fast"] is False
        assert job["strategy"]["matrix"]["shard"] == [1, 2, 3, 4]
        for step in job["steps"]:
            run = step.get("run", "")
            assert "${{ inputs." not in run and "${{ github.event" not in run, run
        steps = {step.get("name"): step for step in job["steps"]}
        assert set(remote_gate.GATE_STEPS) <= set(steps)
        for name in ("ruff check", "ruff format --check"):
            run = steps[name]["run"]
            assert run.startswith('if [ "$SHARD" = 1 ]; then ') and run.rstrip().endswith("; fi"), run
        assert (
            steps["pytest"]["run"].strip()
            == 'uv run --group dev python tests/remote_gate.py shard "$SHARD" 4'
        )
        assert job["env"]["SHARD"] == "${{ matrix.shard }}"

### Call 5

Command:
    grep -rn "mark.browser\|SDLC_BROWSER\|browser" --include=*.py --include=*.toml --include=*.yml --include=*.sh . | grep -v "^./tests/test_board_browser.py:.*def test\|\.claude/worktrees" | grep -v "^./.venv" | head -40; sed -n 170,205p docs/CONTRIBUTING.md
Exit: 0
Output:
    here). It runs on every branch push, which close, release and `/sdlc:publish` make, not on the tag
    pushed after, or by hand on a branch you pushed:
    `gh workflow run check.yml --ref <branch>`.

    ### The round gate off this machine

    `./check.sh --round --remote` runs `tests/remote_gate.py run` first. It makes a throwaway commit
    of the worktree as it stands, staged, unstaged and untracked alike (through a temp index outside
    the tree and `git commit-tree`, so no branch, index or `HEAD` moves), pushes it to the private
    gate mirror under `refs/gates/<login>/` alone, never `origin`, a branch or a tag, and dispatches
    `.github/workflows/gate.yml` there. Four runners split the test files and run the round's
    `pytest --round` (`remote_gate.py shard`), and the first also runs `ruff check` and `ruff format
    --check`. The split is greedy by each file's measured time, a file not yet measured weighing its
    size at the measured files' seconds per byte, and by size alone before any time is kept (576):
    each shard prints how long its files' tests took, the helper reads those lines from the run's log
    into `remote-gate-times.json` in the git common dir, each file's newest time, a file the tree's
    suite no longer has dropped (588), and the next scratch commit carries that file as
    `tests/remote_gate_times.json`, so the times never reach a branch and `gate.yml` needs no input for
    them. Measuring never changes a gate's exit. The helper polls the run every 30 s, prints a red
    run's failing lines and a summary ending on the run's number, cancels a run still going and deletes

### Call 6

Command:
    grep -n "def test_a_shard_reads_the_trees_times" -A 18 tests/test_remote_gate.py | tail -3; grep -n "def test_.*shard_command\|shard_command(" tests/test_remote_gate.py | head; grep -n "^import\|^from" tests/test_board_browser.py
Exit: 0
Output:
    641-def test_a_shard_prints_each_files_time(tmp_path: Path, capfd, monkeypatch) -> None:
    642-    """576: a shard prints one tagged line per test file it ran with the seconds its tests took,
    643-    a failing file's included, none for a file the round left out, and exits as pytest did."""
    514:        _, env = remote_gate.shard_command(
    550:            remote_gate.shard_command(
    633:    assert remote_gate.shard_command(1, 2, root, env)[0] == ["tests/test_big.py"]
    636:    assert remote_gate.shard_command(1, 2, root, env)[0] == ["tests/test_small.py"]
    638:    assert remote_gate.shard_command(1, 2, root, env)[0] == ["tests/test_big.py"]
    1188:    runs = [remote_gate.shard_command(i, 4, ROOT, told) for i in (1, 2, 3, 4)]
    11:from __future__ import annotations
    13:import importlib.util
    14:import re
    15:import subprocess
    16:import threading
    17:from pathlib import Path
    19:import pytest

### Call 7

Command:
    sed -n 500,530p tests/test_remote_gate.py; sed -n 1180,1200p tests/test_remote_gate.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_full_run_s_shards_hold_the_whole_suite() -> None:
        """572 R12: with no `Failed:` line and `CHANGED_SET=false`, the four shards hold every test
        file pytest would collect, each once, none weighed as left out, and pytest runs `--round`
        with no `SDLC_CHANGED`, which deselects nothing."""
        every = sorted(path for path, _ in remote_gate.suite_files(ROOT))
        told = {"CHANGED": "", "CHANGED_SET": "false", "SDLC_CHANGED": "x"}
        runs = [remote_gate.shard_command(i, 4, ROOT, told) for i in (1, 2, 3, 4)]
        assert sorted(p for files, _ in runs for p in files) == every
        assert all("SDLC_CHANGED" not in env and remote_gate.IDS_ENV not in env for _, env in runs)
        assert round_gate.left_out(None) == [], "--round with SDLC_CHANGED unset leaves out nothing"
        # 576: split by the times the scratch commit carries, as `shard_command` is, on a runner.
        times = remote_gate.read_times(ROOT / remote_gate.TIMES_PATH)
        split = remote_gate.split(remote_gate.suite_files(ROOT), 4, set(), times)
        assert split == [f for f, _ in runs]
        assert remote_gate.pytest_args([]) == remote_gate.PYTEST and "--round" in remote_gate.PYTEST


    def test_a_failed_run_s_shards_run_the_named_ids_alone(tmp_path, monkeypatch) -> None:
        """572 R12: on a checkout whose `HEAD` message holds `Failed:` lines, each shard runs its

### Call 8

Command:
    grep -n "STEP_NAMES\|playwright" tests/test_remote_gate.py
Exit: 0
Output:
    127:STEP_NAMES = [
    133:    "playwright install",
    146:    for number, name in enumerate(STEP_NAMES, 1):
    672:    """653: `gate.yml`'s `playwright install` step does its work on shard 1 alone, guarded in
    676:    [step] = [s for s in job["steps"] if s.get("name") == "playwright install"]
    681:    assert "playwright install --with-deps --only-shell chromium" in run
    1079:    """600: `gate.yml`'s playwright install step has a `timeout-minutes` of its own, under its
    1083:        [step] = [s for s in job["steps"] if "playwright install" in s.get("run", "")]

### Call 9

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py::test_a_missing_browser_fails_where_it_is_required tests/test_remote_gate.py -k "browser or shard_one or chromium" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            reads as a fallback; it keeps its own timeout."""
            [job] = yaml.safe_load(GATE_YML.read_text(encoding="utf-8"))["jobs"].values()
    >       [step] = [s for s in job["steps"] if s.get("name") == "playwright install"]
            ^^^^^^
    E       ValueError: not enough values to unpack (expected 1, got 0)

    tests/test_remote_gate.py:676: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_board_browser.py::test_a_missing_browser_fails_where_it_is_required
    FAILED tests/test_remote_gate.py::test_every_browser_file_is_pinned - Attribu...
    FAILED tests/test_remote_gate.py::test_the_browser_file_rides_shard_one - Att...
    FAILED tests/test_remote_gate.py::test_the_browser_file_still_weighs_on_its_shard
    FAILED tests/test_remote_gate.py::test_every_shard_requires_the_browser - Key...
    FAILED tests/test_remote_gate.py::test_only_shard_one_installs_chromium_in_the_shell
    6 failed, 122 deselected in 0.36s

### Call 10

Command:
    sed -n 136,152p tests/remote_gate.py
Exit: 0
Output:
    # The scratch commit's lines naming a bisect's ids, one each after its `gate <id>` subject, which
    # the runner reads from its checkout's `HEAD` (572 R11, R12).
    FAILED_LINE = re.compile(r"^Failed: (.+?)\s*$", re.M)
    IDS_ENV = failed_gate.IDS_ENV

    # 576: where the scratch commit carries the measured times, which the runner splits by; the file
    # in the git common dir that keeps them here; and the tag of a shard's line giving one file's.
    # 653: the files holding `pytest.mark.browser` ride the one shard `gate.yml` installs Chromium on,
    # where `BROWSER_ENV` makes a missing browser fail them rather than skip them.
    BROWSER_FILES = ("tests/test_board_browser.py",)
    BROWSER_SHARD = 1
    BROWSER_ENV = "SDLC_BROWSER"
    TIMES_PATH = "tests/remote_gate_times.json"
    TIMES_FILE = "remote-gate-times.json"
    TIME_TAG = "remote-gate-time"
    TIME_LINE = re.compile(rf"^{TIME_TAG} (\d+(?:\.\d+)?) (\S+\.py)$")

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_remote_gate.py tests/test_board_browser.py tests/test_ci.py 2>&1 | tail -6; uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    .........                                                                [100%]
    153 passed in 43.20s
    All checks passed!
    215 files already formatted

### Call 12

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py::test_the_browser_file_rides_shard_one 2>&1 | grep -E "assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            assert remote_gate.BROWSER_SHARD == 1
    >                   assert browser in shards[0], (files, light, times, n)
    E                   assert 'tests/test_board_browser.py' in ['a']
    1 failed in 0.06s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py::test_the_browser_file_still_weighs_on_its_shard tests/test_remote_gate.py::test_the_browser_file_rides_shard_one 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [['a', 'tests...r.py'], ['b']] == [['tests/test...], ['a', 'b']]
    E
    E         At index 0 diff: ['a', 'tests/test_board_browser.py'] != ['tests/test_board_browser.py']
    E         Use -v to get more diff

### Call 14

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_remote_gate.py::test_every_shard_requires_the_browser tests/test_board_browser.py::test_a_missing_browser_fails_where_it_is_required tests/test_remote_gate.py::test_only_shard_one_installs_chromium_in_the_shell 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E               AssertionError: assert '' == 'required'
    E
    E                 - required
    E       AssertionError: assert 'if' not in {'name': 'playwright install', 'if': 'matrix.shard == 1', 'run': 'uv run --group dev playwright install --with-deps --only-shell chromium', 'timeout-minutes': 4}
    FAILED tests/test_remote_gate.py::test_every_shard_requires_the_browser - Ass...
    FAILED tests/test_remote_gate.py::test_only_shard_one_installs_chromium_in_the_shell
    2 failed, 1 skipped in 0.12s

### Call 15

Command:
    uv run --group dev python -c "import pytest;print(pytest.fail.Exception.__name__, pytest.skip.Exception.__name__)"; uv run --group dev pytest -q -p no:cacheprovider tests/test_board_browser.py::test_a_missing_browser_fails_where_it_is_required 2>&1 | grep -E "^E  |passed|failed|skipped" | head -6
Exit: 0
Stages: 1 0 0
Output:
    Failed Skipped
    E           Skipped: Chromium isn't installed: uv run --group dev playwright install --only-shell chromium
    E               AssertionError: required
    E               assert ('Skipped', "...ell chromium") == ('Failed', "C...ell chromium")
    E
    E                 At index 0 diff: 'Skipped' != 'Failed'
    E                 Use -v to get more diff

### Call 16

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_remote_gate.py::test_every_browser_file_is_pinned 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'tests/test_...d_browser.py'} == {'tests/test_board.py'}
    E
    E         Extra items in the left set:
    E         'tests/test_board_browser.py'

### Call 17

Command:
    git diff --stat && uv run --group dev ruff format tests/test_board_browser.py && uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_remote_gate.py tests/test_board_browser.py tests/test_ci.py 2>&1 | tail -2; SDLC_BROWSER=required uv run --group dev pytest -q -p no:cacheprovider tests/test_board_browser.py -k "drawer_holds_focus" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     .github/workflows/gate.yml  |  5 ++-
     tests/remote_gate.py        | 17 ++++++++--
     tests/test_board_browser.py | 38 +++++++++++++++++++---
     tests/test_remote_gate.py   | 78 ++++++++++++++++++++++++++++++++++++++++++++-
     4 files changed, 130 insertions(+), 8 deletions(-)
    1 file reformatted
    .........                                                                [100%]
    153 passed in 43.01s
    1 passed, 22 deselected in 8.01s
    [This command modified 1 file you've previously read: tests/test_board_browser.py. Call Read before editing.]

### Call 18

Command:
    git grep -n -i "chromium\|playwright install\|browser tests\|first also runs\|shard 1" -- docs README.md AGENTS.md check.sh pyproject.toml .github plugins/factory/README.md tests/remote_gate.py | grep -v "^tests/remote_gate.py:14[1-5]"; sed -n 120,132p check.sh
Exit: 0
Output:
    docs/CONTRIBUTING.md:180:Install the browser once with `uv run --group dev playwright install --only-shell chromium`.
    docs/CONTRIBUTING.md:197:`pytest --round` (`remote_gate.py shard`), and the first also runs `ruff check` and `ruff format
    docs/CONTRIBUTING.md:215:  steps, as when the minutes run out, a setup step that failed, as the playwright install does
    plugins/factory/README.md:1772:install chromium` once, or `uvx --from playwright playwright …` without Node). A page that fills in after it loads needs the
    pyproject.toml:40:  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
    tests/remote_gate.py:43:whose setup step timed out, as `gate.yml`'s playwright install does past its own 4 minutes. The
    tests/remote_gate.py:340:    browser test with no Chromium fails rather than skips (653); `SDLC_CHANGED` from `CHANGED`

    if [ "$local_tests" = true ]; then
      # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate.
      # The tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many
      # workers as the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with
      # `worksteal`, so a worker that runs out takes queued tests from a busy one. The summary's
      # `skipped` count is expected: the pairs of board states that can't overlap, and the `browser`
      # tests on a machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names
      # each reason.
      uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    fi
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.

### Call 19

Command:
    sed -n 1,10p tests/test_board_browser.py; sed -n 194,200p docs/CONTRIBUTING.md; sed -n 60,66p tests/remote_gate.py
Exit: 0
Output:
    register's seeds view (287 R9). Each runs against `scripts/board.html` as `board.py` serves it
    (read against both by 339). Playwright is a
    `dev`-group dependency of this repo alone; no plugin script declares or imports it. Without the
    library or its Chromium the test skips, saying which, so
    `./check.sh` stays green on a machine that has neither (docs/CONTRIBUTING.md, *The gate*)."""

    the tree and `git commit-tree`, so no branch, index or `HEAD` moves), pushes it to the private
    gate mirror under `refs/gates/<login>/` alone, never `origin`, a branch or a tag, and dispatches
    `.github/workflows/gate.yml` there. Four runners split the test files and run the round's
    `pytest --round` (`remote_gate.py shard`), and the first also runs `ruff check` and `ruff format
    --check`. The split is greedy by each file's measured time, a file not yet measured weighing its
    size at the measured files' seconds per byte, and by size alone before any time is kept (576):
    each shard prints how long its files' tests took, the helper reads those lines from the run's log
    into `TIMES_FILE` in the git common dir, and the next scratch commit carries that file at
    `TIMES_PATH`, added to the temp index alone, which `split()` reads. With no times kept, the commit
    and the split are as before 576. Measuring never changes an exit and prints nothing.

    602: `run`, in every mode, first forecasts the mirror's Actions budget, and when it runs out within
    `WARN_DAYS` and before the month resets, or is spent, prints one of two fixed `WARN_LINE` lines
    first, before the push, its figures alone changing (`forecast()`): the factory keeps the line as a

### Call 20

Command:
    sed -n 36,42p pyproject.toml
Exit: 0
Output:
    # The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    # reach is written down rather than implied.
    markers = [
      "portable: must pass on Windows too; the Windows CI job runs only these",
      "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
      "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
      "real_sessions: runs sweep's `claude agents --json` reading, which every other test stands in for (conftest.py)",

### Call 21

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 653 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/653-chromium-on-the-browser-shard/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 22

Command:
    ls .sdlc/work/653-chromium-on-the-browser-shard/build 2>/dev/null; git status --short
Exit: 0
Output:
     M .github/workflows/gate.yml
     M docs/CONTRIBUTING.md
     M pyproject.toml
     M tests/remote_gate.py
     M tests/test_board_browser.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/653-chromium-on-the-browser-shard/

