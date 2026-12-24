# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b6ca5ca5-866b-4303-a319-ef28b883e958
Task: land-review

### Call 1

Command:
    cd .sdlc/work/547-closing-list-markers-and-board-alias; ls -R; cat intent.md; cat spec.md checks.md decisions.md
Exit: 1
Output:
    (`github.py`'s `SSH_URL_RE` and its `ssh -G` host check, reached as 536 has the board reach the
    tracker, or a shared helper), drop the board's `GITHUB_RE`, and add a test with a fake `ssh` on
    `PATH`.

    Nits taken in: 2026-12-23-3, 2026-12-23-22
    cat: spec.md: No such file or directory
    cat: checks.md: No such file or directory
    # Decisions

    - [x] D1 (builder round 1, default): Does the board reach the tracker for the alias rule, or does the rule move to core? Going ahead with the tracker unless told otherwise. → settled by the approver: the intent's Approach allows reaching th
      - OPTION: through the tracker — one copy of the rule, reached as 536 does for pull requests; the board loads a tracker for a link, which `ids_mode()` already does
      - OPTION: move the rule to core — no tracker needed for a link; core would then hold GitHub's host names
      - WHY: what is GitHub's stays in the GitHub tracker, and links show only where that tracker numbers changes
      - REASON: spec
    - [x] D2 (builder round 1, default): Does the person's throwaway-repo check gain these shapes? Going ahead without adding them unless told otherwise. → settled by the approver: the intent's Outcome makes a test per shape the proof and asks
      - OPTION: leave it — the check is only in 532's closed spec, and the tests cover each shape; GitHub's own reading of them stays untried
      - OPTION: write the check into `docs/CONTRIBUTING.md` with these shapes — it lasts and can be repeated; it adds a manual step to maintain
      - WHY: no living document holds the check, and the pattern quotes these shapes whether or not GitHub would act on them
      - REASON: spec
    - [x] D3 (behaviour round 1, finding): the factory's slot gate refused five shell calls with exit 75, each after about 303 s, including a bare `python3 -c "print('shell ok')"`. Calls worked afterwards, but a reviewer on this machine can los

### Call 2

Command:
    git log --oneline -5; git diff --stat 6209064ba805da09894bcd596c7751f0bab337f0...HEAD; git status --short
Exit: 0
Output:
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/reviewer-ui.sessions                      |   1 +
     .../runs/reviewer-ux.sessions                      |   1 +
     .../runs/session-start.jsonl                       |   9 +
     .../runs/step.md                                   |   6 +
     .../runs/unrun                                     |   0
     docs/CONTRIBUTING.md                               |   5 +-
     docs/REFERENCE.md                                  |   2 +-
     scripts/board.py                                   |  15 +-
     scripts/trackers/github.py                         |  51 +-
     tests/in_process.py                                |   1 +
     tests/test_board.py                                |  50 +-
     tests/test_pull_request.py                         |  32 +
     46 files changed, 2206 insertions(+), 21 deletions(-)
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/land-step.md
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/machine-use.jsonl
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/reviewer-behaviour.sessions
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/session-start.jsonl
    ?? .sdlc/work/547-closing-list-markers-and-board-alias/runs/land-times.jsonl

### Call 3

Command:
    cd .sdlc/work/547-closing-list-markers-and-board-alias; cat reviews/round-1/behaviour.md build/round-1.gate.md decision.md findings.md
Exit: 0
Output:
    ## F4. [nit] [correctness] no test covers a GitHub-numbering tracker with no `issues_url`, where no card should link; `docs/CONTRIBUTING.md` now promises that

    scripts/board.py:518: no test covers a GitHub-numbering tracker with no `issues_url`, where no card should link; `docs/CONTRIBUTING.md` now promises that

    Evidence: scripts/board.py:518
    Class: test review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: test

    ## F5. [nit] [context] "The board links each change's issue by the same rule" doesn't say that the board reads each remote URL once, so an edit to `~/.ssh/config` shows only after the board restarts.

    docs/REFERENCE.md:1796: "The board links each change's issue by the same rule" doesn't say that the board reads each remote URL once, so an edit to `~/.ssh/config` shows only after the board restarts. `_issue_base()`'s docstring does say it

    Evidence: docs/REFERENCE.md:1796
    Class: docs review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: docs

### Call 4

Command:
    git diff 6209064ba805da09894bcd596c7751f0bab337f0...HEAD -- scripts tests docs
Exit: 0
Output:
    +def test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused(text, sent) -> None:
    +    """547: a list marker at a line start, an HTML entity and a link's text stand between a keyword
    +    and its reference as white space does, and a second pass still adds nothing."""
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

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/547-closing-list-markers-and-board-alias; echo "$SDLC_CPUS"; grep -n '"board"' -A12 scripts/sdlc.py | head -60; grep -n 'state.json\|def cmd_board\|--port\|no.open\|no_open' scripts/board.py scripts/sdlc.py | head -30
Exit: 0
Output:
    11137-    return _load_board().cmd_board(root, args.port)
    11138-
    11139-
    11140-def first_paragraph(body: str, heading: str) -> str:
    11141-    """The first paragraph under `## <heading>`, on one line; "" when there is none."""
    11142-    lines: list[str] = []
    11143-    inside = False
    11144-    for line in body.splitlines():
    scripts/board.py:7:The page (`board.html`, beside this file) polls `/state.json`, which is rebuilt from the change
    scripts/board.py:57:`/state.json` names its repo by `repo_id`, a hash of the main checkout's path, never the path, so
    scripts/board.py:65:what the running interpreter lacks) keeps the pair the board had, whole, and `/state.json`'s
    scripts/board.py:92:# What `/state.json` carries so a second `board` knows the port is already a board's.
    scripts/board.py:1539:    if url.path == "/state.json":
    scripts/board.py:1674:    """The `state.json` whatever holds `port` answers with, or None when it answers nothing a
    scripts/board.py:1677:        with urllib.request.urlopen(f"http://{HOST}:{port}/state.json", timeout=10) as r:
    scripts/board.py:1684:def cmd_board(root: Path, port: int) -> int:
    scripts/board.py:1698:            refusal = f"port {port} holds another repo's board: pass --port <N>"
    scripts/board.py:1700:            refusal = f"port {port} is in use by something other than a board: pass --port <N>"
    scripts/sdlc.py:11134:    arg("--port", type=int, default=5170),
    scripts/sdlc.py:11734:            # Only the nits no open change or draft takes: a taken one is being paid down (506).

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/547-closing-list-markers-and-board-alias; uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does tests/test_board.py::test_a_change_s_issue_link_is_built_from_the_remote_only_when_github_numbers_it tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is tests/test_pull_request.py::test_no_closing_pair_survives_defusing tests/test_land.py::test_every_module_cache_is_reset_or_named
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    ......                                                                   [100%]
    150 passed in 60.08s (0:01:00)

### Call 7

Command:
    S=$(mktemp -d); echo "$S"; cat > "$S/e2e.py" <<'EOF'
    import json, os, socket, subprocess, sys, tempfile, time, urllib.request
    from pathlib import Path
    wt = Path(sys.argv[1]); tmp = Path(tempfile.mkdtemp())
    (tmp / "bin").mkdir()
    fake = '#!/bin/sh\necho "$*" >> "%s"\ncase "$2" in gh-work) n=github.com;; gl-work) n=gitlab.com;; *) n=$2;; esac\nprintf "hostname %%s\\n" "$n"\n' % (tmp / "ssh.log")
    for name, text in (("ssh", fake), ("gh", "#!/bin/sh\nexit 1\n")):
        p = tmp / "bin" / name; p.write_text(text); p.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp / 'bin'}{os.pathsep}{os.environ['PATH']}"}
    env.pop("VIRTUAL_ENV", None)
    for i, url in enumerate(["git@gh-work:o/r.git", "git@github.com:o/r.git", "git@gl-work:o/r.git"]):
        repo = tmp / f"repo{i}"; d = repo / ".sdlc/work/002-draft-history"; d.mkdir(parents=True)
        (repo / ".sdlc/config.toml").write_text('[archive]\ntarget = "github"\n')
        (d / "intent.md").write_text("---\nid: 002\nslug: draft-history\ntier: 1\nstage: intent\n---\n\n# 002 — Draft history\n")
        def git(*a): return subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True, text=True).stdout
        git("init", "-q", "-b", "main"); git("add", "-A")
        git("-c", "user.email=a@b.c", "-c", "user.name=t", "commit", "-qm", "init"); git("remote", "add", "origin", url)
        s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
        (tmp / "ssh.log").write_text("")
        proc = subprocess.Popen(["uv", "run", "--quiet", "--script", str(wt / "scripts/sdlc.py"), "board", "--port", str(port)], cwd=repo, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        try:
            issues = []
            for _ in range(120):
                try:
                    state = urllib.request.urlopen(f"http://127.0.0.1:{port}/state.json", timeout=10).read()
                except OSError:
                    time.sleep(0.5); continue
                found = []
                def walk(o):
                    if isinstance(o, dict):
                        if "issue" in o: found.append(o["issue"])
                        for v in o.values(): walk(v)
                    elif isinstance(o, list):
                        for v in o: walk(v)
                walk(json.loads(state)); issues.append(found)
                if len(issues) == 3: break
            print(url, "->", issues, "| ssh calls:", (tmp / "ssh.log").read_text().split("\n")[:-1])
        finally:
            proc.terminate(); proc.wait(10)
        print("  status:", repr(git("status", "--porcelain")))
    EOF
    python3 "$S/e2e.py" "$PWD"
Exit: 0
Output:
    <tmp>/tmp.80s6IxHtqc
    git@gh-work:o/r.git -> [['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2']] | ssh calls: ['-G gh-work']
      status: ''
    git@github.com:o/r.git -> [['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2']] | ssh calls: []
      status: ''
    git@gl-work:o/r.git -> [[None], [None], [None]] | ssh calls: ['-G gl-work']
      status: ''

### Call 8

Command:
    PYTHONDONTWRITEBYTECODE=1 python3 - <<'EOF'
    import importlib.util, time
    spec = importlib.util.spec_from_file_location("gh_tracker", "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    d = m.Tracker.defused
    for text in ["Fixes:\n- #12", "Fixes:\n+ #12", "Fixes:\n1. #12", "Fixes:\n1) #12", "fixes&nbsp;#12",
                 "fixes [the bug](https://github.com/o/r/issues/12)", "the fix - #12", "fixes [the bug](#12)", "fixes `#12`", "see #12"]:
        print(repr(text), "->", repr(d(text)))
    for name, text in [("markers", "fix" + "\n- - " * 5000 + "x"), ("stars", "fix:\n" + "* " * 5000 + "x"),
                       ("brackets", "fix " + "[" * 5000), ("links", "fix " + "[a](http://x) " * 2000),
                       ("entities", "fix" + "&nbsp;" * 5000 + "x")]:
        t = time.perf_counter(); d(text); print(name, round(time.perf_counter() - t, 3))
    EOF
Exit: 0
Output:
    'Fixes:\n- #12' -> 'Fixes:\n- `#12`'
    'Fixes:\n+ #12' -> 'Fixes:\n+ `#12`'
    'Fixes:\n1. #12' -> 'Fixes:\n1. `#12`'
    'Fixes:\n1) #12' -> 'Fixes:\n1) `#12`'
    'fixes&nbsp;#12' -> 'fixes&nbsp;`#12`'
    'fixes [the bug](https://github.com/o/r/issues/12)' -> 'fixes [the bug](`https://github.com/o/r/issues/12`)'
    'the fix - #12' -> 'the fix - #12'
    'fixes [the bug](#12)' -> 'fixes [the bug](#12)'
    'fixes `#12`' -> 'fixes `#12`'
    'see #12' -> 'see #12'
    markers 0.006
    stars 0.002
    brackets 0.001
    links 0.001
    entities 0.002

### Call 9

Command:
    python3 <tmp>/tmp.80s6IxHtqc/e2e.py "$PWD"
Exit: 0
Output:
    git@gh-work:o/r.git -> [['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2']] | ssh calls: ['-G gh-work']
      status: ''
    git@github.com:o/r.git -> [['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2'], ['https://github.com/o/r/issues/2']] | ssh calls: []
      status: ''
    git@gl-work:o/r.git -> [[None], [None], [None]] | ssh calls: ['-G gl-work']
      status: ''

### Call 10

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/land-step.md
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/machine-use.jsonl
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/reviewer-behaviour.sessions
     M .sdlc/work/547-closing-list-markers-and-board-alias/runs/session-start.jsonl
    ?? .sdlc/work/547-closing-list-markers-and-board-alias/runs/land-times.jsonl

