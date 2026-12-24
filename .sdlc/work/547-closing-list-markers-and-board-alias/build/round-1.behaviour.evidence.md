# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8b093470-e34a-4225-88b2-894d771a783f
Task: review

### Call 1

Command:
    ls .sdlc/work/547-closing-list-markers-and-board-alias .sdlc/work/547-closing-list-markers-and-board-alias/build .sdlc/work/547-closing-list-markers-and-board-alias/reviews 2>&1; git log --oneline -6; echo cpus=$SDLC_CPUS
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/547-closing-list-markers-and-board-alias .sdlc/work/547-closing-list-markers-and-board-alias/build; git log --oneline -6; echo cpus=$SDLC_CPUS
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 3

Command:
    python3 -c "print('shell ok')"
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 4

Command:
    PYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'
    import importlib.util
    spec = importlib.util.spec_from_file_location("gh_tracker", "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for text in ["Fixes:\n- #12", "Fixes:\n+ #12", "Fixes:\n1. #12", "Fixes:\n1) #12", "fixes&nbsp;#12",
                 "fixes [the bug](https://github.com/o/r/issues/12)"]:
        print(repr(text), [x.group(2) for x in m.CLOSING_PAIR_RE.finditer(text)])
    EOF
Exit: 0
Output:
    'Fixes:\n- #12' ['#12']
    'Fixes:\n+ #12' ['#12']
    'Fixes:\n1. #12' ['#12']
    'Fixes:\n1) #12' ['#12']
    'fixes&nbsp;#12' ['#12']
    'fixes [the bug](https://github.com/o/r/issues/12)' ['https://github.com/o/r/issues/12']

### Call 5

Command:
    grep -nE "def defused|_issue_base|_ISSUES|GITHUB_RE|ssh_repo|issue_base|def github_repo" -r scripts/board.py scripts/trackers/github.py; grep -nE "alias|issue_base|def test_.*(defus|closing|list_marker|nbsp|link_text)" -r tests/test_board.py tests/test_github.py tests/test_tracker*.py 2>/dev/null | head -60
Exit: 0
Output:
    scripts/trackers/github.py:379:    def defused(text: str) -> str:
    scripts/board.py:165:# The issue links' base by the remote's URL, None for one with none (`_issue_base()`), kept because
    scripts/board.py:167:_ISSUES: dict[str, str | None] = {}
    scripts/board.py:179:    issues = _issue_base(home, cfg)
    scripts/board.py:505:def _issue_base(home: Path, cfg: dict) -> str | None:
    scripts/board.py:516:    if url not in _ISSUES:
    scripts/board.py:518:        _ISSUES[url] = found.issues_url(url) if hasattr(found, "issues_url") else None
    scripts/board.py:519:    return _ISSUES[url]
    (eval):1: no matches found: tests/test_tracker*.py

### Call 6

Command:
    git diff --stat main...HEAD; git diff main...HEAD -- tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    git status --short; git diff --stat main; git log --oneline -4; grep -n -A14 "def issues_url" scripts/trackers/github.py; grep -rnE "issues_url|547" tests | head -30
Exit: 0
Output:
    a08be7bb Close 544-failed-scratch-move-stays-home
    be073e6e A failed call into a scratch directory leaves the session at home
    6dde8e8a Close 536-pr-state-on-board-and-status
    524:    def issues_url(self, url: str) -> str | None:
    525-        """What the number of an issue of the repo a remote's `url` names goes after to link it, or
    526-        None where that isn't a repo on GitHub, by its URL or by the SSH alias in it. Reads no
    527-        network."""
    528-        repo = self._named_repo(url) or self._alias_repo(url)
    529-        return f"https://github.com/{repo}/issues/" if repo else None
    530-
    531-    def _fetch(self, remote: str, *specs: str) -> str | None:
    532-        """Fetch `specs` alone: None, or what git said. No tracking ref, tag, `FETCH_HEAD` or
    533-        remote `HEAD` moves, nothing is pruned, and no hook runs, whatever the person's config
    534-        says; and git never asks for a password."""
    535-        # git 2.50 leaves the remote's `HEAD` alone on a fetch that names its refspecs, with
    536-        # `followRemoteHEAD` or without: it is said for a git that doesn't.
    537-        try:
    538-            out = subprocess.run(
    tests/test_board.py:608:    """547: an SSH alias of github.com's links as github.com does, and another host has no link.
    tests/test_pull_request.py:433:    """547: a list marker at a line start, an HTML entity and a link's text stand between a keyword

### Call 8

Command:
    git diff HEAD -- scripts docs tests; grep -nE '"--port"|"--no-open"|"--json"|add_parser\("board"' -A2 scripts/sdlc.py | grep -nE "board|port|open" | head; grep -nE "def cmd_board" -A40 scripts/sdlc.py | head -60
Exit: 0
Output:
    +    defused = sdlc._tracker_module("github").Tracker.defused
    +    assert defused(text) == sent
    +    assert defused(sent) == sent
    +
    +
     @pytest.mark.portable
     @pytest.mark.parametrize(
         "text",
    @@ -414,6 +444,8 @@ def test_no_closing_pair_survives_defusing(shape, ref) -> None:
             "see #12", "the fix for drafts", "## Fix\n\nA fixed width.\n", "prefixes #12",
             "closing #12", "fixture/repo#12", "fix #12abc", "fixes `#12`", "close it, as #12 says",
             "Fixed: 12 of them", "https://github.com/o/fix/issues/12", "",
    +        "the fix - #12", "a fix 1. #12", "Fix:\n1.5 #12", "Fix:\n- see #12", "fix & #12",
    +        "fixes [the bug](#12)", "fixes [the bug](https://example.com) in #12",
         ],
     )  # fmt: skip
     def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
    5:11010:    arg("--port", type=int, default=5170),
    7:11012-def cli_board(root: Path, home: Path, args) -> int:
    15:15331-        help="Next up's ranked items, each seed's standing and the open instructions as JSON",

### Call 9

Command:
    S=$(mktemp -d); echo "$S"; mkdir -p "$S/bin" "$S/repo/.sdlc/work/002-draft-history"; printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\ncase "$2" in gh-work) n=github.com;; gitlab-work) n=gitlab.com;; *) n=$2;; esac\nprintf "host %%s\\nhostname %%s\\n" "$2" "$n"\n' "$S" > "$S/bin/ssh"; chmod +x "$S/bin/ssh"
    cat > "$S/drive.py" <<'EOF'
    import json, os, pathlib, socket, subprocess, sys, time, urllib.request
    s, clone = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    repo = s / "repo"
    git = lambda *a: subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.com", *a], check=True, capture_output=True, encoding="utf-8")
    (repo / ".sdlc/config.toml").write_text('[archive]\ntarget = "github"\n')
    (repo / ".sdlc/work/002-draft-history/intent.md").write_text("---\nid: 002\nslug: draft-history\ntier: 1\nstage: intent\n---\n\n# 002 - Draft history\n")
    git("init", "-q", "-b", "main"); git("add", "-A"); git("commit", "-qm", "seed")
    env = dict(os.environ, PATH=f"{s / 'bin'}{os.pathsep}{os.environ['PATH']}")
    env.pop("VIRTUAL_ENV", None)
    git("remote", "add", "origin", "x")
    for url in ["git@gh-work:o/r.git", "git@github.com:o/r.git", "git@gitlab-work:o/r.git"]:
        git("remote", "set-url", "origin", url)
        (s / "ssh.log").write_text("")
        with socket.socket() as k:
            k.bind(("127.0.0.1", 0)); port = k.getsockname()[1]
        p = subprocess.Popen(["uv", "run", "--quiet", "--script", str(clone / "scripts/sdlc.py"), "board", "--port", str(port)], cwd=repo, env=env, stdout=subprocess.DEVNULL)
        try:
            for _ in range(100):
                try:
                    for _ in range(3):
                        state = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/state.json", timeout=10))
                    break
                except OSError:
                    time.sleep(0.2)
            print(url, [c.get("issue") for c in state["changes"]], "ssh calls:", (s / "ssh.log").read_text().splitlines())
        finally:
            p.terminate(); p.wait(timeout=10)
    print("status:", repr(git("status", "--short").stdout))
    EOF
    python3 "$S/drive.py" "$S" "$PWD"
Exit: 0
Output:
    <tmp>/tmp.WQZNhKIq2d
    git@gh-work:o/r.git ['https://github.com/o/r/issues/2'] ssh calls: ['-G gh-work']
    git@github.com:o/r.git ['https://github.com/o/r/issues/2'] ssh calls: []
    git@gitlab-work:o/r.git [None] ssh calls: ['-G gitlab-work']
    status: ''

### Call 10

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does tests/test_board.py::test_a_change_s_issue_link_is_built_from_the_remote_only_when_github_numbers_it tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is tests/test_pull_request.py::test_no_closing_pair_survives_defusing
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    .....                                                                    [100%]
    149 passed in 34.93s

### Call 11

Command:
    PYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'
    import importlib.util, time
    spec = importlib.util.spec_from_file_location("gh_tracker", "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    d = m.Tracker.defused
    for name, text in [("markers", "fix" + "\n- - " * 5000 + "x"), ("stars", "fix:\n" + "* " * 5000 + "x"),
                       ("brackets", "fix " + "[" * 5000), ("links", "fix " + "[a](http://x) " * 2000),
                       ("entities", "fix" + "&nbsp;" * 5000 + "x")]:
        t = time.perf_counter(); d(text); print(name, round(time.perf_counter() - t, 3))
    for text in ["the fix - #12", "fixes [the bug](#12)", "fixes `#12`", "see #12", "Fixes:\n- see #12"]:
        print(repr(text), "->", repr(d(text)))
    EOF
Exit: 0
Output:
    markers 0.007
    stars 0.002
    brackets 0.001
    links 0.002
    entities 0.003
    'the fix - #12' -> 'the fix - #12'
    'fixes [the bug](#12)' -> 'fixes [the bug](#12)'
    'fixes `#12`' -> 'fixes `#12`'
    'see #12' -> 'see #12'
    'Fixes:\n- see #12' -> 'Fixes:\n- see #12'

### Call 12

Command:
    cat > <tmp>/tmp.WQZNhKIq2d/e2e.py <<'EOF'
    import os, pathlib, shutil, subprocess, sys, tempfile

    s = pathlib.Path(tempfile.mkdtemp())
    repo = s / "repo"
    (s / "bin").mkdir()
    (repo / ".sdlc/work/002-draft-history").mkdir(parents=True)
    ssh = s / "bin" / "ssh"
    ssh.write_text(
        '#!/bin/sh\necho "$*" >> "%s/ssh.log"\n'
        'case "$2" in gh-work) n=github.com;; gitlab-work) n=gitlab.com;; *) n=$2;; esac\n'
        'printf "host %%s\\nhostname %%s\\n" "$2" "$n"\n' % s
    )
    ssh.chmod(0o755)
    driver = pathlib.Path(__file__).with_name("drive.py")
    sys.exit(subprocess.run([sys.executable, str(driver), str(s), sys.argv[1]]).returncode)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    python3 <tmp>/tmp.WQZNhKIq2d/e2e.py "$PWD"
Exit: 0
Output:
    git@gh-work:o/r.git ['https://github.com/o/r/issues/2'] ssh calls: ['-G gh-work']
    git@github.com:o/r.git ['https://github.com/o/r/issues/2'] ssh calls: []
    git@gitlab-work:o/r.git [None] ssh calls: ['-G gitlab-work']
    status: ''

