# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4838e8e7-806b-4f3c-a441-4a74f420eb07
Task: build

### Call 1

Command:
    ls .sdlc/work/312-split-sdlc-py && cat .sdlc/work/312-split-sdlc-py/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      `d=$(git diff -U0 "$base" -- tests/test_update.py tests/test_base_ci.py tests/test_upstream.py | grep -E '^[-+][^-+]' | sed -E 's/sdlc\.(updates|ci_reading|upstream)\b/sdlc/g'); diff <(printf '%s\n' "$d" | grep '^-' | cut -c2- | tr -d ' \
      prints nothing. Stripping spaces, parentheses and commas absorbs a line the formatter rewraps once a reference grows.
    - R8, no test removed:
      `comm -23 <(git grep -h -E '^\s*def test_\w+' "$base" -- tests/ | sed -E 's/^\s*def (test_\w+).*/\1/' | sort -u) <(git grep -h -E '^\s*def test_\w+' HEAD -- tests/ | sed -E 's/^\s*def (test_\w+).*/\1/' | sort -u)`
      prints nothing.
    - R8, no test skipped: `git diff "$base" -- tests/ | grep -E '^\+.*(mark\.skip|pytest\.skip|mark\.xfail)'` prints nothing.
    - R13: `git diff --numstat "$base" -- scripts/sdlc.py` shows deletions minus additions of at least 600. Write the figure, and `wc -l scripts/sdlc.py` before and after, in `notes.md`.
    - R14: `git diff --quiet "$base" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/` exits 0.

    The person's checks, at ship's behaviour check, at their prompt:
    - In this repo: `uv run --quiet --script scripts/sdlc.py status` shows the same sections as on the base.
    - `sdlc.py update --installed` prints the in-place reason.
    - `sdlc.py upstream` prints `own_repo: true` with the same `why`.

    In a host with a cached install, a session start's hook line and `/sdlc:bug`'s rendered body read as before. None of these is a requirement's check.

    ?? .sdlc/work/312-split-sdlc-py/
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue

### Call 2

Command:
    wc -l scripts/sdlc.py && grep -n '^# ---\|_load_closing\|^closing\|^def cli_upstream\|^def cli_update\|^retro = \|_Names' scripts/sdlc.py | head -80; ls .sdlc/work/312-split-sdlc-py/runs
Exit: 0
Output:
    7825:class _Names:
    7838:    mod.sdlc = _Names(globals())
    7842:retro = _load_retro()
    7845:def _load_closing():
    7853:    mod.sdlc = _Names(globals())
    7857:closing = _load_closing()
    7866:    mod.sdlc = _Names(globals())
    9040:# ---------------------------------------------------------------- intake
    10082:# ---------------------------------------------------------------- readiness
    10940:# ---------------------------------------------------------------- updates
    11295:def cli_update(root: Path, home: Path, args) -> int:
    11299:# ---------------------------------------------------------------- CI on the base branch
    11878:def cli_upstream(root: Path, home: Path, args) -> int:
    builder.sessions
    costs.jsonl
    held.md
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 3

Command:
    sed -n 7780,7880p scripts/sdlc.py && head -60 scripts/closing.py
Exit: 0
Output:
    import subprocess
    import threading
    from collections.abc import Iterator
    from contextlib import ExitStack, contextmanager
    from datetime import UTC, date, datetime, timedelta
    from datetime import time as dtime
    from pathlib import Path

    import frontmatter

    sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


    def _msvcrt_lock(fd: int) -> None:
        """Wait for byte 0 of the lock file, on Windows. `LK_LOCK` gives up after ten tries, so it
        can't be the wait: retry the non-blocking form until the holder lets go. Only a held lock
        (EACCES, or EDEADLOCK, 36, the C runtime's) is retried; any other failure raises, as a
        `flock` would, rather than hang."""
        import errno
        import msvcrt

### Call 4

Command:
    N='cmd_update|hook_line|update_nudge|update_line|check_update|read_update_cache|_update_cache_path|installed_check|update_report|latest_release|_stale|UPDATE_CACHE|UPDATE_EVERY|RELEASE_TAG_RE|IN_PLACE_WHY|base_ci|ci_problem|_ci_red_at|_ci_cache_path|_read_ci_cache|_write_ci_cache|CI_CACHE|CI_EVERY|CI_FRESH|CI_TIMEOUT|CI_STATES|CI_FAILED|upstream_tracker|_upstream_path|upstream_info|parse_upstream_input|host_specifics|_layout|_cut_path|_cut_host|_tool_version|upstream_diagnostics|_fence|upstream_body|_upstream_record|_write_upstream_record|upstream_render|upstream_send|UPSTREAM_[A-Z_]+|LEFT_OUT_NOTE|_URL_RE|_PATH_RE|_SCP_RE|_MENTION_RE|_TRAILER_RE|_SHA_RE|_ISSUE_REF_RE|_REMOTE_RE|_HELD'; awk 'NR<10940||NR>11890' scripts/sdlc.py | grep -nwE "$N" ; echo ---; grep -nwE "$N" scripts/retro.py scripts/board.py scripts/closing.py scripts/metrics.py scripts/factory_records.py scripts/trackers/*.py | head -30
Exit: 0
Output:
    9163:    labels it) or null, and `from_host` when a host's `/sdlc:bug` filed it (`UPSTREAM_MARKER`);
    9202:            "from_host": (i.get("body") or "").lstrip().startswith(UPSTREAM_MARKER),
    9410:    CI on the base branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one
    9439:    parts["ci"] = base_ci(home, cfg, CI_FRESH)  # after the problems: a red base never refuses
    9549:    tip (`ci`, `base_ci()`'s reading), the files a conflict with the base was resolved in
    9582:            f"on a base whose {_ci_red_at(ci)}" + (f" ({ci['url']})" if ci["url"] else "")
    9633:    what its diff touches, CI on the base's tip (`base_ci()`), the review rounds in its ship
    9654:        found["cases"], conflicts_resolved(path), passes, base_ci(home, cfg, CI_FRESH),
    10153:# `preflight` keep the base's CI reading in `CI_CACHE`.
    11540:    # And a red CI on its tip, read through the tracker at most once in `CI_EVERY`.
    11541:    if ci := ci_problem(base_ci(home, cfg, CI_EVERY), cfg["release"]["remote"]):
    11635:    a["update"] = update_nudge(root)
    ---
    scripts/trackers/github.py:13:`upstream_tracker()`, whatever the target, to file a bug on the plugin's own repo. It never
    scripts/trackers/github.py:48:# `CI_FAILED`, pinned by `tests/test_base_ci.py`.
    scripts/trackers/github.py:404:    UPSTREAM_REPO_RE = re.compile(r"^https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$")
    scripts/trackers/github.py:409:        m = cls.UPSTREAM_REPO_RE.match(url or "")

### Call 5

Command:
    N='cmd_update|hook_line|update_nudge|update_line|check_update|read_update_cache|_update_cache_path|installed_check|update_report|latest_release|_stale|UPDATE_CACHE|UPDATE_EVERY|RELEASE_TAG_RE|IN_PLACE_WHY|base_ci|ci_problem|_ci_red_at|_ci_cache_path|_read_ci_cache|_write_ci_cache|CI_CACHE|CI_EVERY|CI_FRESH|CI_TIMEOUT|CI_STATES|CI_FAILED|upstream_tracker|_upstream_path|upstream_info|parse_upstream_input|host_specifics|_layout|_cut_path|_cut_host|_tool_version|upstream_diagnostics|_fence|upstream_body|_upstream_record|_write_upstream_record|upstream_render|upstream_send|UPSTREAM_[A-Z_]+|LEFT_OUT_NOTE|_URL_RE|_PATH_RE|_SCP_RE|_MENTION_RE|_TRAILER_RE|_SHA_RE|_ISSUE_REF_RE|_REMOTE_RE|_HELD'; grep -cE "\b\w+\.($N)\b" tests/*.py | grep -v ':0'; echo; grep -nE "\b\w+\.($N)\b" tests/*.py | grep -v 'tests/test_update.py\|tests/test_base_ci.py\|tests/test_upstream.py'
Exit: 0
Output:
    tests/test_base_ci.py:24
    tests/test_upstream.py:48
    tests/test_update.py:26

### Call 6

Command:
    grep -nE 'setattr\(' tests/test_update.py tests/test_base_ci.py tests/test_upstream.py | head -40; grep -rnE '"(check_update|base_ci|upstream_\w+|update_\w+|ci_problem|host_specifics|_cut_host|UPSTREAM_\w+|CI_\w+|UPDATE_\w+)"' tests/ | head
Exit: 0
Output:
    tests/test_update.py:248:    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "plugin")
    tests/test_update.py:252:    monkeypatch.setattr(sdlc, "plugin_installs", lambda home: ([user, project], None))
    tests/test_update.py:256:    monkeypatch.setattr(sdlc, "plugin_installs", lambda home: ([user], None))
    tests/test_update.py:266:    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "plugin")
    tests/test_update.py:267:    monkeypatch.setattr(sdlc.shutil, "which", lambda name: None)
    tests/test_update.py:335:        m.setattr(sdlc.shutil, "which", lambda name: None)
    tests/test_update.py:350:    monkeypatch.setattr(sdlc, "check_update", broken)
    tests/test_update.py:375:    monkeypatch.setattr(sdlc, "PLUGIN_DIR", locked / "plugin")
    tests/test_update.py:381:    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "nothing")
    tests/test_update.py:521:    monkeypatch.setattr(sdlc, "setup_nudge", broken)
    tests/test_base_ci.py:234:    monkeypatch.setattr(mod.Tracker, "ci", boom)
    tests/test_base_ci.py:246:    monkeypatch.setattr(
    tests/test_base_ci.py:383:    monkeypatch.setattr(sdlc.os, "replace", recording)
    tests/test_upstream.py:44:    monkeypatch.setattr(shutil, "which", which)
    tests/test_upstream.py:54:    monkeypatch.setattr(sdlc, "PLUGIN_DIR", folder)
    tests/test_upstream.py:91:    monkeypatch.setattr(
    tests/test_upstream.py:100:    monkeypatch.setattr(github.Tracker, "_gh", gh)
    tests/test_upstream.py:277:    monkeypatch.setattr(shutil, "which", REAL_WHICH)
    tests/test_update.py:350:    monkeypatch.setattr(sdlc, "check_update", broken)
    tests/test_modules.py:1414:    for name in ("SHIP_MARKER", "UPDATE_CACHE", "CI_CACHE", "AUTOPILOT_STATE",

### Call 7

Command:
    sed -n 240,255p tests/test_base_ci.py; sed -n 85,100p tests/test_upstream.py; sed -n 1395,1440p tests/test_modules.py
Exit: 0
Output:
        assert "review rounds" in updates and "hash-object -w" in updates
        reads = agents[agents.index("**The factory:") :]
        reads = reads[: reads.index("\n\n")]
        assert "AUTOPILOT_STATE" in reads and "AUTOPILOT_RUN_LOCK" in reads


    # ---------------------------------------------------------------- 291: what a held change waits on


    RUN = "a" * 64
    HELD_TEXTS = ["HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", "HELD: 7\n", "SINCE: x\n", "",
                  "HELD:  \n", "prose\nHELD: 012,  13 \n",
                  f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {RUN}\n",
                  f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: spec\nRUN: {RUN}\n",
                  f"HELD: 288\nAPPROVES: build\nRUN: {RUN}\nRELEASED: 2026-12-08T05:00:00Z\n",
                  "APPROVES: build\n", "HELD: 288\nAPPROVES: maybe\n"]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("text", HELD_TEXTS)

### Call 8

Command:
    grep -n 'SCRIPTS\b\|^SCRIPTS\|closing.py' tests/test_windows.py | head -20; echo ---; grep -n '^CORE\|CORE =\|CORE:' -A8 tests/test_sdlc.py tests/test_work_folder.py | head -40; grep -n 'def test_no_git_call_names_main_itself\|gh.*guard\|def test_.*gh' tests/test_sdlc.py | head
Exit: 0
Output:
    tests/test_work_folder.py-86-    ROOT / "scripts" / "sdlc.py",
    tests/test_work_folder.py-87-    ROOT / "scripts" / "retro.py",
    tests/test_work_folder.py-88-    ROOT / "scripts" / "closing.py",
    tests/test_work_folder.py-89-]
    tests/test_work_folder.py-90-
    tests/test_work_folder.py-91-
    tests/test_work_folder.py-92-@pytest.mark.parametrize("script", CORE, ids=lambda p: p.name)
    tests/test_work_folder.py-93-def test_no_literal_work_path_in_the_script(script: Path) -> None:
    tests/test_sdlc.py:33:CORE = [SDLC_PY, REPO / "scripts" / "retro.py", REPO / "scripts" / "closing.py"]
    tests/test_sdlc.py-34-
    tests/test_sdlc.py-35-
    tests/test_sdlc.py-36-def _load():
    tests/test_sdlc.py-37-    spec = importlib.util.spec_from_file_location("sdlc_under_test", SDLC_PY)
    tests/test_sdlc.py-38-    mod = importlib.util.module_from_spec(spec)
    tests/test_sdlc.py-39-    spec.loader.exec_module(mod)
    tests/test_sdlc.py-40-    return mod
    tests/test_sdlc.py-41-
    1665:def test_base_keeps_the_higher_counter(tmp_path: Path, capsys, theirs: str, kept: int) -> None:
    1938:def test_core_never_calls_gh_itself(script: Path) -> None:
    1973:def test_no_git_call_names_main_itself(script: Path) -> None:

### Call 9

Command:
    sed -n 15,40p tests/test_windows.py; sed -n 330,360p tests/test_windows.py; sed -n 1930,2010p tests/test_sdlc.py; sed -n 90,130p tests/test_work_folder.py
Exit: 0
Output:
    def _work_paths(source: str) -> list[str]:
        tree = ast.parse(source)
        docstrings = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body:
                first = node.body[0]
                if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                    docstrings.add(id(first.value))
        # Kept for good: what reads history, which never migrates. Uninstall's search for the plugin's
        # mentions in a host's docs, and the pointer older intent headings carry.
        kept = {sdlc.MENTIONS_RE.pattern, " → work/"}
        return [
            f"line {node.lineno}: {node.value!r}"
            for node in ast.walk(tree)
            if isinstance(node, ast.Constant)
            and isinstance(node.value, str)
            and id(node) not in docstrings
            and node.value not in kept

### Call 10

Command:
    grep -rn '^from test_\|^import test_\|from tests' tests/*.py | head; ls tests/conftest.py 2>/dev/null; grep -n 'closing\.py\|retro\.py' docs/CONTRIBUTING.md | head; grep -n 'check_update()\|upstream_tracker()\|base_ci()\|update_nudge()\|ci_problem()\|upstream_send()\|UPSTREAM_INPUT\|retro.py`, `board.py`' AGENTS.md
Exit: 0
Output:
    tests/test_evidence_record.py:16:from test_prompts import Case, _reviewed
    tests/test_evidence_record.py:17:from test_prompts import factory as prompted
    tests/conftest.py
    220:| `scripts/retro.py` | the retrospective's readers, loaded by `sdlc.py` and reading its names as `sdlc.<name>` |
    221:| `scripts/closing.py` | close, the push and the main lock, loaded by `sdlc.py` like `retro.py`; apart so `[review] sensitive` names them, and a change touching it is reviewed in depth |
    230:| `plugins/factory/scripts/landing.py` | the factory's landing and train, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
    68:**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `metrics.py`, `indicators.py`,
    70:tests put different directories on `sys.path`. `retro.py`, `board.py` and `closing.py` are bound to
    109:names it, or, the GitHub one alone, by `upstream` (`upstream_tracker()`), to file a host's bug in
    122:input file for a bug in the plugin, `UPSTREAM_INPUT` in the git common dir, which `upstream
    125:enters the host's issue records (`upstream_send()`). And the factory's seed path,
    251:the release's, else setup's (`setup_nudge()`). The check (`check_update()`) is one
    255:reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), and
    263:`status` reads only the update cache (`update_nudge()`),

### Call 11

Command:
    grep -n 'pytest\|import-mode\|pythonpath' -A6 pyproject.toml | head -30; cat tests/conftest.py | head -40; sed -n 1,30p tests/test_work_folder.py
Exit: 0
Output:
    from pathlib import Path

    import pytest

    ROOT = Path(__file__).resolve().parents[1]


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load("sdlc_work_folder", ROOT / "scripts" / "sdlc.py")
    metrics = _load("metrics_work_folder", ROOT / "scripts" / "metrics.py")
    factory = _load("factory_work_folder", ROOT / "plugins" / "factory" / "scripts" / "factory.py")


    def _git(root: Path, *args: str) -> str:

### Call 12

Command:
    sed -n 212,226p docs/CONTRIBUTING.md; sed -n 66,82p AGENTS.md; sed -n 105,112p AGENTS.md; sed -n 248,268p AGENTS.md
Exit: 0
Output:
    `sdlc.py update --hook` at a session's `startup` (`test_sdlc_loads_nothing_from_plugins` pins it
    as the one). It only advises: one line or nothing, exit 0 always, never an update; the line is
    the release's, else setup's (`setup_nudge()`). The check (`check_update()`) is one
    `git ls-remote` on the running manifest's `repository` and one `claude plugin list --json`
    (`plugin_installs()`, its one reader), at most once a day: the answer is cached in
    `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base branch's CI
    reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), and
    ship's marker of the step a ship by hand is at, `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`,
    written by `base`, `resolve`, `preflight`, `accept` and `findings` only with `--shipping`, removed
    by `ship`, read by `shipping_of()` for the board and `status`, and holding ship's review rounds,
    which `findings --shipping` records and `preflight --fixes` and the question read,
    `review_rounds_of()`), are the three writes made with no WAIT outside the eight above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.
    `status` reads only the update cache (`update_nudge()`),
    and reaches the tracker for CI at most once in `CI_EVERY` per tip; a copy read in place
    (`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
    network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script
    lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`.
    REFERENCE.md, *After an update*.

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    s = s.replace('''CLOSING_PY = ROOT / "scripts" / "closing.py"
    ''', '''CLOSING_PY = ROOT / "scripts" / "closing.py"
    UPDATES_PY = ROOT / "scripts" / "updates.py"
    CI_READING_PY = ROOT / "scripts" / "ci_reading.py"
    UPSTREAM_PY = ROOT / "scripts" / "upstream.py"
    ''', 1)
    s = s.replace('''# R2's named entries: land, land-check''', '''# 312 R1: the update check. The readers of the plugin's installs, which `retro.py` and
    # `upstream.py` read too, stay in `sdlc.py` (`SHARED_UPDATE_NAMES`).
    UPDATES_NAMES = {
        "cmd_update", "hook_line", "update_nudge", "update_line", "check_update", "read_update_cache",
        "_update_cache_path", "installed_check", "update_report", "latest_release", "_stale",
        "UPDATE_CACHE", "UPDATE_EVERY", "RELEASE_TAG_RE", "IN_PLACE_WHY",
    }  # fmt: skip
    SHARED_UPDATE_NAMES = {
        "release_source", "in_place", "parse_installs", "plugin_installs", "most_specific",
        "_scope_rank", "SCOPE_ORDER", "UPDATE_PLUGINS", "UPDATE_MARKETPLACE", "UPDATE_TIMEOUT",
        "setup_nudge", "cli_update",
    }  # fmt: skip

    # 312 R2: the base branch's CI reading.
    CI_READING_NAMES = {
        "base_ci", "ci_problem", "_ci_red_at", "_ci_cache_path", "_read_ci_cache", "_write_ci_cache",
        "CI_CACHE", "CI_EVERY", "CI_FRESH", "CI_TIMEOUT", "CI_STATES", "CI_FAILED",
    }  # fmt: skip

    # 312 R3: upstream bugs; `cli_upstream` stays in `sdlc.py`.
    UPSTREAM_NAMES = {
        "upstream_tracker", "_upstream_path", "upstream_info", "parse_upstream_input",
        "host_specifics", "_layout", "_cut_path", "_cut_host", "_tool_version", "upstream_diagnostics",
        "_fence", "upstream_body", "_upstream_record", "_write_upstream_record", "upstream_render",
        "upstream_send",
        "UPSTREAM_INPUT", "UPSTREAM_RECORD", "UPSTREAM_FIELDS", "UPSTREAM_MARKER", "UPSTREAM_TAIL",
        "LEFT_OUT_NOTE", "UPSTREAM_COMMON", "UPSTREAM_GENERIC", "UPSTREAM_SHORT", "_URL_RE",
        "_PATH_RE", "_SCP_RE", "_MENTION_RE", "_TRAILER_RE", "_SHA_RE", "_ISSUE_REF_RE", "_REMOTE_RE",
        "_HELD",
    }  # fmt: skip

    # The modules bound to `sdlc.py`, each of whose `sdlc.<name>` calls counts as the script's own for
    # every other one's line.
    SDLC_BOUND = {
        "retro": ROOT / "scripts" / "retro.py",
        "board": ROOT / "scripts" / "board.py",
        "closing": CLOSING_PY,
        "updates": UPDATES_PY,
        "ci_reading": CI_READING_PY,
        "upstream": UPSTREAM_PY,
    }


    def _beside(name: str) -> list[Path]:
        """The modules bound to `sdlc.py` but `name`."""
        return [path for other, path in SDLC_BOUND.items() if other != name]


    # R2's named entries: land, land-check''', 1)
    s = s.replace('''        CLOSING_NAMES,
            [ROOT / "scripts" / "retro.py", ROOT / "scripts" / "board.py"],
            id="closing",
        ),
    ''', '''        CLOSING_NAMES,
            _beside("closing"),
            id="closing",
        ),
        pytest.param(
            SDLC_PY, UPDATES_PY, "updates", "sdlc", UPDATES_NAMES, _beside("updates"), id="updates"
        ),
        pytest.param(
            SDLC_PY,
            CI_READING_PY,
            "ci_reading",
            "sdlc",
            CI_READING_NAMES,
            _beside("ci_reading"),
            id="ci_reading",
        ),
        pytest.param(
            SDLC_PY, UPSTREAM_PY, "upstream", "sdlc", UPSTREAM_NAMES, _beside("upstream"), id="upstream"
        ),
    ''', 1)
    s = s.replace('''        pytest.param(SDLC_PY, CLOSING_PY, CLOSING_NAMES, id="closing"),
            pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),''', '''        pytest.param(SDLC_PY, CLOSING_PY, CLOSING_NAMES, id="closing"),
            pytest.param(SDLC_PY, UPDATES_PY, UPDATES_NAMES, id="updates"),
            pytest.param(SDLC_PY, CI_READING_PY, CI_READING_NAMES, id="ci_reading"),
            pytest.param(SDLC_PY, UPSTREAM_PY, UPSTREAM_NAMES, id="upstream"),
            pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),''', 1)
    s = s.replace('''    assert sdlc.closing.sdlc.__dict__ is vars(sdlc)
    ''', '''    assert sdlc.closing.sdlc.__dict__ is vars(sdlc)
        assert sdlc.updates.sdlc.__dict__ is vars(sdlc)
        assert sdlc.ci_reading.sdlc.__dict__ is vars(sdlc)
        assert sdlc.upstream.sdlc.__dict__ is vars(sdlc)
    ''', 1)
    s = s.replace('''        pytest.param(CLOSING_PY, "sdlc", id="closing"),
            pytest.param(LANDING_PY, "factory", id="landing"),''', '''        pytest.param(CLOSING_PY, "sdlc", id="closing"),
            pytest.param(UPDATES_PY, "sdlc", id="updates"),
            pytest.param(CI_READING_PY, "sdlc", id="ci_reading"),
            pytest.param(UPSTREAM_PY, "sdlc", id="upstream"),
            pytest.param(LANDING_PY, "factory", id="landing"),''', 1)
    s = s.replace('''def test_close_is_a_sequence_of_named_steps() -> None:''', '''def test_the_update_check_lives_in_updates() -> None:
        """312 R1: the update check is `updates.py`'s, and the readers other modules share stay in
        `sdlc.py`, none of them taken by the module."""
        test_the_named_code_lives_in_its_module(SDLC_PY, UPDATES_PY, UPDATES_NAMES)
        left = SHARED_UPDATE_NAMES - _defined(_tree(SDLC_PY))
        assert not left, f"sdlc.py no longer defines {sorted(left)}"
        taken = SHARED_UPDATE_NAMES & _defined(_tree(UPDATES_PY))
        assert not taken, f"updates.py took {sorted(taken)}"


    def test_the_default_branch_is_still_a_common_name(tmp_path: Path) -> None:
        """312 R4: `UPSTREAM_COMMON` can't read `DEFAULT_TRUNK` while `upstream.py` loads, so
        `host_specifics()` joins it when it runs: a repo on `main` never has `main` cut."""
        import subprocess

        repo = tmp_path / "host"
        repo.mkdir()
        for args in (["init", "-q", "-b", "main"], ["commit", "-q", "--allow-empty", "-m", "x"]):
            subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
        sdlc = _load("sdlc_common_branch_test", SDLC_PY)
        assert sdlc.DEFAULT_TRUNK not in sdlc.upstream.UPSTREAM_COMMON
        names = sdlc.upstream.host_specifics(repo)["names"]
        assert sdlc.DEFAULT_TRUNK not in names, names


    def _module_doc(path: Path) -> str:
        """The module's docstring, its whitespace folded."""
        return " ".join((ast.get_docstring(_tree(path)) or "").split())


    def _binding_said(doc: str) -> list[str]:
        """What a bound module's docstring must say of its line and its binding."""
        return [rule for rule in ("tests/test_modules.py", "live view") if rule not in doc]


    def test_the_updates_docstring_holds_the_rules() -> None:
        """312 R11: `updates.py`'s docstring is the update check's contract."""
        doc = _module_doc(UPDATES_PY)
        rules = ("sdlc-update.json", "UPDATE_EVERY", "git ls-remote", "claude plugin list",
                 "hooks/hooks.json", "exit 0", "in place")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"updates.py's docstring lacks {missing}"


    def test_the_ci_reading_docstring_holds_the_rules() -> None:
        """312 R11: `ci_reading.py`'s docstring is the CI reading's contract."""
        doc = _module_doc(CI_READING_PY)
        rules = ("sdlc-ci.json", "ci()", "unknown", "never red", "CI_EVERY", "CI_FRESH")
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"ci_reading.py's docstring lacks {missing}"


    def test_the_upstream_docstring_holds_the_rules() -> None:
        """312 R11: `upstream.py`'s docstring is upstream bugs' contract."""
        doc = _module_doc(UPSTREAM_PY)
        rules = ("sdlc-upstream-input.md", "sdlc-upstream.json", "sdlc:host-bug:", "allowlist",
                 "--render", "--send", "recorded_issues()")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"upstream.py's docstring lacks {missing}"


    def test_the_docs_point_to_the_new_modules() -> None:
        """312 R12: AGENTS.md's *Modules loaded by path* names the three modules, and AGENTS.md
        names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
        row for each."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = agents[agents.index("**Modules loaded by path.**") :]
        para = para[: para.index("\\n\\n")]
        script = _tree(SDLC_PY)
        layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
        for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                             ("upstream", UPSTREAM_PY)):  # fmt: skip
            assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
            assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
            functions = set(_functions(_tree(path))) - _reached(script, modvar)
            named = sorted(f for f in functions if re.search(rf"(?<![\\w.]){re.escape(f)}\\(\\)", agents))
            assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"


    def test_close_is_a_sequence_of_named_steps() -> None:''', 1)
    p.write_text(s)
    EOF
    grep -n '"\\\\n\\\\n"\|\\\\w' tests/test_modules.py | sed -n 1,10p
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    grep -n 'para.index\|(?<!\[' tests/test_modules.py
Exit: 0
Output:
    473:    para = para[: para.index("\n\n")]
    481:        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", agents))
    564:        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
    622:        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py"); s = p.read_text()
    s = s.replace('''    REPO / "scripts" / "closing.py",
        REPO / "scripts" / "metrics.py",''', '''    REPO / "scripts" / "closing.py",
        REPO / "scripts" / "updates.py",
        REPO / "scripts" / "ci_reading.py",
        REPO / "scripts" / "upstream.py",
        REPO / "scripts" / "metrics.py",''', 1)
    s = s.replace('''def test_no_script_imports_a_one_platform_module_at_the_top() -> None:''', '''def test_every_core_module_is_a_windows_script() -> None:
        """312 R9: the modules split out of `sdlc.py` are held to the Windows rules by name, so one
        dropped from `SCRIPTS` fails here even while the glob above would miss its absence."""
        modules = ("updates.py", "ci_reading.py", "upstream.py")
        missing = [name for name in modules if REPO / "scripts" / name not in SCRIPTS]
        assert not missing, f"SCRIPTS lacks {missing}"


    def test_no_script_imports_a_one_platform_module_at_the_top() -> None:''', 1)
    p.write_text(s)

    p = Path("tests/test_sdlc.py"); s = p.read_text()
    old = 'CORE = [SDLC_PY, REPO / "scripts" / "retro.py", REPO / "scripts" / "closing.py"]\n'
    assert old in s
    s = s.replace(old, '''CORE = [
        SDLC_PY,
        REPO / "scripts" / "retro.py",
        REPO / "scripts" / "closing.py",
        REPO / "scripts" / "updates.py",
        REPO / "scripts" / "ci_reading.py",
        REPO / "scripts" / "upstream.py",
    ]
    ''', 1)
    s = s.replace('''def test_archive_targets_are_the_tracker_modules() -> None:''', '''def test_the_source_guards_reach_the_new_modules() -> None:
        """312 R10: the `main` guard, the `gh` guard and the work-path guard each read the modules
        split out of `sdlc.py`: a bad line planted in each is found, not passed over."""
        from test_work_folder import CORE as WORK_CORE
        from test_work_folder import _work_paths

        for name in ("updates.py", "ci_reading.py", "upstream.py"):
            path = REPO / "scripts" / name
            assert path in CORE and path in WORK_CORE, f"{name} is outside a guard's reach"
            text = path.read_text(encoding="utf-8")
            assert not _main_refs(text) and not _gh_calls(text) and not _work_paths(text), name
            assert _main_refs(text + '\\nREF = "refs/heads/main"\\n'), name
            assert _gh_calls(text + '\\nRUN = ["gh", "issue"]\\n'), name
            assert _work_paths(text + '\\nPATH = "work/x"\\n'), name


    def test_archive_targets_are_the_tracker_modules() -> None:''', 1)
    p.write_text(s)

    p = Path("tests/test_work_folder.py"); s = p.read_text()
    old = '''    ROOT / "scripts" / "closing.py",
    ]'''
    assert old in s
    s = s.replace(old, '''    ROOT / "scripts" / "closing.py",
        ROOT / "scripts" / "updates.py",
        ROOT / "scripts" / "ci_reading.py",
        ROOT / "scripts" / "upstream.py",
    ]''', 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py tests/test_sdlc.py::test_the_source_guards_reach_the_new_modules 2>&1 | tail -40
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[upstream]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[updates] - ...
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[ci_reading]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[upstream]
    FAILED tests/test_modules.py::test_the_modules_are_bound_live - AttributeErro...
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[updates]
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[ci_reading]
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[upstream]
    FAILED tests/test_windows.py::test_every_text_subprocess_names_its_encoding[updates.py]
    FAILED tests/test_windows.py::test_every_text_subprocess_names_its_encoding[ci_reading.py]
    FAILED tests/test_windows.py::test_every_text_subprocess_names_its_encoding[upstream.py]
    FAILED tests/test_windows.py::test_no_shell_true_anywhere[updates.py] - FileN...
    FAILED tests/test_windows.py::test_no_shell_true_anywhere[ci_reading.py] - Fi...
    FAILED tests/test_windows.py::test_no_shell_true_anywhere[upstream.py] - File...
    FAILED tests/test_windows.py::test_every_file_written_is_lf[updates.py] - Fil...
    FAILED tests/test_windows.py::test_every_file_written_is_lf[ci_reading.py] - ...
    FAILED tests/test_windows.py::test_every_file_written_is_lf[upstream.py] - Fi...
    FAILED tests/test_windows.py::test_no_script_imports_a_one_platform_module_at_the_top
    FAILED tests/test_sdlc.py::test_the_source_guards_reach_the_new_modules - Fil...
    31 failed, 242 passed in 31.38s

### Call 16

Command:
    mkdir -p /tmp/sdlc312 && cat > /tmp/sdlc312/split.py <<'EOF'
    """One-off: cut three blocks of sdlc.py into modules, qualifying shared names as sdlc.<name>."""
    import ast, builtins, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    src_path = root / "scripts" / "sdlc.py"
    src = src_path.read_text()
    lines = src.splitlines(keepends=True)
    tree = ast.parse(src)

    UPD = {"cmd_update", "hook_line", "update_nudge", "update_line", "check_update", "read_update_cache",
           "_update_cache_path", "installed_check", "update_report", "latest_release", "_stale",
           "UPDATE_CACHE", "UPDATE_EVERY", "RELEASE_TAG_RE", "IN_PLACE_WHY"}
    CI = {"base_ci", "ci_problem", "_ci_red_at", "_ci_cache_path", "_read_ci_cache", "_write_ci_cache",
          "CI_CACHE", "CI_EVERY", "CI_FRESH", "CI_TIMEOUT", "CI_STATES", "CI_FAILED"}
    UP = {"upstream_tracker", "_upstream_path", "upstream_info", "parse_upstream_input",
          "host_specifics", "_layout", "_cut_path", "_cut_host", "_tool_version", "upstream_diagnostics",
          "_fence", "upstream_body", "_upstream_record", "_write_upstream_record", "upstream_render",
          "upstream_send", "UPSTREAM_INPUT", "UPSTREAM_RECORD", "UPSTREAM_FIELDS", "UPSTREAM_MARKER",
          "UPSTREAM_TAIL", "LEFT_OUT_NOTE", "UPSTREAM_COMMON", "UPSTREAM_GENERIC", "UPSTREAM_SHORT",
          "_URL_RE", "_PATH_RE", "_SCP_RE", "_MENTION_RE", "_TRAILER_RE", "_SHA_RE", "_ISSUE_REF_RE",
          "_REMOTE_RE", "_HELD"}
    groups = {"updates": UPD, "ci_reading": CI, "upstream": UP}

    def names_of(node):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            return {node.name}
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            ts = node.targets if isinstance(node, ast.Assign) else [node.target]
            return {n.id for t in ts for n in ast.walk(t) if isinstance(n, ast.Name)}
        return set()

    def start_of(node):
        """First line (0-based) of the node with its decorators and the comment lines right above."""
        first = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])]) - 1
        while first > 0 and lines[first - 1].lstrip().startswith("#") and not lines[first - 1].startswith("# ---"):
            first -= 1
        return first

    cut = {g: [] for g in groups}
    spans = []
    for node in tree.body:
        ns = names_of(node)
        for g, want in groups.items():
            if ns and ns <= want:
                spans.append((start_of(node), node.end_lineno, g, node))
            elif ns & want:
                sys.exit(f"partial: {ns}")
    spans.sort()
    defined = set()
    for node in tree.body:
        defined |= names_of(node)
    moved = set().union(*groups.values())
    shared = (defined - moved)
    imported = set()
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                imported.add((a.asname or a.name).split(".")[0])

    def qualify(text, own):
        """Prefix bare reads of `shared` names (not locals, not own) with `sdlc.`."""
        t = ast.parse(text)
        locals_by = []
        edits = []
        for fn in ast.walk(t):
            pass
        # collect, per top-level node, the local names of every function in it
        for top in t.body:
            local = set()
            for n in ast.walk(top):
                if isinstance(n, (ast.FunctionDef, ast.Lambda)):
                    a = n.args
                    for arg in a.args + a.kwonlyargs + a.posonlyargs + ([a.vararg] if a.vararg else []) + ([a.kwarg] if a.kwarg else []):
                        local.add(arg.arg)
                if isinstance(n, ast.FunctionDef) and n is not top:
                    local.add(n.name)
                if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
                    local.add(n.id)
                if isinstance(n, ast.comprehension):
                    for x in ast.walk(n.target):
                        if isinstance(x, ast.Name):
                            local.add(x.id)
                if isinstance(n, (ast.Import, ast.ImportFrom)):
                    for a2 in n.names:
                        local.add((a2.asname or a2.name).split(".")[0])
            if isinstance(top, (ast.Assign,)):
                local -= names_of(top)
            for n in ast.walk(top):
                if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in shared \
                        and n.id not in own and n.id not in local and n.id not in imported \
                        and not hasattr(builtins, n.id):
                    edits.append((n.lineno, n.col_offset, n.id))
        tl = text.splitlines(keepends=True)
        for ln, col, name in sorted(edits, reverse=True):
            s = tl[ln - 1]
            # col_offset is in utf-8 bytes
            b = s.encode()
            b = b[:col] + b"sdlc." + b[col:]
            tl[ln - 1] = b.decode()
        return "".join(tl), sorted({e[2] for e in edits})

    out = {}
    for g in groups:
        body = "\n\n".join("".join(lines[s:e]).rstrip("\n") + "\n" for s, e, gg, _ in spans if gg == g)
        body = body.replace("\n\ndef ", "\n\n\ndef ").replace("\n\n@", "\n\n\n@")
        q, used = qualify(body, groups[g])
        out[g] = q
        print(g, "reads:", used, file=sys.stderr)
        (Path("/tmp/sdlc312") / f"{g}.body.py").write_text(q)

    keep = []
    i = 0
    for s, e, g, _ in spans:
        keep.append("".join(lines[i:s]))
        i = e
    keep.append("".join(lines[i:]))
    (Path("/tmp/sdlc312") / "sdlc.cut.py").write_text("".join(keep))
    EOF
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py && python3 /tmp/sdlc312/split.py . && wc -l /tmp/sdlc312/*
Exit: 0
Output:
    updates reads: ['SEMVER_RE', 'UPDATE_MARKETPLACE', 'UPDATE_TIMEOUT', '_checked_now', '_ledger_dir', '_older', '_semver', 'in_place', 'most_specific', 'plugin_installs', 'plugin_version', 'release_source', 'setup_nudge']
    ci_reading reads: ['_checked_now', '_git', '_ledger_dir', 'tracker']
    upstream reads: ['CONFIG_KEYS', 'DEFAULT_TRUNK', 'DIR_RE', 'HOST_DIR', 'ISSUE_LIMIT', 'PLUGIN_DIR', 'UPDATE_TIMEOUT', '_config_data', '_git', '_ledger_dir', '_own_repo', '_tracker_module', 'change_dirs', 'closing', 'in_place', 'inbox_entrie
         125 /tmp/sdlc312/ci_reading.body.py
       11906 /tmp/sdlc312/sdlc.cut.py
         118 /tmp/sdlc312/split.py
         245 /tmp/sdlc312/updates.body.py
         504 /tmp/sdlc312/upstream.body.py
       12898 total

### Call 17

Command:
    cd /tmp/sdlc312 && head -30 updates.body.py; echo ....; head -20 ci_reading.body.py; echo ....; head -20 upstream.body.py; grep -n 'sdlc\.' upstream.body.py | head -60
Exit: 0
Output:
    173:    add(sdlc._git(home, "config", "user.email"), "<email>")
    174:    data, _ = sdlc._config_data(home)
    177:            default = sdlc.CONFIG_KEYS.get(section, {}).get(key)
    185:    roots = {root, home, *(p for p, _ in sdlc.worktrees(home))}
    186:    plugin = {sdlc.PLUGIN_DIR, sdlc.PLUGIN_DIR.resolve()}
    200:    if parts[0] == sdlc.HOST_DIR or parts[:2] == [".claude", "worktrees"]:
    202:            "<change>" if sdlc.DIR_RE.match(p) or names.get(p) == "<change>" else p for p in parts
    257:        if ".." not in posix.split("/") and (sdlc.PLUGIN_DIR / posix).exists():
    296:            timeout=sdlc.UPDATE_TIMEOUT,
    311:    home = sdlc.main_root(root)
    312:    installs, why = sdlc.plugin_installs(home)
    315:        top = None if why else sdlc.most_specific(installs, plugin)
    321:    where = "read in place" if sdlc.in_place() else sdlc_scope
    326:    data, _ = sdlc._config_data(home)
    330:            if section in sdlc.CONFIG_KEYS and key in sdlc.CONFIG_KEYS[section]:
    338:        f"- sdlc: {sdlc.plugin_version() or sdlc_version or 'unknown'} ({where})",
    410:        if len(body) <= sdlc.ISSUE_LIMIT or tail <= 1:
    480:    repo, home = info["repo"], sdlc.main_root(root)
    482:    with sdlc.closing._main_lock(home):
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/312-split-sdlc-py

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/sdlc312/split.py"); s = p.read_text()
    old = '''    body = "\\n\\n".join("".join(lines[s:e]).rstrip("\\n") + "\\n" for s, e, gg, _ in spans if gg == g)
        body = body.replace("\\n\\ndef ", "\\n\\n\\ndef ").replace("\\n\\n@", "\\n\\n\\n@")
    '''
    assert old in s
    new = '''    parts, prev = [], None
        for s_, e, gg, node in spans:
            if gg != g:
                continue
            text = "".join(lines[s_:e]).rstrip("\\n") + "\\n"
            is_def = isinstance(node, ast.FunctionDef)
            if prev is not None:
                parts.append("" if not is_def and not prev else "\\n\\n")
            parts.append(text)
            prev = is_def
        body = "".join(parts)
    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    python3 /tmp/sdlc312/split.py . 2>/dev/null; sed -n 1,25p /tmp/sdlc312/updates.body.py; sed -n 25,50p /tmp/sdlc312/upstream.body.py
Exit: 0
Output:
    _PATH_RE = re.compile(
        r"(?P<root>\$\{CLAUDE_PLUGIN_ROOT\}\"?(?:/[^\s'\"`<>()]*)?)"
        r"|(?P<abs>(?<![\w./\\$}<>@-])(?:[A-Za-z]:[/\\]|~[/\\]|/)[^\s'\"`<>(),;]*)"
        r"|(?P<rel>(?<![\w./\\$}<>@-])[\w.-]+(?:[/\\][\w.-]+)+[/\\]?)"
    )
    # An scp-style remote, `user@host:path`, which names a host and a repo whether or not it is one
    # of this repo's remotes; the host dotted or not (`git@localhost:x/y`).
    _SCP_RE = re.compile(r"(?<![\w.-])[\w.-]+@[\w-]+(?:\.[\w-]+)*:[^\s'\"`<>(),;]*")
    # An `@name` in prose, which GitHub would turn into a notification; an email's `@` follows a word.
    _MENTION_RE = re.compile(r"(?<![\w`])@[A-Za-z0-9](?:[\w-]*[A-Za-z0-9])?")
    _TRAILER_RE = re.compile(r"\b(Sdlc-[A-Za-z-]+):[^\n]*")
    _SHA_RE = re.compile(r"\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b")
    _ISSUE_REF_RE = re.compile(r"(?<![\w&])#\d+\b")
    _REMOTE_RE = re.compile(r"[:/]([^/:\s]+)/([^/\s]+?)(?:\.git)?/?$")


    def upstream_tracker(home: Path):
        """The GitHub tracker, by path, whatever `archive.target` says: the plugin's repo is on
        GitHub however the host archives its own changes."""
        return sdlc._tracker_module("github").make(home, sdlc.load_config(home)[0])

### Call 19

Command:
    grep -n '# ------.* updates\|# ------.* CI on the base\|^def cli_upstream\|^def cli_update\|^def _tracked' /tmp/sdlc312/sdlc.cut.py
Exit: 0
Output:
    10940:# ---------------------------------------------------------------- updates
    11089:def cli_update(root: Path, home: Path, args) -> int:
    11093:# ---------------------------------------------------------------- CI on the base branch
    11153:def cli_upstream(root: Path, home: Path, args) -> int:
    11167:def _tracked(home: Path, rel: str) -> list[str]:

### Call 20

Command:
    sed -n 10936,10960p /tmp/sdlc312/sdlc.cut.py; echo .....; sed -n 11070,11166p /tmp/sdlc312/sdlc.cut.py
Exit: 0
Output:
        "upstream",
        "file a bug in the plugin on its own repo, as JSON: --render shows it, --send files it",
        exclusive(
            arg("--render", action="store_true", help="the title and body, built from the input file"),
            arg("--send", action="store_true", help="file the body --render showed under --key"),
        ),
        arg("--key", help="the key --render printed with the body the person saw"),
    )
    def cli_upstream(root: Path, home: Path, args) -> int:
        if args.send and not args.key:
            return _refused("--send files only the body --render showed: pass its --key")
        if args.send:
            out, code = upstream_send(root, args.key)
        elif args.render:
            out = upstream_render(root)
            code = 1 if "refusals" in out else 0
        else:
            out, code = upstream_info(root), 0
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return code

### Call 21

Command:
    cat > /tmp/sdlc312/assemble.py <<'PYEOF'
    import re, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    tmp = Path("/tmp/sdlc312")

    def strip_lead(body):
        ls = body.splitlines(keepends=True)
        while ls and ls[0].startswith("#"):
            ls.pop(0)
        return "".join(ls)

    BIND = '''
    `sdlc.py` loads this file by path, as it loads `closing.py`, and binds `sdlc` here to a live view
    of its own names right after: every name this code shares with the rest of the script ({shared})
    is read as `sdlc.<name>` when it runs, so a test's stand-in on the loaded `sdlc` module reaches
    it. `sdlc.py` calls this file's names as `{mod}.<name>` ({calls}), and the tests as
    `sdlc.{mod}.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated at load (a
    default argument, a module-level statement) may read it.

    The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives here
    when it is one of this job's named entries, or when only code here calls it; anything `sdlc.py`
    (or another module bound to it) also calls stays there.
    '''

    HEAD = {
    "updates": ('''"""updates — whether a newer release is out, and what this host runs to take it.

    The SessionStart hook in `hooks/hooks.json` runs `sdlc.py update --hook` (`cmd_update()`), which
    only advises: it prints one line or nothing, never updates, and is exit 0 whatever happens, a
    broken check included. The line is the release's, else setup's (`sdlc.setup_nudge()`). The check
    (`check_update()`) is one `git ls-remote` on the running manifest's `repository` and one
    `claude plugin list --json`, at most once in `UPDATE_EVERY` seconds, a day: the answer is cached in
    `sdlc-update.json` in the git common dir (`UPDATE_CACHE`), state like the main lock, never in a
    tree, and a failure is cached too, as `latest: null` with its reason, so it is retried tomorrow,
    not at every session. `status` reads only that cache (`update_nudge()`) and runs nothing. A plugin
    read in place from a clone (its root has `.git`, `sdlc.in_place()`) is never told to update, and is
    never checked. `update --installed` (`installed_check()`) is setup's restart check: no network, no
    cache. With no flag, `update_report()` is `/sdlc:update`'s JSON, the steps in the order they run.

    The readers of the plugin's installs (`release_source()`, `in_place()`, `plugin_installs()`, the
    one reader of `claude plugin list`, `most_specific()`) stay in `sdlc.py`, since `retro.py` and
    `upstream.py` read them too, as does `_checked_now()`, which the CI cache shares.
    ''', "`_ledger_dir`, `plugin_version`, `_older`, the install readers …",
    "`status` reads `update_nudge()`, `cli_update` runs `cmd_update()`",
    '''from __future__ import annotations

    import json
    import os
    import re
    import subprocess
    from contextlib import suppress
    from pathlib import Path
    '''),
    "ci_reading": ('''"""ci_reading — whether CI on the base branch's tip is red.

    Read through the tracker's optional `ci()`, never by core calling a service. The tip is the
    remote-tracking ref (`refs/remotes/<release.remote>/<git.base>`), the commit CI ran on. `status`
    names a red one under Problems (`ci_problem()`), ship's question says it, and the factory's
    landing makes it a signal. Each reading is cached in `sdlc-ci.json` in the git common dir
    (`CI_CACHE`), state like the update cache, never in a tree, keyed by the tip's branch and sha:
    `status` reaches the network at most once in `CI_EVERY` per tip, a landing (ship's preflight and
    question) once in `CI_FRESH`. A CI the tracker can't read is `unknown`, never red: no base branch,
    no tracking ref, no tracker, a tracker that reads no CI or can't run here, or one that raises,
    which is `unknown` with its reason, and nothing is cached for it. `CI_FAILED` is a copy of the
    GitHub tracker's `CI_RED`, pinned by `tests/test_base_ci.py`. The cache's write is a temp file and
    `os.replace`, as the update cache's.
    ''', "`_ledger_dir`, `_git`, `tracker`, `_checked_now`",
    "`status` reads `ci_problem()` of `base_ci()`, `preflight` and ship's question `base_ci()` and `_ci_red_at()`",
    '''from __future__ import annotations

    import json
    import os
    from contextlib import suppress
    from datetime import UTC, datetime
    from pathlib import Path
    '''),
    "upstream": ('''"""upstream — a bug in the plugin, filed from a host on the plugin's own repo.

    The repo is the one the running manifest's `repository` names (`sdlc.py upstream`), through the
    GitHub tracker whatever `archive.target` says (`upstream_tracker()`): core renders, the tracker
    sends, and core never calls `gh`. The body is built from an allowlist alone: the input's sections
    `UPSTREAM_FIELDS` names, each cut of the host's specifics (`_cut_host()`, from `host_specifics()`),
    and the diagnostics, versions and key names, never values, laid out by `upstream_body()`, never a
    template a host could override. A field still naming the host after the cut is left out, saying
    so. `/sdlc:bug` writes the person's words to `sdlc-upstream-input.md` (`UPSTREAM_INPUT`);
    `upstream --render` turns it into the exact title and body the WAIT shows, under a key that hashes
    both; `upstream --send` files only under the key that body was shown with, once: under the main
    lock it records `sending` before `gh` runs and `filed` after, in `sdlc-upstream.json`
    (`UPSTREAM_RECORD`), so a rerun prints the issue a send already filed, and one after a stopped send
    looks for the body's marker among the login's own issues first. Both files are in the git common
    dir, state like the main lock, so neither dirties a checkout. The body's first line opens with
    `<!-- sdlc:host-bug:` (`UPSTREAM_MARKER`), which `intake` reads to flag an issue `from_host`. An
    upstream number is never one of the host's own issue records (`recorded_issues()`): it is about an
    issue on another repo.
    ''', "`main_root`, `_git`, `_config_data`, `plugin_installs`, `closing` …",
    "`cli_upstream` runs `upstream_info()`, `upstream_render()` and `upstream_send()`, intake reads `UPSTREAM_MARKER`",
    '''from __future__ import annotations

    import hashlib
    import json
    import os
    import re
    import shutil
    import subprocess
    from contextlib import suppress
    from pathlib import Path
    '''),
    }

    for mod, (doc, shared, calls, imports) in HEAD.items():
        body = strip_lead((tmp / f"{mod}.body.py").read_text())
        text = doc + BIND.format(shared=shared, mod=mod, calls=calls) + '"""\n\n' + imports + \
            f"\nsdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file\n\n\n" + body
        (root / "scripts" / f"{mod}.py").write_text(text)
    PYEOF
    python3 /tmp/sdlc312/assemble.py . && cp /tmp/sdlc312/sdlc.cut.py scripts/sdlc.py && uv run --group dev ruff format scripts/updates.py scripts/ci_reading.py scripts/upstream.py scripts/sdlc.py && uv run --group dev ruff check scripts/ 2>&1 | tail -30
Exit: 0
Output:
    20 | …and binds `sdlc` here to a live view
    21 | …h the rest of the script (`main_root`, `_git`, `_config_data`, `plugin_installs`, `closing` …)
       |                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    22 | …n the loaded `sdlc` module reaches
    23 | …cli_upstream` runs `upstream_info()`, `upstream_render()` and `upstream_send()`, intake reads `UPSTREAM_MARKER`), and the tests as
       |

    E501 Line too long (191 > 100)
      --> scripts/upstream.py:23:101
       |
    21 | …script (`main_root`, `_git`, `_config_data`, `plugin_installs`, `closing` …)
    22 | …` module reaches
    23 | … `upstream_info()`, `upstream_render()` and `upstream_send()`, intake reads `UPSTREAM_MARKER`), and the tests as
       |                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    24 | …luated at load (a
    25 | …
       |

    Found 23 errors.
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 22

Command:
    uv run --group dev ruff check scripts/ --output-format concise 2>&1 | grep -v VIRTUAL_ENV
Exit: 0
Output:
    scripts/sdlc.py:9439:38: F821 Undefined name `CI_FRESH`
    scripts/sdlc.py:9582:32: F821 Undefined name `_ci_red_at`
    scripts/sdlc.py:9654:59: F821 Undefined name `base_ci`
    scripts/sdlc.py:9654:78: F821 Undefined name `CI_FRESH`
    scripts/sdlc.py:11068:12: F821 Undefined name `cmd_update`
    scripts/sdlc.py:11087:21: F821 Undefined name `upstream_send`
    scripts/sdlc.py:11089:15: F821 Undefined name `upstream_render`
    scripts/sdlc.py:11092:21: F821 Undefined name `upstream_info`
    scripts/sdlc.py:11697:14: F821 Undefined name `ci_problem`
    scripts/sdlc.py:11697:25: F821 Undefined name `base_ci`
    scripts/sdlc.py:11697:44: F821 Undefined name `CI_EVERY`
    scripts/sdlc.py:11791:19: F821 Undefined name `update_nudge`
    scripts/updates.py:20:101: E501 Line too long (152 > 100)
    scripts/updates.py:22:101: E501 Line too long (143 > 100)
    scripts/updates.py:119:19: F821 Undefined name `datetime`
    scripts/updates.py:122:11: F821 Undefined name `datetime`
    scripts/updates.py:122:24: F821 Undefined name `UTC`
    scripts/upstream.py:21:101: E501 Line too long (155 > 100)
    scripts/upstream.py:23:101: E501 Line too long (191 > 100)
    Found 23 errors.

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    def rep(old, new, n=1):
        global s
        c = s.count(old)
        assert c == n, (old, c)
        s = s.replace(old, new)
    rep('.startswith(UPSTREAM_MARKER)', '.startswith(upstream.UPSTREAM_MARKER)')
    rep('base_ci(home, cfg, CI_FRESH)', 'ci_reading.base_ci(home, cfg, ci_reading.CI_FRESH)', 2)
    rep('{_ci_red_at(ci)}', '{ci_reading._ci_red_at(ci)}')
    rep('    return cmd_update(root, home,', '    return updates.cmd_update(root, home,')
    rep('out, code = upstream_send(root, args.key)', 'out, code = upstream.upstream_send(root, args.key)')
    rep('out = upstream_render(root)', 'out = upstream.upstream_render(root)')
    rep('out, code = upstream_info(root), 0', 'out, code = upstream.upstream_info(root), 0')
    rep('update_nudge(root)', 'updates.update_nudge(root)')
    p.write_text(s)
    EOF
    grep -n 'ci_problem(base_ci' -B1 -A2 scripts/sdlc.py; grep -n '^closing = _load_closing()' scripts/sdlc.py; sed -n 10935,10950p scripts/sdlc.py; grep -n '# ------.* CI on the base' -A3 scripts/sdlc.py
Exit: 0
Output:
            return line if drift_pending(drift(root)) else None
        except (OSError, ValueError):  # it can't tell: the line stays, never a crash
            return line


    # ---------------------------------------------------------------- updates
    UPDATE_TIMEOUT = 10  # seconds, for `git ls-remote` and for `claude plugin list`, each
    # The plugins one release carries, in the order their steps run, and the marketplace they're from.
    UPDATE_PLUGINS = ("sdlc", "sdlc-factory")
    UPDATE_MARKETPLACE = "sdlc"
    # Least specific first: the order steps run in, and the reverse of which install wins.
    SCOPE_ORDER = ("user", "project", "local")


    def release_source() -> str | None:
        """The running manifest's `repository`, where releases are tagged; None when it names none."""
    11071:# ---------------------------------------------------------------- CI on the base branch
    11072-
    11073-
    11074-@command(

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    def rep(old, new, n=1):
        global s
        c = s.count(old)
        assert c == n, (old, c)
        s = s.replace(old, new)
    rep('    if ci := ci_problem(base_ci(home, cfg, CI_EVERY), cfg["release"]["remote"]):',
        '    reading = ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY)\n'
        '    if ci := ci_reading.ci_problem(reading, cfg["release"]["remote"]):')
    rep('''# ---------------------------------------------------------------- updates
    UPDATE_TIMEOUT''', '''# ---------------------------------------------------------------- the plugin's installs
    #
    # Where releases are tagged, whether the running copy is read in place, and the installs
    # `claude plugin list` reports: read by the update check (`scripts/updates.py`), upstream bugs
    # (`scripts/upstream.py`) and the retrospective, so they stay here, where each reads them.
    UPDATE_TIMEOUT''')
    rep('''# ---------------------------------------------------------------- CI on the base branch


    @command(
        "upstream",''', '''@command(
        "upstream",''')
    rep('''closing = _load_closing()
    ''', '''closing = _load_closing()


    def _load_updates():
        """`scripts/updates.py`, the update check, bound like closing: apart so a change to it reads
        that file alone."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_updates", PLUGIN_DIR / "scripts" / "updates.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())
        return mod


    updates = _load_updates()


    def _load_ci_reading():
        """`scripts/ci_reading.py`, the base branch's CI reading, bound like closing. Not `ci.py`:
        `ci` is a local name where `status` and ship's question read it."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_ci_reading", PLUGIN_DIR / "scripts" / "ci_reading.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())
        return mod


    ci_reading = _load_ci_reading()


    def _load_upstream():
        """`scripts/upstream.py`, a bug in the plugin filed on its own repo, bound like closing."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_upstream", PLUGIN_DIR / "scripts" / "upstream.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())
        return mod


    upstream = _load_upstream()
    ''')
    p.write_text(s)

    # updates: datetime import
    p = Path("scripts/updates.py"); s = p.read_text()
    rep('from contextlib import suppress\nfrom pathlib', 'from contextlib import suppress\nfrom datetime import UTC, datetime\nfrom pathlib')
    p.write_text(s)

    # upstream: R4
    p = Path("scripts/upstream.py"); s = p.read_text()
    i = s.index("UPSTREAM_COMMON = ")
    print(s[i-200:i+200])
    EOF
Exit: 0
Output:
    T_OUT_NOTE = "*Left out: it named the host.*"
    # Names every host has, which say nothing about this one: skipped as a branch or a config value,
    # never as the host's own folder, remote, owner or user.
    UPSTREAM_COMMON = {
        sdlc.DEFAULT_TRUNK,
        "master",
        "origin",
        "head",
        "none",
        "github",
        "local",
        "command",
    }
    UPSTREAM_GENERIC = ("<branch>", "<config>")  # the placehold

### Call 25

Command:
    n=$(grep -n 'reading = ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY)' scripts/sdlc.py | cut -d: -f1) && awk -v n=$n 'NR>=n-60 && NR<=n+3' scripts/sdlc.py | grep -n 'reading\|^def \|    def ' ; python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/upstream.py"); s = p.read_text()
    old = '''# Names every host has, which say nothing about this one: skipped as a branch or a config value,
    # never as the host's own folder, remote, owner or user.
    UPSTREAM_COMMON = {
        sdlc.DEFAULT_TRUNK,
        "master",
        "origin",
        "head",
        "none",
        "github",
        "local",
        "command",
    }
    '''
    new = '''# Names every host has, which say nothing about this one: skipped as a branch or a config value,
    # never as the host's own folder, remote, owner or user. `sdlc.DEFAULT_TRUNK` is one too, joined
    # when `host_specifics()` runs, since `sdlc` is unbound while this file loads.
    UPSTREAM_COMMON = {"master", "origin", "head", "none", "github", "local", "command"}
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        common = placeholder in UPSTREAM_GENERIC and text.casefold() in UPSTREAM_COMMON
    '''
    new = '''        common = placeholder in UPSTREAM_GENERIC and text.casefold() in {
                sdlc.DEFAULT_TRUNK,
                *UPSTREAM_COMMON,
            }
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    30:def cli_status(root: Path, home: Path, args) -> int:
    61:    reading = ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY)
    62:    if ci := ci_reading.ci_problem(reading, cfg["release"]["remote"]):

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    old = '''    reading = ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY)
        if ci := ci_reading.ci_problem(reading, cfg["release"]["remote"]):'''
    new = '''    found = ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY)
        if ci := ci_reading.ci_problem(found, cfg["release"]["remote"]):'''
    assert s.count(old) == 1
    i = s.index(old)
    fn = s.rfind("\ndef ", 0, i); end = s.find("\ndef ", i)
    assert "found" not in s[fn:end].replace(old, ""), "found is taken"
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/ >/dev/null 2>&1; uv run --group dev ruff check scripts/ --output-format concise 2>&1 | grep -v VIRTUAL_ENV
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 10, in <module>
    AssertionError: found is taken
    scripts/ci_reading.py:16:101: E501 Line too long (136 > 100)
    scripts/ci_reading.py:18:101: E501 Line too long (189 > 100)
    scripts/sdlc.py:9701:101: E501 Line too long (109 > 100)
    scripts/updates.py:20:101: E501 Line too long (152 > 100)
    scripts/updates.py:22:101: E501 Line too long (143 > 100)
    scripts/upstream.py:21:101: E501 Line too long (155 > 100)
    scripts/upstream.py:23:101: E501 Line too long (191 > 100)
    Found 7 errors.
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 27

Command:
    python3 - <<'EOF'
    import ast
    from pathlib import Path
    s = Path("scripts/sdlc.py").read_text()
    t = ast.parse(s)
    for n in t.body:
        if isinstance(n, ast.FunctionDef) and n.lineno < 11745 and n.end_lineno > 11745:
            pass
    i = s.index("reading = ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY)")
    line = s[:i].count("\n") + 1
    for n in t.body:
        if isinstance(n, ast.FunctionDef) and n.lineno <= line <= n.end_lineno:
            print(n.name, n.lineno, n.end_lineno, [x.lineno for x in ast.walk(n) if isinstance(x, ast.Name) and x.id == "reading"])
    EOF
    sed -n 9695,9705p scripts/sdlc.py
Exit: 0
Output:
    cli_status 11716 11845 [11747, 11781, 11808, 11748, 11792, 11794, 11798, 11800, 11801, 11801, 11802, 11813, 11791, 11795, 11797, 11797, 11814]
        risk = found_risk or {"sensitive": [], "irreversible": []}
        passes = _passes_said(_passes_report(root, path, found_risk), found["passes"])
        question, why = ship_question(
            f"{rel}/{path.name}", load_change(path, home).get("closes") or [],
            cfg["archive"]["target"], context, nits, closing, split, f"{rel}/inbox.md", bugs,
            risk["sensitive"], bool(risk["irreversible"]), found["fresh"], found["entries"],
            found["cases"], conflicts_resolved(path), passes, ci_reading.base_ci(home, cfg, ci_reading.CI_FRESH),
            question_rounds(review_rounds_of(root, path.name), found["entries"]),
            [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
        )  # fmt: skip
        if question is None:

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    reading = ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY)
        if ci := ci_reading.ci_problem(reading, cfg["release"]["remote"]):''',
    '''    if ci := ci_reading.ci_problem(
            ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]
        ):''')
    rep('''        found["cases"], conflicts_resolved(path), passes, ci_reading.base_ci(home, cfg, ci_reading.CI_FRESH),
    ''', '''        found["cases"], conflicts_resolved(path), passes,
            ci_reading.base_ci(home, cfg, ci_reading.CI_FRESH),
    ''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/ 2>&1 | grep -v VIRTUAL; uv run --group dev ruff check scripts/ --output-format concise 2>&1 | grep -v VIRTUAL_ENV; sed -n 1,40p scripts/updates.py
Exit: 0
Output:
    is read as `sdlc.<name>` when it runs, so a test's stand-in on the loaded `sdlc` module reaches
    it. `sdlc.py` calls this file's names as `updates.<name>` (`status` reads `update_nudge()`, `cli_update` runs `cmd_update()`), and the tests as
    `sdlc.updates.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated at load (a
    default argument, a module-level statement) may read it.

    The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives here
    when it is one of this job's named entries, or when only code here calls it; anything `sdlc.py`
    (or another module bound to it) also calls stays there.
    """

    from __future__ import annotations

    import json
    import os
    import re
    import subprocess
    from contextlib import suppress
    from datetime import UTC, datetime
    from pathlib import Path
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 29

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    for mod in ("updates", "ci_reading", "upstream"):
        p = Path(f"scripts/{mod}.py"); s = p.read_text()
        start = s.index("`sdlc.py` loads this file by path")
        end = s.index("\n\n", start)
        para = " ".join(s[start:end].split())
        s = s[:start] + textwrap.fill(para, width=99, break_long_words=False, break_on_hyphens=False) + s[end:]
        p.write_text(s)
    EOF
    uv run --group dev ruff check scripts/ --output-format concise 2>&1 | grep -v VIRTUAL_ENV; uv run --group dev ruff format --check scripts/ 2>&1 | grep -v VIRTUAL
Exit: 0
Output:
    All checks passed!
    12 files already formatted

### Call 30

Command:
    cat > /tmp/sdlc312/refs.py <<'EOF'
    """One-off: in the three suites, `sdlc.<moved>` becomes `sdlc.<module>.<moved>`, and a
    monkeypatch's `(sdlc, "<moved>"` becomes `(sdlc.<module>, "<moved>"`."""
    import ast, re, sys
    from pathlib import Path
    root = Path(sys.argv[1])
    mods = {}
    for m in ("updates", "ci_reading", "upstream"):
        t = ast.parse((root / "scripts" / f"{m}.py").read_text())
        for n in t.body:
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                mods[n.name] = m
            elif isinstance(n, ast.Assign):
                for tg in n.targets:
                    if isinstance(tg, ast.Name):
                        mods[tg.id] = m
    for f in ("test_update.py", "test_base_ci.py", "test_upstream.py"):
        p = root / "tests" / f; s = p.read_text()
        s = re.sub(r"(?<![\w.])sdlc\.(\w+)\b", lambda x: f"sdlc.{mods[x[1]]}.{x[1]}" if x[1] in mods else x[0], s)
        s = re.sub(r"\(sdlc, \"(\w+)\"", lambda x: f'(sdlc.{mods[x[1]]}, "{x[1]}"' if x[1] in mods else x[0], s)
        p.write_text(s)
    EOF
    python3 /tmp/sdlc312/refs.py . && uv run --group dev ruff format tests/ 2>&1 | grep -v VIRTUAL; uv run --group dev ruff check tests/ --output-format concise 2>&1 | grep -v VIRTUAL; git diff --stat -- tests/
Exit: 0
Output:
    3 files reformatted, 137 files left unchanged
    All checks passed!
     tests/test_base_ci.py     |  52 +++++++++-------
     tests/test_modules.py     | 156 +++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_sdlc.py        |  25 +++++++-
     tests/test_update.py      |  57 +++++++++--------
     tests/test_upstream.py    | 106 +++++++++++++++++--------------
     tests/test_windows.py     |  11 ++++
     tests/test_work_folder.py |   3 +
     7 files changed, 309 insertions(+), 101 deletions(-)
    [This command modified 2 files you've previously read: tests/test_upstream.py, tests/test_base_ci.py. Call Read before editing.]

### Call 31

Command:
    uv run --group dev pytest -q -n 4 tests/test_update.py tests/test_base_ci.py tests/test_upstream.py tests/test_modules.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py::test_the_source_guards_reach_the_new_modules tests/test_sdlc.py::test_core_never_calls_gh_itself tests/test_sdlc.py::test_no_git_call_names_main_itself 2>&1 | tail -25
Exit: 0
Output:
        def test_the_docs_point_to_the_new_modules() -> None:
            """312 R12: AGENTS.md's *Modules loaded by path* names the three modules, and AGENTS.md
            names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
            row for each."""
            agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
            para = agents[agents.index("**Modules loaded by path.**") :]
            para = para[: para.index("\n\n")]
            script = _tree(SDLC_PY)
            layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
            for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                                 ("upstream", UPSTREAM_PY)):  # fmt: skip
    >           assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
    E           AssertionError: *Modules loaded by path* doesn't name updates.py
    E           assert 'updates.py' in "**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `metrics.py`, `indicators.py`,\n`factory_records.py...k's or the landing's, or only code there calls it (`tests/test_modules.py`). Each\nm
    E            +  where 'updates.py' = PosixPath('<path-to-clone>/.claude/worktrees/312-split-sdlc-py/scripts/updates.py').name

    tests/test_modules.py:478: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_docs_point_to_the_new_modules - Assert...
    1 failed, 455 passed in 28.09s

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `metrics.py`, `indicators.py`,
    `factory_records.py` and the trackers are loaded by path, never imported: `uv run --script` and the
    tests put different directories on `sys.path`. `retro.py`, `board.py` and `closing.py` are bound to
    a live view of `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's stand-in
    reaches them; `board.py` loads only when `board` runs.''',
    '''**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    `upstream.py`, `metrics.py`, `indicators.py`, `factory_records.py` and the trackers are loaded by
    path, never imported: `uv run --script` and the tests put different directories on `sys.path`.
    `retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    branch's CI) and `upstream.py` (a bug filed on the plugin's repo) are bound to a live view of
    `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's stand-in reaches them;
    `board.py` loads only when `board` runs.''')
    rep('''names it, or, the GitHub one alone, by `upstream` (`upstream_tracker()`), to file a host's bug in''',
    '''names it, or, the GitHub one alone, by `upstream` (`scripts/upstream.py`), to file a host's bug in''')
    rep('''the release's, else setup's (`setup_nudge()`). The check (`check_update()`) is one''',
    '''the release's, else setup's (`setup_nudge()`). The check (`scripts/updates.py`) is one''')
    p.write_text(s)

    p = Path("docs/CONTRIBUTING.md"); s = p.read_text()
    rep('''reviewed in depth |
    ''', '''reviewed in depth |
    | `scripts/updates.py` | the update check, the session-start hook's line and `update`'s steps, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    | `scripts/ci_reading.py` | CI on the base branch's tip, read through the tracker and cached, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    | `scripts/upstream.py` | a host's bug in the plugin, rendered from an allowlist and filed on the plugin's repo, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    ''')
    p.write_text(s)
    EOF
    grep -n 'reviewed in depth |' docs/CONTRIBUTING.md; uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_new_modules tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read 2>&1 | tail -3
Exit: 0
Output:
    221:| `scripts/closing.py` | close, the push and the main lock, loaded by `sdlc.py` like `retro.py`; apart so `[review] sensitive` names them, and a change touching it is reviewed in depth |
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.42s

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 312 2>&1 | tail -30
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/312-split-sdlc-py/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 34

Command:
    ls -t .sdlc/work/312-split-sdlc-py/ .sdlc/work/312-split-sdlc-py/build 2>/dev/null; git status --short
Exit: 0
Output:
    .sdlc/work/312-split-sdlc-py/:
    plan.md
    runs
    intent.md
    spec.md
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M scripts/sdlc.py
     M tests/test_base_ci.py
     M tests/test_modules.py
     M tests/test_sdlc.py
     M tests/test_update.py
     M tests/test_upstream.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/312-split-sdlc-py/
    ?? scripts/ci_reading.py
    ?? scripts/updates.py
    ?? scripts/upstream.py

### Call 35

Command:
    head -30 check.sh | grep -n 'set -\|pytest\|validate'
Exit: 0
Output:
    4:set -euo pipefail
    9:# No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    10:# tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    13:# machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    14:uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}"
    15:# The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    17:claude plugin validate --strict .
    18:claude plugin validate --strict plugins/factory

### Call 36

Command:
    git merge-base HEAD main && git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py && git show "$(git merge-base HEAD main)":scripts/sdlc.py | wc -l && wc -l scripts/sdlc.py scripts/updates.py scripts/ci_reading.py scripts/upstream.py
Exit: 0
Output:
    b7b6a5cc24af5b63a069587d893ac5983530b6ab
    65	807	scripts/sdlc.py
       12631
       11889 scripts/sdlc.py
         267 scripts/updates.py
         142 scripts/ci_reading.py
         500 scripts/upstream.py
       12798 total

### Call 37

Command:
    cat > /tmp/sdlc312/verify.sh <<'EOF'
    #!/usr/bin/env bash
    # The spec's Verification for R7, R8 (both) and R14; prints nothing and exits 0 when each holds.
    set -euo pipefail
    base=$(git merge-base HEAD main)
    d=$(git diff -U0 "$base" -- tests/test_update.py tests/test_base_ci.py tests/test_upstream.py | grep -E '^[-+][^-+]' | sed -E 's/sdlc\.(updates|ci_reading|upstream)\b/sdlc/g')
    r7=$(diff <(printf '%s\n' "$d" | grep '^-' | cut -c2- | tr -d ' \n(),') <(printf '%s\n' "$d" | grep '^+' | cut -c2- | tr -d ' \n(),') || true)
    [ -z "$r7" ] || { echo "R7: $r7"; exit 1; }
    # R8 at HEAD would miss the uncommitted tree, so the tip is the working tree here.
    r8=$(comm -23 <(git grep -h -E '^\s*def test_\w+' "$base" -- tests/ | sed -E 's/^\s*def (test_\w+).*/\1/' | sort -u) <(grep -rhE '^\s*def test_\w+' tests/ | sed -E 's/^\s*def (test_\w+).*/\1/' | sort -u))
    [ -z "$r8" ] || { echo "R8 removed: $r8"; exit 1; }
    if git diff "$base" -- tests/ | grep -E '^\+.*(mark\.skip|pytest\.skip|mark\.xfail)'; then echo "R8 skip"; exit 1; fi
    git diff --quiet "$base" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/ || { echo R14; exit 1; }
    EOF
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py && bash /tmp/sdlc312/verify.sh
Exit: 1
Output:
    R7: 1c1
    < assertsetsdlc.CI_FAILED==setgithub.CI_REDgot=sdlc.base_ciroot_cfgrootsdlc.CI_EVERYassertnotroot/".git"/sdlc.CI_CACHE.exists"nothingreadnothingcached"got=sdlc.base_cirootcfgsdlc.CI_EVERYfirst=sdlc.base_ciroot_cfgrootsdlc.CI_EVERYcache=root
    \ No newline at end of file
    ---
    > assertsetsdlc.ci_reading.CI_FAILED==setgithub.CI_REDgot=sdlc.ci_reading.base_ciroot_cfgrootsdlc.ci_reading.CI_EVERYassertnotroot/".git"/sdlc.ci_reading.CI_CACHE.exists"nothingreadnothingcached"got=sdlc.ci_reading.base_cirootcfgsdlc.ci_rea
    \ No newline at end of file

### Call 38

Command:
    cd /tmp/sdlc312 && python3 - <<'EOF'
    from pathlib import Path
    p = Path("verify.sh"); s = p.read_text()
    s = s.replace(r"s/sdlc\.(updates|ci_reading|upstream)\b/sdlc/g", r"s/sdlc\.(updates|ci_reading|upstream)\./sdlc./g")
    s = s.replace(r"'^\s*def test_\w+'", r"'^[[:space:]]*def test_[[:alnum:]_]+'")
    s = s.replace(r"'s/^\s*def (test_\w+).*/\1/'", r"'s/^[[:space:]]*def (test_[[:alnum:]_]+).*/\1/'")
    p.write_text(s)
    EOF
    grep -n 'sed\|grep -rh\|git grep' verify.sh; cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py && bash /tmp/sdlc312/verify.sh
Exit: 1
Output:
    5:d=$(git diff -U0 "$base" -- tests/test_update.py tests/test_base_ci.py tests/test_upstream.py | grep -E '^[-+][^-+]' | sed -E 's/sdlc\.(updates|ci_reading|upstream)\./sdlc./g')
    9:r8=$(comm -23 <(git grep -h -E '^[[:space:]]*def test_[[:alnum:]_]+' "$base" -- tests/ | sed -E 's/^[[:space:]]*def (test_[[:alnum:]_]+).*/\1/' | sort -u) <(grep -rhE '^[[:space:]]*def test_[[:alnum:]_]+' tests/ | sed -E 's/^[[:space:]]*d
    R7: 1c1
    < assertsetsdlc.CI_FAILED==setgithub.CI_REDgot=sdlc.base_ciroot_cfgrootsdlc.CI_EVERYassertnotroot/".git"/sdlc.CI_CACHE.exists"nothingreadnothingcached"got=sdlc.base_cirootcfgsdlc.CI_EVERYfirst=sdlc.base_ciroot_cfgrootsdlc.CI_EVERYcache=root
    \ No newline at end of file
    ---
    > assertsetsdlc.CI_FAILED==setgithub.CI_REDgot=sdlc.base_ciroot_cfgrootsdlc.CI_EVERYassertnotroot/".git"/sdlc.CI_CACHE.exists"nothingreadnothingcached"got=sdlc.base_cirootcfgsdlc.CI_EVERYfirst=sdlc.base_ciroot_cfgrootsdlc.CI_EVERYcache=root
    \ No newline at end of file

### Call 39

Command:
    cd /tmp/sdlc312 && python3 - <<'EOF'
    from pathlib import Path
    p = Path("verify.sh"); s = p.read_text()
    s = s.replace(r"s/sdlc\.(updates|ci_reading|upstream)\./sdlc./g", r"s/sdlc\.(updates|ci_reading|upstream)([.,])/sdlc\2/g")
    p.write_text(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/312-split-sdlc-py && bash /tmp/sdlc312/verify.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 40

Command:
    cat > .sdlc/work/312-split-sdlc-py/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## sdlc.py is at least 600 lines smaller (R13)

    Only putting the moved code back would bring the net deletions under 600.

    ```sh
    git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py | awk '{ exit !($2 - $1 >= 600) }'
    ```

    ## Nothing outside the scripts, the tests and the two docs changed (R14)

    Only an edit to one of these paths, which the change never makes, could fail it.

    ```sh
    git diff --quiet "$(git merge-base HEAD main)" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/
    ```
    EOF
    cat > .sdlc/work/312-split-sdlc-py/notes.md <<'EOF'
    # Notes

    ## Size (R13)

    - `scripts/sdlc.py`: 12,631 lines at the base (b7b6a5cc), 11,889 after: `git diff --numstat`
      shows 807 deleted and 65 added, a net 742 lines smaller.
    - The new modules: `scripts/updates.py` 267 lines, `scripts/ci_reading.py` 142,
      `scripts/upstream.py` 500, each with its docstring.

    ## Where the line fell (R6)

    - `_checked_now()` stays in `sdlc.py`: both `updates.py` and `ci_reading.py` call it, so it is
      shared, by the rule `test_the_line_between_script_and_module_holds` holds. It isn't among R1's
      or R2's names, so nothing named moved or stayed against the spec.
    - The install readers stay under a comment of their own, "the plugin's installs", in `sdlc.py`.

    ## The spec's Verification on macOS

    - The R7 pipeline's `sed -E 's/…\b/…/'` and R8's `\s` and `\w` are GNU `sed` forms; macOS's BSD
      `sed` doesn't read them, so the R7 pipeline printed every line. Run with the same patterns
      written for either `sed` (`sdlc\.(updates|ci_reading|upstream)([.,])` → `sdlc\2`, the `,` for
      the monkeypatch target the spec allows, and `[[:space:]]`, `[[:alnum:]_]`), each printed nothing.
      R8's tip is the working tree here, since the change is uncommitted.

    - [ ] The spec's Verification pipelines could be written for BSD `sed` too.
    EOF
    sh -c 'git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py | awk "{ exit !(\$2 - \$1 >= 600) }"' && echo ok13 && git diff --quiet "$(git merge-base HEAD main)" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/ && echo ok14
Exit: 0
Output:
    ok13
    ok14

### Call 41

Command:
    uv run --quiet --script scripts/sdlc.py update --installed && uv run --quiet --script scripts/sdlc.py upstream && uv run --quiet --script scripts/sdlc.py status --json > /dev/null
Exit: 0
Output:
    {
      "running": "1.13.0",
      "installed": null,
      "scope": null,
      "restart_first": null,
      "reason": "the plugin is read in place from a clone: its version is whatever the checkout holds"
    }
    {
      "available": false,
      "why": "this is the plugin's own repo: file the bug here, with /sdlc:bug",
      "own_repo": true,
      "repo": "faeldon/sdlc",
      "login": null,
      "input": "<path-to-clone>/.git/sdlc-upstream-input.md",
      "new_issue_url": "https://github.com/faeldon/sdlc/issues/new"
    }

### Call 42

Command:
    uv run --group dev pytest -q -n 4 tests/test_update.py tests/test_base_ci.py tests/test_upstream.py tests/test_modules.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py::test_the_source_guards_reach_the_new_modules
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 64%]
    ........................................................................ [ 81%]
    ........................................................................ [ 97%]
    ............                                                             [100%]
    444 passed in 85.66s (0:01:25)

## Run 2

Session: 4838e8e7-806b-4f3c-a441-4a74f420eb07
Task: mend

### Call 1

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 312
Exit: 0
Output:
    312-split-sdlc-py: waiting for a gate slot (1 of 1 in use)
    312-split-sdlc-py: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    312-split-sdlc-py: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 359s)
    Command did not complete within its 600s timeout and was moved to the background (ID: bjozzkpva). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-312-split-sdlc-py/4838e8e7-806b-

### Call 2

Command:
    bash /tmp/sdlc312/verify.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py
Exit: 0
Output:
    65	807	scripts/sdlc.py

### Call 4

Command:
    wc -l scripts/sdlc.py scripts/updates.py scripts/ci_reading.py scripts/upstream.py
Exit: 0
Output:
       11889 scripts/sdlc.py
         267 scripts/updates.py
         142 scripts/ci_reading.py
         500 scripts/upstream.py
       12798 total

### Call 5

Command:
    sh -c 'git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py | awk "{ exit !(\$2 - \$1 >= 600) }"'
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    git diff --quiet "$(git merge-base HEAD main)" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-312-split-sdlc-py/4838e8e7-806b-4f3c-a441-4a74f420eb07/tasks/bjozzkpva.output; for i in $(seq 115); do grep -q 'Validation passed\|failed\|error' "$f" && break; sleep 5; done; grep -E 'passed|failed|Validation' "$f" | tail -5
Exit: 0
Output:
    All checks passed!

### Call 8

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-312-split-sdlc-py/4838e8e7-806b-4f3c-a441-4a74f420eb07/tasks/bjozzkpva.output; for i in $(seq 110); do grep -q 'Validation passed\|[0-9] failed' "$f" && break; sleep 5; done; grep -E ' passed| failed|Validation' "$f" | tail -5
Exit: 0
Output:
    All checks passed!

### Call 9

Command:
    uv run --group dev ruff check scripts/ tests/ && uv run --group dev ruff format --check scripts/ tests/
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    152 files already formatted

### Call 10

Command:
    uv run --group dev pytest -q -n 4 tests/test_update.py tests/test_base_ci.py tests/test_upstream.py tests/test_modules.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py::test_the_source_guards_reach_the_new_modules
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 64%]
    ........................................................................ [ 81%]
    ........................................................................ [ 97%]
    ............                                                             [100%]
    444 passed in 60.43s (0:01:00)

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py update --installed && uv run --quiet --script scripts/sdlc.py upstream && uv run --quiet --script scripts/sdlc.py status --json
Exit: 0
Output:
    {
      "running": "1.13.0",
      "installed": null,
      "scope": null,
      "restart_first": null,
      "reason": "the plugin is read in place from a clone: its version is whatever the checkout holds"
    }
    {
      "available": false,
      "why": "this is the plugin's own repo: file the bug here, with /sdlc:bug",
      "own_repo": true,
      "repo": "faeldon/sdlc",
      "login": null,
      "input": "<path-to-clone>/.git/sdlc-upstream-input.md",
      "new_issue_url": "https://github.com/faeldon/sdlc/issues/new"
    }
    {"next_up": {"items": [{"rule": "nits", "label": "nits", "title": "[docs] 1 open, cost S", "id": null, "kind": "nit", "theme": "docs", "age_days": 1, "command": "/sdlc:intent pay down the [docs] nits", "group": "ready"}, {"rule": "nits", "l

