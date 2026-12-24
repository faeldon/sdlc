# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b19bba6d-f061-41b0-bab8-0a1b6ae44de7
Task: rework

### Call 1

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/reviews/round-1/verified.md; sed -n 386,402p docs/REFERENCE.md; sed -n 3340,3352p scripts/sdlc.py; grep -n "every == 300" -B4 -A2 tests/test_pr_reading.py; grep -n "def test_which_pull_requests" -A18 tests/test_pr_reading.py; git grep -n "every five minutes" -- docs README.md skills AGENTS.md scripts
Exit: 0
Output:
    568-    """R13: a change's branch, with no folder here and no end on the base branch."""
    569-    branch, prepare, shows = WAYS[way]
    570-    root = pr._repo(tmp_path)
    571-    if prepare:
    572-        prepare(root, tmp_path, remote)
    573-    listing = {"open": [_said_of(_theirs(12, branch, title="Sort", **GOOD))], "more": False}
    574-    got = sdlc.remote_proposals(root, sdlc.load_config(root)[0], listing)
    575-    line = {"change": THEIRS, "title": "Sort", "said": "approved by 1, checks passing",
    576-            "url": "https://github.com/o/r/pull/12", "command": "sdlc.py checkout 012"}  # fmt: skip
    577-    assert got == ([line] if shows else [], None)
    578-
    579-
    580-def _said_of(one: dict) -> dict:
    581-    """A listed pull request as the tracker gives it."""
    582-    found = sdlc._tracker_module("github").proposal_of(one)
    583-    return {**found, "branch": one["headRefName"], "title": one["title"]}
    584-
    585-
    docs/FEATURES.md:59:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under th
    docs/REFERENCE.md:391:They read it through the tracker, each pull request at most once every five minutes and again at

### Call 2

Command:
    cat > /tmp/p536_i.py <<'EOF'
    from pathlib import Path
    def sub(path, a, b):
        p = Path(path); t = p.read_text(encoding="utf-8")
        assert t.count(a) == 1, (path, t.count(a), a[:80])
        p.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    T = "tests/test_pr_reading.py"
    sub(T, '''    every = sdlc.pr_reading.PR_EVERY
        assert every == 300
    ''', '''    every = sdlc.pr_reading.PR_EVERY
        assert (every, sdlc.pr_reading.PR_TIMEOUT, sdlc.pr_reading.PR_LIMIT) == (300, 10, 100)
    ''')
    sub(T, '''def _said_of(one: dict) -> dict:
    ''', '''def test_the_base_s_history_is_read_only_for_one_with_no_folder(proposed, monkeypatch) -> None:
        """The board asks every two seconds, and a repo's own proposed change is always listed: its
        folder settles it, with no walk of the base branch."""
        asked = []
        real = sdlc._ended_on_base
        monkeypatch.setattr(sdlc, "_ended_on_base", lambda *a: asked.append(a) or real(*a))
        cfg, mine = sdlc.load_config(proposed)[0], _said_of(_theirs(1, NAME))
        assert sdlc.remote_proposals(proposed, cfg, {"open": [mine]}) == ([], None) and not asked
        both = {"open": [mine, _said_of(_theirs(12, THEIRS))]}
        found, _ = sdlc.remote_proposals(proposed, cfg, both)
        assert [p["change"] for p in found] == [THEIRS] and len(asked) == 1


    def _said_of(one: dict) -> dict:
    ''')
    sub("docs/REFERENCE.md", '''They read it through the tracker, each pull request at most once every five minutes and again at
    once after close pushes, and as often one list of the pull requests open into the base branch, the
    newest 100, for the teammates' changes among them (`■ On the remote`, *`.sdlc/work/` and
    worktrees*). `status` gives''', '''They read it through the tracker: `status` and a running board each ask for a pull request at most
    once every five minutes (so at most twice with both in use), and again at once after close pushes,
    and as often for one list of the pull requests open into the base branch, the newest 100, for the
    teammates' changes among them (`■ On the remote`, *`.sdlc/work/` and worktrees*). `status` gives''')
    sub("docs/FEATURES.md", "the step that moves it on, read at most once every five minutes.", "the step that moves it on, each reading it at most once every five minutes.")
    sub("AGENTS.md", "GitHub says now (`proposal_said()`), read through the tracker at most once in `PR_EVERY`", "GitHub says now (`proposal_said()`), each reading the tracker at most once in `PR_EVERY`")
    EOF
    uv run --quiet python /tmp/p536_i.py && uv run --quiet --group dev pytest -q --tb=line tests/test_pr_reading.py -k "history or asks_once" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   AssertionError: assert (([], None) == ([], None)
    FAILED tests/test_pr_reading.py::test_the_base_s_history_is_read_only_for_one_with_no_folder
    1 failed, 1 passed, 96 deselected in 6.04s

### Call 3

Command:
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_checkout.py tests/test_feature_map.py tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_stage_lifecycle.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 24%]
    ........................................................................ [ 30%]
    ........................................................................ [ 36%]
    ........................................................................ [ 42%]
    ........................................................................ [ 48%]
    ........................................................................ [ 55%]
    ........................................................................ [ 61%]
    ........................................................................ [ 67%]
    ........................................................................ [ 73%]
    ........................................................................ [ 79%]
    ........................................................................ [ 85%]
    ........................................................................ [ 91%]
    ........................................................................ [ 97%]
    ........................                                                 [100%]
    1176 passed in 102.15s (0:01:42)

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py accept 536
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say GitHub is read",
          "command": "joined() { tr -s '[:space:]' ' ' < \"$1\"; }\nsays() { joined \"$1\" | grep -qF -- \"$2\" || { echo \"$1 doesn't say: $2\"; exit 1; }; }\nnever() { if joined \"$1\" | grep -qF -- \"$2\"; then echo \"$1 still says: $2\"; ex
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "24055f1d35efedd51da3fe8370730d6150eb7478",
      "problems": [],
      "warnings": []
    }

### Call 5

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    479 files already formatted

### Call 6

Command:
    ! git grep -n -e "each pull request at most once every" -e "moves it on, read at most once" -e "read through the tracker at most once in .PR_EVERY" -- docs AGENTS.md README.md skills scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    shasum scripts/pr_reading.py > /tmp/p536.sums; grep -n "^PR_TIMEOUT\|^PR_LIMIT" scripts/pr_reading.py
Exit: 0
Output:
    54:PR_TIMEOUT = 10  # seconds all the reads of one refresh share
    55:PR_LIMIT = 100  # how many open pull requests the listing asks for, the newest first

### Call 8

Command:
    uv run --quiet --group dev pytest -q --tb=line tests/test_pr_reading.py -k "asks_once" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   assert (300, 20, 50) == (300, 10, 100)
    FAILED tests/test_pr_reading.py::test_status_asks_once_an_interval - assert (...
    1 failed, 97 deselected in 1.63s

### Call 9

Command:
    shasum -c /tmp/p536.sums && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py
Exit: 0
Output:
    scripts/pr_reading.py: OK
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 73%]
    ..........................                                               [100%]
    98 passed in 31.90s

