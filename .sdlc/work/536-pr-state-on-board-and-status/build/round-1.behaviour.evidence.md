# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9dabda5e-822f-461a-9d0e-9e76f32a191f
Task: review

### Call 1

Command:
    cd .sdlc/work/536-pr-state-on-board-and-status; ls -R . ; cat intent.md spec.md decisions.md checks.md; cat build/round-1.gate.md
Exit: 0
Output:
    # 536 — The board and status show each pull request as GitHub has it, and teammates' open ones

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    527-land-through-a-pull-request lands a change through a pull request when the base branch's
    `[git] land` is `"pr"`. While it waits, `status` and the board say what it waits on through
    `proposal_said()` in `scripts/sdlc.py`, which reads the change's entry in the `PROPOSALS` record
    alone: what close last saw, never what GitHub says now (the board's `entry["proposal"]` in
    `scripts/board.py` is the same call). So between two runs of `/sdlc:close` a person can't tell
    from the board or `status` whether their pull request was approved, whether its checks went red,
    whether it now conflicts or has fallen behind its base, or whether it merged and only needs close
    to finish it. Each of those is a trip to GitHub, or a close run just to find out.

    Nor can they see what anyone else has open. A teammate's change in review, on a branch this machine
    has no worktree for, appears nowhere: the board's cards come from the changes `change_dirs()` finds
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; git log --oneline -12; git status --short; git diff main...HEAD --stat | tail -40; cat .sdlc/work/536-pr-state-on-board-and-status/build/round-1.md .sdlc/work/536-pr-state-on-board-and-status/build/round-1.directed.md; echo $SDLC_CPUS
Exit: 0
Output:
    ## What the gate showed, and the fix
    - **`test_every_module_cache_is_reset_or_named`:** the board's two new in-memory names, `_PULLS` and `_PULLS_READING`, weren't listed. They are now in `RESET` in `tests/in_process.py`, because a new process starts with both empty.
    - **`test_no_function_that_decides_by_a_stage_is_left_out`:** `board.state` now asks which changes are shipped, to know whose pull requests to read. It is now in the `shipped` group in `tests/test_stage_lifecycle.py`.
    - **`test_status_shows_the_release_in_flight` (two cases):** this test, from 534, allowed no pull request call at all during `status`. R14 needs one, the list of open pull requests, so the test now allows only that one.

    I loosened that last test, so I checked it still does its job. I made `status` look up the release's own pull request, and both cases went red on that call. I then put the code back and confirmed the file's hash.

    The spec's Design doesn't name these three test files among the tests that change, so the reviewers will see edits it didn't predict. `plan.md` now lists them with the reasons.

    There are no new decisions, and nothing is left in `notes.md`. The work is still uncommitted.

    ## Evidence

    ```
    $ shasum -c /tmp/p536.sums && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_land.py tests/test_stage_lifecycle.py tests/test_release_pull_request.py tests/test_pr_reading.py tests/test_checkout.py tests/test_proposal_lifec
    $ uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_train.py
    $ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
    ```
    DIRECTED: R1
    1

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; cat tests/conftest.py | grep -n "gh\|def " | head -80; grep -n "^def \|^class " tests/test_pull_request.py | head -60; grep -n "^def \|^class " tests/test_pr_reading.py
Exit: 0
Output:
    533:def _worktree_here(root: Path, tmp_path: Path, remote: Path) -> None:
    538:def _closed_here(root: Path, tmp_path: Path, remote: Path) -> None:
    542:def _dropped_on_the_remote(root: Path, tmp_path: Path, remote: Path) -> None:
    548:def _ends_in_its_close(root: Path, tmp_path: Path, remote: Path) -> None:
    567:def test_which_pull_requests_are_a_teammate_s(tmp_path, fake, remote, way) -> None:
    580:def _said_of(one: dict) -> dict:
    586:def test_status_shows_each_on_the_remote(
    607:def test_one_is_nobody_s_open_work_here(proposed, fake, capsys, monkeypatch) -> None:
    624:def test_a_listing_that_can_t_be_read_or_was_cut_says_so(
    653:def test_the_listing_is_read_with_nothing_proposed_here(
    668:def test_a_tracker_s_listing_that_breaks_is_said(tmp_path, fake, capsys, monkeypatch, bad) -> None:
    685:def test_a_poll_never_waits_for_github(proposed, tmp_path, fake, monkeypatch) -> None:
    700:def test_twenty_polls_ask_once(proposed, fake, capsys, monkeypatch) -> None:
    732:def test_a_reading_dated_ahead_never_has_the_board_ask_each_time(proposed, fake) -> None:
    745:def test_the_board_s_reading_writes_nothing(proposed, fake) -> None:
    763:def _elsewhere(root: Path) -> tuple[list[dict], str | None]:
    771:def test_the_board_gives_each_teammate_s_change(
    789:def test_the_board_counts_none_as_a_change_here(proposed, fake, monkeypatch) -> None:
    811:def test_the_board_says_why_some_may_be_missing(proposed, fake, monkeypatch) -> None:
    842:def test_nothing_is_read_where_it_isn_t_on(proposed, fake, capsys, monkeypatch, case) -> None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; sed -n 297,420p tests/conftest.py; sed -n 520,643p tests/conftest.py; sed -n 20,70p tests/test_pull_request.py; sed -n 192,225p tests/test_pull_request.py; sed -n 479,520p tests/test_pull_request.py;  sed -n 205,300p tests/test_pr_reading.py;  sed -n 505,535p tests/test_pr_reading.py
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 303.8s, so the command didn't run

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; cat scripts/pr_reading.py; git diff HEAD -- scripts/sdlc.py scripts/board.py scripts/board.html scripts/trackers/github.py skills
Exit: 0
Output:
    is one more reading, under the key `LISTING`, of the newest `PR_LIMIT` open into the base; which of
    them are a teammate's change, and what is said of each, is `sdlc.remote_proposals()`'s.

    Each reading is kept in `sdlc-pull-requests.json` in the git common dir (`PR_CACHE`), state like the
    CI cache, never in a tree: per change, the pull request's `number`, the `pushed` head the record
    knows, when it was `checked`, and the `reading`; and for the listing, the `base` it is of, with the
    same two. It serves for `PR_EVERY` seconds of the same
    number and head, so a new push is read at once and nothing else is asked for sooner (`newest()`,
    `due()`). A reading that failed is kept as one, `unknown` with a one-line why, so a tracker that
    raises, hangs or can't run here is asked no more often than one that answers. One dated ahead of
    now is no reading at all: kept, it would always look the newest. All the reads of one `refresh()`
    share `PR_TIMEOUT` seconds, the least recently read first, the listing after a change as old; what
    it didn't reach stays due, `UNREAD`.
    One older than close's own last reading isn't shown (`shown()`).

    `status` reads, writes the cache and shows (`for_status()`). The board writes nothing: it holds its
    own readings in memory, takes the newer of the two, and refreshes in a thread of its own
    (`board.pull_readings()`), so with both in use GitHub is asked at most twice an interval, once by
    ...
    </persisted-output>

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; sed -n 297,420p tests/conftest.py; sed -n 520,643p tests/conftest.py
Exit: 0
Output:
        monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
        monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_HOLD_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
        return lambda: (
            json.loads(state.read_text(encoding="utf-8"))
            if state.exists()
            else {"issues": [], "calls": []}
        )


    # Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
    # (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
    FAKE_CLAUDE = """\
    #!/usr/bin/env python3
    import json, os, re, sys

    # As a real session streams them (244): a Bash call for each command the reply cites with an
    # `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; git diff HEAD -- scripts/sdlc.py scripts/board.py
Exit: 0
Output:
    @@ -15317,10 +15426,16 @@ def cli_status(root: Path, home: Path, args) -> int:
             reading["seen"] = seen_stage(reading, folder, home, a["trunk"])
             rec["column"] = column(reading)
         proposed = proposals(home)
    +    # What GitHub says of each now (536), asked at most once in `pr_reading.PR_EVERY`.
    +    shipped = [rec["branch"] for rec in a["ready"] if rec["kind"] == "shipped"]
    +    said_now = pr_reading.for_status(home, cfg, shipped)
    +    listing = said_now.get(pr_reading.LISTING)
    +    a["remote_proposals"], a["remote_note"] = remote_proposals(root, cfg, listing)
         for rec in a["ready"]:
    -        # One waiting on its pull request (527), from close's record: nothing asks GitHub here.
    -        entry = proposed.get(rec["branch"]) if rec["kind"] == "shipped" else None
    -        rec["proposal"] = proposal_said(rec["branch"], entry, rec.get("behind"))
    +        # One waiting on its pull request (527), from close's record and that reading.
    +        name = rec["branch"]
    +        entry = proposed.get(name) if rec["kind"] == "shipped" else None
    +        rec["proposal"] = proposal_said(name, entry, rec.get("behind"), said_now.get(name))
             # A shipped change whose landing stopped waits on the person, as on the board. At
             # `shipped`, `needs_of()` reads only `problems`, `land_stop` and `loop_idle` (with `id`): a
             # field it comes to read there must be added to this `reading` too.

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; sed -n 20,70p tests/test_pull_request.py; sed -n 186,225p tests/test_pull_request.py; sed -n 479,520p tests/test_pull_request.py; sed -n 205,300p tests/test_pr_reading.py; sed -n 505,535p tests/test_pr_reading.py; git diff HEAD -- scripts/trackers/github.py scripts/board.html skills
Exit: 0
Output:
    +waits on: name the command when the person asks to go on with that change. A last line saying GitHub's
    +open pull requests couldn't be read, aren't read yet or were cut at a limit means some may be
    +missing: say so.

     **`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a
     step its supervisor owes, with nothing running on it, and under it `stalled at <step> for <n>
    @@ -233,9 +236,10 @@ flight gives no step, but for a landing under pick 2, the side file's among them
        to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
        `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
        put back, lands through the factory. Never a line that says to wait for a patch round. One that
    -   waits on a pull request names its step in its line: give that step, but one only `waiting on
    -   review` goes after every other pick's step, as `/sdlc:close NNN`, which finds out whether it has
    -   merged.
    +   waits on a pull request says what GitHub says of it and names its step in its line: give that step,
    +   the person's. One whose step is `/sdlc:close NNN once it has merged` is a wait on GitHub, and goes
    +   after every other pick's step. `(GitHub couldn't be read: …)` or `(not read yet)` after a line
    +   means it is what close last saw: say so.
     3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet
        one already at `stage: build` or later — finish what's started before opening more. Its command is
        the one its `needs you:`, `stalled at` or `→` line names, and its `⚠` lines are the why.

### Call 9

Command:
    mktemp -d /tmp/b536.XXXXXX
Exit: 0
Output:
    /tmp/b536.QCu1pL

### Call 10

Command:
    cat > /tmp/b536.QCu1pL/e2e.py <<'EOF'
    import ast, json, os, subprocess, sys, time, urllib.request, hashlib, socket
    from pathlib import Path

    WT = Path(sys.argv[1])
    S = Path(sys.argv[2])
    SD = str(WT / "scripts" / "sdlc.py")
    conf = (WT / "tests" / "conftest.py").read_text()
    fake = next(n.value.value for n in ast.parse(conf).body
                if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "FAKE_GH")
    (S / "bin").mkdir(exist_ok=True)
    (S / "bin" / "gh").write_text(fake)
    (S / "bin" / "gh").chmod(0o755)
    bare = S / "github.com" / "o" / "r.git"
    env = {**os.environ, "PATH": f"{S/'bin'}:{os.environ['PATH']}", "FAKE_GH_STATE": str(S / "gh.json"),
           "FAKE_GH_REMOTE": str(bare), "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}

    def run(cwd, *a, show=False, **more):
        r = subprocess.run(a, cwd=cwd, env={**env, **more}, capture_output=True, text=True)
        if show or (r.returncode and "close" not in a):
            print("$", " ".join(a[-4:]), "->", r.returncode, "\n" + r.stdout, r.stderr[-2000:])
        return r.stdout

    def git(cwd, *a):
        return run(cwd, "git", *a).strip()

    def sd(cwd, *a, **more):
        return run(cwd, "uv", "run", "--quiet", "--script", SD, *a, **more)

    root = S / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n")
    (root / ".sdlc" / "config.toml").write_text('[archive]\ntarget = "github"\n[git]\nland = "pr"\n')
    (root / ".sdlc" / "work" / "inbox.md").write_text("# Register\n")
    git(root, "init", "-q", "-b", "main"); git(root, "add", "-A"); git(root, "commit", "-qm", "init")
    bare.parent.mkdir(parents=True)
    git(S, "init", "-q", "--bare", "-b", "main", str(bare))
    git(root, "remote", "add", "origin", str(bare)); git(root, "push", "-q", "origin", "main")

    sys.path.insert(0, str(WT / "tests"))
    import intents
    sd(root, "new", "thing", "--tier", "1", "--worktree")
    tree = next((root / ".claude" / "worktrees").iterdir())
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intents.written(intent.read_text()).replace("impact:\n", "impact: none\n", 1)
    intent.write_text(text)
    sd(tree, "ship", "001")
    (tree / "thing.txt").write_text("x\n")
    git(tree, "add", "-A"); git(tree, "commit", "-qm", "ship")
    shown = json.loads(sd(root, "close", "001", "--check"))
    extra = ["--approved", shown["approves"]] if shown.get("approves") else []
    out = json.loads(sd(root, "close", "001", *extra))
    print("close:", {k: out.get(k) for k in ("proposed", "url", "refused", "stopped", "error")}, list(out)[:12])

    def state():
        return json.loads((S / "gh.json").read_text())

    def save(s):
        (S / "gh.json").write_text(json.dumps(s))

    s = state()
    mine = s["prs"][-1]["number"]
    def their(n, branch, title, **more):
        return {"number": n, "url": f"https://github.com/o/r/pull/{n}", "state": "OPEN", "headRefName": branch,
                "baseRefName": "main", "isCrossRepository": False, "title": title, "headRefOid": "a" * 40,
                "mergeCommit": None, "latestReviews": [{"state": "APPROVED"}],
                "statusCheckRollup": [{"__typename": "CheckRun", "status": "COMPLETED", "conclusion": "SUCCESS"}],
                "mergeable": "MERGEABLE", "autoMergeRequest": {"mergeMethod": "REBASE"}, "comments": [], **more}
    s["prs"] += [their(12, "012-sort-drafts", "Sort <b>drafts</b>"),
                 their(13, "013-fork", "Fork", isCrossRepository=True),
                 their(14, "not-a-change", "Other")]
    save(s)

    cache = root / ".git" / "sdlc-pull-requests.json"
    record = root / ".git" / "sdlc-proposals.json"
    def status(label, **more):
        out = sd(root, "status", **more)
        print(f"--- status: {label}")
        for ln in out.splitlines():
            if ln.startswith("    001") or "On the remote" in ln or "012-" in ln or "013-" in ln or "GitHub" in ln or "not-a-change" in ln:
                print(ln)

    before = record.read_bytes()
    status("first")
    views = lambda: len([c for c in state()["calls"] if c[:2] == ["pr", "view"]])
    lists = lambda: len([c for c in state()["calls"] if c[:2] == ["pr", "list"] and "--head" not in c])
    v, l = views(), lists()
    status("second, within the interval")
    print("views/lists added:", views() - v, lists() - l, "record unchanged:", before == record.read_bytes())

    def pr(**more):
        s = state()
        for p in s["prs"]:
            if p["number"] == mine:
                p.update(more)
        save(s)

    for label, more in [
        ("changes requested", {"latestReviews": [{"state": "CHANGES_REQUESTED"}]}),
        ("behind + auto off", {"latestReviews": [], "mergeStateStatus": "BEHIND", "autoMergeRequest": None}),
        ("merged", {"state": "MERGED"}),
    ]:
        pr(**more); cache.unlink()
        status(label)
    pr(state="OPEN", mergeStateStatus="CLEAN")
    cache.unlink()
    status("gh fails", FAKE_GH_FAIL_PR="view,list")
    cache.unlink()

    # The board as a person runs it
    sock = socket.socket(); sock.bind(("127.0.0.1", 0)); port = sock.getsockname()[1]; sock.close()
    def snap():
        return {str(p): hashlib.sha1(p.read_bytes()).hexdigest() for p in root.rglob("*") if p.is_file()}
    b = subprocess.Popen(["uv", "run", "--quiet", "--script", SD, "board", "--port", str(port), "--no-open"],
                         cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    def poll():
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/state.json", timeout=20) as r:
            return json.load(r)
    try:
        for _ in range(100):
            try:
                first = poll(); break
            except OSError:
                if b.poll() is not None:
                    print(b.stdout.read()); raise SystemExit("board ended")
                time.sleep(0.1)
        was = snap()
        def show(st):
            c = st["changes"][0]
            print(" card:", c["column"], c["needs"] if "needs" in c else None, c["proposal"])
            print(" remote:", st["remote_changes"], "| note:", st["remote_note"], "| changes:", len(st["changes"]))
        print("--- board first poll"); show(first)
        time.sleep(2)
        print("--- board later poll"); show(poll())
        print("board wrote nothing:", was == snap(), "cache exists:", cache.exists())
    finally:
        b.terminate(); b.wait(timeout=20)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL
Exit: 1
Output:
        001  thing                        → changes requested: make them, then /sdlc:ship 001 and /sdlc:close 001  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: behind + auto off
        001  thing                        → in review, behind its base, auto-merge is off: /sdlc:close 001 brings it up to date  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: merged
        001  thing                        → merged: /sdlc:close 001 finishes it  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: gh fails
        001  thing                        → waiting on review: /sdlc:close 001 once it has merged (GitHub couldn't be read: boom)  https://github.com/o/r/pull/1001
    ■ On the remote: 0
        GitHub's open pull requests couldn't be read: boom
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,pr-check,
    sdlc.py: error: unrecognized arguments: --no-open

    board ended

### Call 12

Command:
    mkdir /tmp/b536.QCu1pL/run2 && uv run --quiet --no-project python -c "p='/tmp/b536.QCu1pL/e2e.py';s=open(p).read().replace(', \"--no-open\"','');open(p,'w').write(s)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL/run2
Exit: 0
Output:
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: behind + auto off
        001  thing                        → in review, behind its base, auto-merge is off: /sdlc:close 001 brings it up to date  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: merged
        001  thing                        → merged: /sdlc:close 001 finishes it  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: gh fails
        001  thing                        → waiting on review: /sdlc:close 001 once it has merged (GitHub couldn't be read: boom)  https://github.com/o/r/pull/1001
    ■ On the remote: 0
        GitHub's open pull requests couldn't be read: boom
    --- board first poll
     card: landing [] {'said': 'waiting on review: /sdlc:close 001 once it has merged (not read yet)', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [] | note: GitHub's open pull requests aren't read yet | changes: 1
    --- board later poll
     card: landing [] {'said': 'in review, auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close 001', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [{'change': '012-sort-drafts', 'title': 'Sort <b>drafts</b>', 'said': 'approved by 1, checks passing', 'url': 'https://github.com/o/r/pull/12', 'command': 'sdlc.py checkout 012'}] | note: None | changes: 1
    board wrote nothing: True cache exists: False

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; git diff HEAD -- docs AGENTS.md
Exit: 0
Output:
     land. `status --json` gives the same as `train`: `changes` (`change`, `state`, `step`, `after`,
     `waits`), `running` and `command`, or null with no train, or one whose state won't read.

    -`■ On the remote`, after that and printed only when it holds a change, lists each change whose
    -branch is on the remote with no checkout here and no `Close` or `Drop` on the base branch, as
    -`NNN-slug → sdlc.py checkout NNN`. It reads what was last fetched and never fetches, so a branch
    -pushed since shows after a `git fetch`.
    +`■ On the remote`, after that and printed only when it holds a change or a reason below, lists each
    +change whose branch is on the remote with no checkout here and no `Close` or `Drop` on the base
    +branch, as `NNN-slug → sdlc.py checkout NNN`. It reads what was last fetched and never fetches, so a
    +branch pushed since shows after a `git fetch`. Where `[git] land = "pr"`, a branch whose pull request
    +is open also has what GitHub says of it and its link, `NNN-slug  approved by 1, checks passing →
    +sdlc.py checkout NNN  <link>`, one never fetched included, but none whose change has a folder here.
    +The board shows those with a pull request, a card each with its title, in a section of its own under
    +the flow, `On the remote`. None is counted as open work here, in either place. When the list of pull
    +requests couldn't be read, isn't read yet or was cut at the newest 100, the section says so, so a
    +missing one is never taken for none (*Landing through a pull request* says how often it is read).

     `■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
     change at `build` left idle at a step only its supervisor takes: its line, and under it `stalled at

### Call 15

Command:
    mkdir /tmp/b536.QCu1pL/run3 && uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL/run3
Exit: 0
Output:
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: behind + auto off
        001  thing                        → in review, behind its base, auto-merge is off: /sdlc:close 001 brings it up to date  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: merged
        001  thing                        → merged: /sdlc:close 001 finishes it  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: gh fails
        001  thing                        → waiting on review: /sdlc:close 001 once it has merged (GitHub couldn't be read: boom)  https://github.com/o/r/pull/1001
    ■ On the remote: 0
        GitHub's open pull requests couldn't be read: boom
    --- board first poll
     card: landing [] {'said': 'waiting on review: /sdlc:close 001 once it has merged (not read yet)', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [] | note: GitHub's open pull requests aren't read yet | changes: 1
    --- board later poll
     card: landing [] {'said': 'in review, auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close 001', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [{'change': '012-sort-drafts', 'title': 'Sort <b>drafts</b>', 'said': 'approved by 1, checks passing', 'url': 'https://github.com/o/r/pull/12', 'command': 'sdlc.py checkout 012'}] | note: None | changes: 1
    board wrote nothing: True cache exists: False

