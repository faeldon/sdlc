# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4922d560-515c-49e9-abf6-778f798b6531
Task: build

### Call 1

Command:
    ls .sdlc/work/706-*/ && cat .sdlc/work/706-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - No test is deleted for being red: what it proved for a file register is still proved.
    - The workflow keeps `permissions: contents: read` and gains no token or secret.
    - The fix works on Linux and Windows runners alike, and with `gh` not installed.

    ## Open questions

    - None.

    ## Approach

    In `tests/test_nits.py`, make `test_this_repos_register_reads_clean` read the register's backend
    from this repo's config first. With a file register it runs as now. With the register on GitHub
    issues it reads nothing from GitHub: it skips with a reason saying entries are checked when they
    are filed (`inbox-commit`'s `entry_problems()`), or asserts only what can be read offline. Look for
    any other test that reads this repo's live register the same way and treat it alike. Prove it by
    running the test with `gh` off `PATH` and `GH_TOKEN` unset.
    ?? .sdlc/work/
    1177263a Move the register to GitHub issues
    430de1b6 Retrospective 2026-12-30
    7584120e Release 2.4.0

### Call 2

Command:
    grep -n "this_repos_register\|ROOT" tests/test_nits.py | head -30; grep -rn "nit_entries(ROOT\|inbox_entries(ROOT\|register_of(ROOT\|entries(ROOT" tests/ | head; cat .sdlc/config.toml | grep -n -A3 register; grep -n "def register_of\|def register_backend\|def nit_entries" -A12 scripts/sdlc.py | head -60
Exit: 0
Stages: 0 0
Output:
    --
    12066:def register_backend(root: Path) -> tuple[str, str | None]:
    12067-    """The base branch's `[register] backend`, and why it can't stand there, or None."""
    12068-    cfg = base_config(root)
    12069-    return cfg["register"]["backend"], backend_problem(cfg)
    12070-
    12071-
    12072:def register_of(root: Path):
    12073-    """The backend that holds the register of the repo `root` is in, with the four calls
    12074-    `scripts/register_file.py`'s docstring gives: the one place one is chosen. The file, unless
    12075-    the base branch says `issues` with the GitHub tracker; one that says `issues` without it reads
    12076-    nothing and writes nothing (`_Unreadable`)."""
    12077-    backend, why = register_backend(root)
    12078-    if why:
    12079-        return _Unreadable(why)
    12080-    return register_github if backend == "issues" else register_file
    12081-
    12082-
    12083-def leftover_register(root: Path) -> str | None:
    12084-    """With the register on issues, what the base branch's `.sdlc/work/inbox.md` still holds, as

### Call 3

Command:
    sed -n 1,30p tests/test_nits.py; sed -n 195,215p tests/test_nits.py; grep -rln "inbox_entries\|register_of\|nit_entries\|cmd_entries\|\"entries\"" tests/ | xargs grep -n "ROOT\b" | grep -v "ROOT /\|ROOT = \|parents\[" | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    tests/test_skills.py:23:PLUGINS = {"sdlc": ROOT, "sdlc-factory": FACTORY}
    tests/test_skills.py:515:    script = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'
    tests/test_skills.py:551:        assert f'uv run --quiet --script "${{CLAUDE_PLUGIN_ROOT}}"/scripts/{script}' in ln, ln
    tests/test_skills.py:765:    script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN>'
    tests/test_skills.py:803:RECORD_SCRIPT = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'
    tests/test_skills.py:1084:        assert found is None, f"{path.relative_to(ROOT)} still says {found.group(0)!r}"
    tests/test_skills.py:1211:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)',
    tests/test_skills.py:1212:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro *)',
    tests/test_skills.py:1213:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)',
    tests/test_skills.py:1214:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)',
    tests/test_skills.py:1215:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)',
    tests/test_skills.py:1361:    run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py upstream'
    tests/test_skills.py:1452:    run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries'
    tests/test_skills.py:1478:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)',
    tests/test_skills.py:1479:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)',
    tests/test_skills.py:1480:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)',
    tests/test_skills.py:1481:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)',
    tests/test_skills.py:1482:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groom *)',
    tests/test_skills.py:1490:    script = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'
    tests/test_skills.py:1534:    rule = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groom *)'

### Call 4

Command:
    grep -rn "inbox.md\|\"entries\"\|'entries'" tests/*.py | grep -i "ROOT\b\|REPO\b\|parents" | head; grep -n "def base_config" -A15 scripts/sdlc.py | head -25
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py:2035:    (root / ".sdlc" / "work" / "inbox.md").write_text(f"# Inbox\n\n{text}", encoding="utf-8")
    tests/test_archive.py:2037:        _git(root, "add", ".sdlc/work/inbox.md")
    tests/test_archive.py:2140:    _git(root, "add", ".sdlc/work/inbox.md")
    tests/test_archive.py:2142:    text = (root / ".sdlc" / "work" / "inbox.md").read_text()
    12040:def base_config(root: Path) -> dict:
    12041-    """The settings the base branch's commit holds (`_config_at()`), over the defaults; the
    12042-    defaults with no base branch, or a config there that won't parse. What decides where the
    12043-    register is, so a change can't switch its own.
    12044-
    12045-    Read once a process (`_BASE_CONFIGS`): the many readers of one command ask git once, and a
    12046-    command whose own step moves the base branch (close's merge) keeps the register it began
    12047-    with. The board, which outlives commands, empties it at each reading."""
    12048-    home = main_root(root)
    12049-    trunk = load_config(home)[0]["git"]["base"]
    12050-    key = (home.resolve(), trunk)
    12051-    if key not in _BASE_CONFIGS:
    12052-        cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    12053-        # One `show`: no branch and no config there are both the defaults, as `_config_at()` has.
    12054-        text = _git(home, "show", f"refs/heads/{trunk}:{HOST_DIR}/config.toml") if trunk else None
    12055-        try:

### Call 5

Command:
    mkdir -p /tmp/706-nogh && printf '#!/bin/sh\necho "gh: not logged in" >&2\nexit 4\n' > /tmp/706-nogh/gh && chmod +x /tmp/706-nogh/gh && env -u GH_TOKEN -u GITHUB_TOKEN PATH=/tmp/706-nogh:$PATH GH_CONFIG_DIR=/tmp/706-nogh/cfg uv run --group dev pytest -q tests/test_nits.py::test_this_repos_register_reads_clean 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 25ms
    .                                                                        [100%]
    1 passed in 0.40s

### Call 6

Command:
    grep -n "^def \|REGISTER_CACHE\|couldn't be read" scripts/register_github.py | head -40; grep -n "^REGISTER_CACHE" -A3 scripts/sdlc.py
Exit: 0
Output:
    221:def _age(seconds: float) -> str:
    231:def status_line(home: Path) -> str | None:
    234:    couldn't be read at all with no copy (R10)."""
    239:        return f"the register on GitHub issues couldn't be read: {kept['why']}"
    248:def _entry_of(holder: dict, comment: dict) -> tuple[str, str] | str | None:
    280:def _theme_of(holder: dict) -> str | None:
    285:def _marked(out: dict, holder: dict, comment: dict, ident: str) -> None:
    297:def view(holders: list[dict], adopted: Collection[int] = ()) -> dict:
    378:def _order(ident: str) -> tuple[str, int]:
    383:def render(seen: dict) -> str:
    390:def read(root: Path, at: str | None = None) -> str | None:
    396:def problems(root: Path) -> list[str]:
    405:def holder_of(root: Path, ident: str) -> int | None:
    413:def notes_of(root: Path, ident: str) -> str:
    419:def ids_used(home: Path, day: str) -> list[int]:
    425:        raise OSError(f"GitHub couldn't be read: {why}")
    438:def _digest(*parts: object) -> str:
    442:def sends(home: Path) -> dict:
    447:def adopting(home: Path) -> set[int]:
    459:def _record(home: Path, key: str, **fields: object) -> None:

### Call 7

Command:
    cd /tmp && rm -rf /tmp/706-clone && git clone -q <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github /tmp/706-clone && cd /tmp/706-clone && git branch -a | head -5 && git checkout -q -B main && env -u GH_TOKEN -u GITHUB_TOKEN PATH=/tmp/706-nogh:$PATH GH_CONFIG_DIR=/tmp/706-nogh/cfg uv run --group dev pytest -q -p no:cacheprovider tests/test_nits.py::test_this_repos_register_reads_clean 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    * 706-ci-register-test-stays-off-github
      remotes/origin/705-this-repo-lands-through-pull-requests
      remotes/origin/706-ci-register-test-stays-off-github
      remotes/origin/HEAD -> origin/706-ci-register-test-stays-off-github
      remotes/origin/main
    E
    E         Left contains one more item: "can't be read: GitHub couldn't be read: GitHub can't be reached from here: no remote on github.com"
    E         Use -v to get more diff

    tests/test_nits.py:203: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_nits.py::test_this_repos_register_reads_clean - assert ["ca...
    1 failed in 0.40s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github

### Call 8

Command:
    grep -n "^import pytest" tests/test_nits.py; grep -rnE "\((ROOT|REPO)\)|\((ROOT|REPO), |cwd=(ROOT|REPO)\b|cwd=str\((ROOT|REPO)\)" tests/*.py plugins/factory/tests/*.py 2>/dev/null | grep -v "relative_to\|_load\|spec_from" | head -40
Exit: 0
Stages: 1 1 0
Output:
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 9

Command:
    sed -n 3,14p tests/test_nits.py; ls -d plugins/factory/tests 2>/dev/null; grep -rnE "\((ROOT|REPO|HERE)\)|\((ROOT|REPO), |cwd=(ROOT|REPO)\b|cwd=str\((ROOT|REPO)\)" tests/ | grep -v "relative_to\|_load\|spec_from\|read_text\|\.glob\|rglob" | head -40
Exit: 0
Stages: 0 0 0
Output:
    tests/test_round_gate.py:160:        cwd=ROOT, env={**env, "SDLC_CHANGED": "README.md"}, capture_output=True, text=True,
    tests/test_round_gate.py:526:        cwd=ROOT, env=base | (env or {}), capture_output=True, text=True, encoding="utf-8",
    tests/impact_map.py:343:    root = Path(root) if root is not None else Path(HERE).parent
    tests/impact_map.py:407:    script = os.path.join(os.path.dirname(HERE), "scripts", "sdlc.py")
    tests/test_static_gate.py:27:        cwd=ROOT, env=base | (env or {}), capture_output=True, text=True, encoding="utf-8",
    tests/test_skills.py:1899:        ["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard", "*.md"],
    tests/test_skills.py:2214:    sdlc = _manifest(ROOT)
    tests/test_skills.py:2272:    factory, sdlc = _manifest(FACTORY), _manifest(ROOT)
    tests/test_skills.py:2320:        ["git", "-C", str(ROOT), "ls-files"], capture_output=True, encoding="utf-8", check=True
    tests/test_skills.py:2393:@pytest.mark.parametrize("plugin, adapted", [(FACTORY, ADAPTED), (ROOT, CORE_ADAPTED)],
    tests/test_hand_gate.py:731:    assert set(sdlc._machine_at(ROOT, "no-such-branch")) == set(factory.machine_pool.machine_of(10))
    tests/test_autopilot.py:3844:    found = ap.own_paths(ROOT)
    tests/test_nothing_local.py:45:            ["git", "-C", str(ROOT), "rev-parse", "--path-format=absolute", "--git-common-dir"],
    tests/test_nothing_local.py:112:    assert forbidden(ROOT, main_checkout() / LOCAL) == []
    tests/test_feature_map.py:339:    assert _retired_phrasings(_prose(ROOT)) == []
    tests/test_feature_map.py:358:    assert _retired_names(_prose(ROOT)) == []
    tests/test_nits.py:202:    if sdlc.register_backend(ROOT)[0] == "issues":
    tests/test_nits.py:207:    nits, problems = sdlc.nit_entries(ROOT)
    tests/test_land.py:442:        cwd=ROOT, env=env, capture_output=True, encoding="utf-8", errors="replace",
    tests/test_defaults.py:404:    found = sdlc.drift(ROOT)

### Call 10

Command:
    cd /tmp/706-clone && cp <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github/tests/test_nits.py tests/ && R() { env -u GH_TOKEN -u GITHUB_TOKEN PATH=/tmp/706-nogh:$PATH GH_CONFIG_DIR=/tmp/706-nogh/cfg uv run -q --group dev pytest -q -rs -p no:cacheprovider tests/test_nits.py "$@" 2>&1 | tail -4; }; echo "== stub gh, main present"; R; echo "== main ref absent (as a CI branch checkout)"; git checkout -q 706-ci-register-test-stays-off-github && git branch -q -D main && R -k this_repos; echo "== gh absent from PATH"; mkdir -p /tmp/706-bin && for t in git uv sh env; do ln -sf "$(command -v $t)" /tmp/706-bin/$t; done; env -u GH_TOKEN PATH=/tmp/706-bin:/usr/bin:/bin "$(command -v uv)" run -q --group dev pytest -q -rs -p no:cacheprovider tests/test_nits.py 2>&1 | tail -3; which -a gh
Exit: 0
Output:
    == stub gh, main present
    .........s....                                                           [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_nits.py:205: the register is on GitHub issues, which the suite never reads: inbox-commit's entry_problems() checks each entry as it is filed
    13 passed, 1 skipped in 2.14s
    == main ref absent (as a CI branch checkout)
    s                                                                        [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_nits.py:205: the register is on GitHub issues, which the suite never reads: inbox-commit's entry_problems() checks each entry as it is filed
    1 skipped, 13 deselected in 0.05s
    == gh absent from PATH
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_nits.py:205: the register is on GitHub issues, which the suite never reads: inbox-commit's entry_problems() checks each entry as it is filed
    13 passed, 1 skipped in 2.24s
    /opt/homebrew/bin/gh
    /opt/homebrew/bin/gh
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github

### Call 11

Command:
    cd /tmp/706-clone && cp <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github/tests/test_nits.py tests/ && env -u GH_TOKEN -u GITHUB_TOKEN PATH=/tmp/706-nogh:$PATH GH_CONFIG_DIR=/tmp/706-nogh/cfg uv run -q --group dev pytest -q -p no:cacheprovider tests/test_nits.py::test_this_repos_register_reads_clean 2>&1 | grep -E "^E .*can't|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       assert ["can't be re...n github.com"] == []
    E         Left contains one more item: "can't be read: GitHub couldn't be read: GitHub can't be reached from here: no remote on github.com"
    1 failed in 0.11s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github

### Call 12

Command:
    sed -n 28,60p tests/test_nits.py
Exit: 0
Output:
    Raised by: 003-test-lifetimes (correctness)

    ## [2026-10-05-1] [seed] Not a nit

    Why.

    ## [2026-10-10-1] [nit] Timed-out output kept as bytes

    Theme: robustness
    Paths: scripts/
    Cost: S
    Value: low
    Raised by: 005-acceptance-checks (correctness)

    ## [2026-10-20-1] [nit] An idiom

    Theme: style
    Paths: tests/test_defaults.py, docs/
    Cost: M
    Value: low

### Call 13

Command:
    cd /tmp/706-clone && cp <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github/tests/test_nits.py tests/ && git checkout -q -B main && python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/config.toml"); p.write_text(p.read_text().replace('backend = "issues"', 'backend = "file"'), newline="\n")
    Path(".sdlc/work").mkdir(parents=True, exist_ok=True)
    Path(".sdlc/work/inbox.md").write_text("# Inbox\n\n> The note.\n\n## [2026-10-20-1] [nit] An idiom\n\nTheme: style\nPaths: docs/\nCost: M\nValue: low\n", newline="\n")
    EOF
    git add -A .sdlc && git -c user.name=t -c user.email=t@t commit -qm "file register" && R() { env -u GH_TOKEN -u GITHUB_TOKEN PATH=/tmp/706-nogh:$PATH GH_CONFIG_DIR=/tmp/706-nogh/cfg uv run -q --group dev pytest -q -p no:cacheprovider tests/test_nits.py::test_this_repos_register_reads_clean 2>&1 | grep -E "^E  |passed|failed|skipped" | head -4; }; echo "== bad nit"; R; printf 'Raised by: 003-x (correctness)\n' >> .sdlc/work/inbox.md && git -c user.name=t -c user.email=t@t commit -qam fix && echo "== good nit"; R
Exit: 0
Output:
    == bad nit
    E       AssertionError: assert ['2026-10-20-...(pass)` line'] == []
    E
    E         Left contains one more item: '2026-10-20-1 has no `Raised by: NNN-slug (pass)` line'
    E         Use -v to get more diff
    == good nit
    1 passed in 0.04s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github

### Call 14

Command:
    uv run -q --group dev ruff check tests/test_nits.py && uv run -q --group dev ruff format --check tests/test_nits.py && uv run -q --group dev pytest -q tests/test_nits.py 2>&1 | tail -1 && git diff --stat && rm -rf /tmp/706-clone /tmp/706-nogh /tmp/706-bin
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    13 passed, 1 skipped in 2.02s
     tests/test_nits.py | 7 +++++++
     1 file changed, 7 insertions(+)

### Call 15

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 706 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 16

Command:
    ls .sdlc/work/706-*/build/ 2>/dev/null; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 706 2>&1 | grep -iE "passed|failed|green|red|nothing" | head -5
Exit: 0
Stages: 0 0 0
Output:
    (eval):1: no matches found: .sdlc/work/706-*/build/
    706-ci-register-test-stays-off-github: this code already passed an earlier check (2026-12-30T07:30:16Z), which the round's snapshot takes as its gate; nothing ran

