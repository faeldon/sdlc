# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ba9cc151-cf12-40d2-a343-c6c933131641
Task: review

### Call 1

Command:
    cd .sdlc/work/588-robustness-nits && ls; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 8fdabcbcdc183c6eb12c1722699af90aca697b3b
    Changed: 0bfff616c5a966b41fb1b730fe538ff6a62f923a5f0b771956f09f788aa541f6
    Remote: round_remote
    Build: db34880b4740ba14
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 495.0
    Waited: 0.0
    5625cd42 Close 583-left-out-at-begin-needs-you
    9bee7630 A change the train leaves out at begin shows under Needs you
    eb2f68f7 Close 580-far-behind-conflict-to-the-resolver
    8826ebb6 A far-behind change's conflict at train --begin goes to the resolver
    2412ab47 Update 2026-12-23-21, 2026-12-24-21, 2026-12-24-23, 2026-12-24-26, 2026-12-24-30, 2026-12-25-19, 2026-12-25-26

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/588-robustness-nits && git log --oneline -3 && git diff $(git merge-base HEAD main) --stat | tail; git diff $(git merge-base HEAD main) -- tests/remote_gate.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    -        nothing, since measuring never changes a gate (576)."""
    +        """Merge the times the run's log gives into the kept file, each file's newest, keeping
    +        only the files the tree's suite still has, as `split()` is given them (`suite_files()`,
    +        588), written whole through a temp file and only when it changed; anything failing leaves
    +        the file as it was and prints nothing, since measuring never changes a gate (576)."""
             try:
                 logs = self.gh("run", "view", str(self.run_id), "--repo", self.mirror, "--log")
                 found = log_times(logs.stdout) if not logs.returncode else {}
                 if not found:
                     return
                 path = self.times_file()
    -            merged = read_times(path) | found
    +            had = read_times(path)
    +            suite = {name for name, _ in suite_files(self.root)}
    +            merged = {k: v for k, v in (had | found).items() if k in suite}
    +            if merged == had:
    +                return
                 temp = path.with_name(f"{TIMES_FILE}.{os.getpid()}.tmp")
                 temp.write_text(json.dumps(merged, sort_keys=True, indent=0) + "\n", encoding="utf-8",
                                 newline="\n")  # fmt: skip

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- scripts/closing.py; grep -n "def suite_files" -A12 tests/remote_gate.py; grep -n "stand = \|resuming =" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
             c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
         if c.tidy and c.state != "merged":
    204:def suite_files(root: Path) -> list[tuple[str, int]]:
    205-    """Every file pytest's default `python_files` patterns match under the `testpaths` of
    206-    `root`'s `pyproject.toml`, by its repo path, with its size, sorted; a folder pytest never
    207-    enters (a dot folder, `__pycache__`) is skipped."""
    208-    config = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    209-    paths = config.get("tool", {}).get("pytest", {}).get("ini_options", {}).get("testpaths", ["."])
    210-    found: dict[str, int] = {}
    211-    for top in paths:
    212-        for pattern in ("test_*.py", "*_test.py"):
    213-            for path in (root / top).rglob(pattern):
    214-                rel = path.relative_to(root)
    215-                if any(p.startswith(".") or p == "__pycache__" for p in rel.parts[:-1]):
    216-                    continue
    3321:    resuming = False
    3325:        resuming = bool(state["changes"][folder.name].get("proposing"))
    3555:    stand = shown.get("state") if shown else None
    3556:    resuming = bool(mine.get("proposing"))
    3626:    stand = shown.get("state")

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_remote_gate.py tests/test_land_pr.py tests/test_pull_request.py -k "seconds or times or stale or unfinished" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................                                                  [100%]
    23 passed in 12.96s

