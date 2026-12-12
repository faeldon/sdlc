# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f12eccc3-6e2d-4b49-84b3-229cd1046033
Task: review

### Call 1

Command:
    ls .sdlc/work/342-cost-by-plugin-version .sdlc/work/342-cost-by-plugin-version/build .sdlc/work/342-cost-by-plugin-version/reviews 2>/dev/null; git log --oneline -8; git status --short
Exit: 0
Output:
    intent.md
    runs

    .sdlc/work/342-cost-by-plugin-version/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named
     M docs/REFERENCE.md
     M scripts/retro.py
     M tests/test_retro.py
    ?? .sdlc/work/342-cost-by-plugin-version/

### Call 2

Command:
    git diff; ls .sdlc/work/342-cost-by-plugin-version/runs
Exit: 0
Output:
    +    assert "| 2 | 1.9.0 | 2 | 2 | 4 |" in rows
    +    (tmp_path / "bare").mkdir()
    +    bare = _repo(tmp_path / "bare")
    +    _close(bare, "001-reopen-drafts", trailers=FACTORY, texts={
    +        ".sdlc/work/001-reopen-drafts/runs/costs.jsonl": _row("s", 1.0, task="build") + "\n",
    +    })  # fmt: skip
    +    text = _part(_report(bare), "Cost")
    +    assert "No landed change with dollars recorded its plugin version." in text
    +    assert "| Tier | Plugin |" not in text
    +
    +
     # ---------------------------------------------------------------- by way of building (176)

     WAYS = ("factory", "manual", "unknown")
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md

### Call 3

Command:
    cat .sdlc/config.toml; grep -n "def cmd_retro\b" -A90 scripts/retro.py | head -150; grep -n '"retro"' -B3 -A25 scripts/sdlc.py | head -60
Exit: 0
Output:
    334-        "indicators": [],
    335-        # Host commands each printing a JUnit XML report of the test suite on stdout (run it, `cat`
    336-        # a report the gate left, fetch CI's), run by `retro` from the repo root: the run times
    337-        # the pruning pass reads. The format, never the runner, is the plugin's.
    338-        "test_times": [],
    339-        # The paths that are tests, and docs, when the conventions (`scripts/indicators.py`)
    340-        # misread the host's layout: `dir/` prefixes or globs. Unset, the conventions.
    341-        "test_paths": [],
    342-        "doc_paths": [],
    343-    },
    344-    # What /sdlc:close records about a change, as trailers on its Close commit (scripts/metrics.py).
    345-    "metrics": {
    346-        "transcripts": True,  # read this repo's Claude Code transcripts, for numbers only
    347-        "idle_minutes": 30,  # a wait longer than this is the person away, not answering
    348-        # The stops beyond a change's gates its person should expect: each change's target is the
    349-        # gates its tier and way of running pass, plus this.
    350-        "stop_allowance": 1,
    351-    },
    352-    "review": {
    --

### Call 4

Command:
    ls .sdlc; cat .sdlc/work/342-cost-by-plugin-version/checks.md
Exit: 1
Output:
    __pycache__
    comment-health.py
    config.toml
    deprecations.toml
    DIRECTION.md
    evidence.py
    factory.toml
    function-heat.py
    PRODUCT.md
    retros
    REVIEW.md
    round-tests.py
    SDLC.md
    setup.json
    work
    cat: .sdlc/work/342-cost-by-plugin-version/checks.md: No such file or directory

### Call 5

Command:
    grep -n 'add_parser("retro"' -A20 scripts/sdlc.py; grep -n "def _evidence\b\|_evidence(\|def retro\b\|test_times" scripts/retro.py | head -30
Exit: 0
Output:
    60:# A `retro.test_times` command's limits: a suite's JUnit report runs to megabytes, and a run that
    193:def _evidence(
    231:    """The suite's run times, from `retro.test_times`: each command's JUnit XML report through
    232:    `_evidence()` at `TIMES_TIMEOUT` and `TIMES_LIMIT`, read by `indicators.junit_times()`, every
    239:    for ran in _evidence(home, commands, timeout=TIMES_TIMEOUT, limit=TIMES_LIMIT):
    296:    times = _times(home, cfg["retro"]["test_times"])
    349:        "evidence": _evidence(home, cfg["retro"]["evidence"]),
    2984:    own repo; and the host's `retro.indicators`, run through `_evidence()` as the architecture pass
    2989:    host = _indicator_rows(home, f["since"], _evidence(home, cfg["retro"]["indicators"]))
    3958:def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    4243:    through `_evidence()`. None without a base branch."""
    4270:        "host": _indicator_rows(home, since, _evidence(home, cfg["retro"]["indicators"])),
    4295:    """`_evidence()`'s rows for `retro.indicators`, each read as `indicators.host_rows()`: with
    5113:HOST_COMMANDS = ("evidence", "indicators", "test_times")

### Call 6

Command:
    grep -n '"--insights"\|"--report"\|"--metrics"\|"--json"\|cmd_retro(' -B6 -A4 scripts/sdlc.py | head -60; S=$(mktemp -d); echo $S; git log -1 --format=%H
Exit: 0
Output:
    8472:    arg("--metrics", action="store_true", help=METRICS_HELP),
    8473:    arg("--report", action="store_true", help="the report retro-commit would write, as Markdown"),
    8474-    arg(
    8475:        "--insights",
    8476-        action="store_true",
    8477-        help="each synthesis question with its pillar's figures, as JSON; runs no host command",
    8478-    ),
    8479-)
    8480-def cli_retro(root: Path, home: Path, args) -> int:
    8481:    return retro.cmd_retro(root, args.metrics, args.report, args.insights)
    8482-
    8483-
    8484-@command(
    8485-    "hosts",
    --
    11616-    `claude.cmd`; any failure is `[]` and a reason, never a traceback."""
    11617-    claude = shutil.which("claude")
    11618-    if not claude:
    <tmp>/tmp.C0JXi8VLx1
    6e470b1a4042a744a79f86753247815848f26f53

### Call 7

Command:
    S=<tmp>/tmp.C0JXi8VLx1; git clone -q <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version $S/repo && git -C $S/repo checkout -q -B main 6e470b1a4042a744a79f86753247815848f26f53 && python3 - "$S/repo/.sdlc/config.toml" <<'EOF'
    import sys,re
    p=sys.argv[1]
    t=open(p).read()
    t=t[:t.index("[retro]")]
    t=t.replace('target = "github"','target = "none"')
    open(p,"w",newline="\n").write(t)
    EOF
    git -C $S/repo diff --stat; git -C $S/repo worktree add -q $S/base 6e470b1a4042a744a79f86753247815848f26f53 && echo ok
Exit: 0
Output:
     .sdlc/config.toml | 24 +-----------------------
     1 file changed, 1 insertion(+), 23 deletions(-)
    ok

### Call 8

Command:
    S=<tmp>/tmp.C0JXi8VLx1; cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/new.json && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/old.json && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --report > $S/report.md && uv run --quiet --script $S/base/scripts/sdlc.py retro --report > $S/report-old.md; echo "exit $?"; ls -l $S
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b073g6vht). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-342-cost-by-plugin-version/f12ec
    Session cwd remains <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version; directory changes made by the backgrounded command do not apply to subsequent commands.

### Call 9

Command:
    S=<tmp>/tmp.C0JXi8VLx1; for i in $(seq 58); do test -s $S/report-old.md && break; sleep 10; done; ls -l $S; cat /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-342-cost-by-plugin-version/f12eccc3-6e2d-4b49-84b3-229cd1046033/tasks/b073g6vht.output; uptime
Exit: 0
Output:
    total 944
    drwxr-xr-x@ 27 jafaeldon  staff     864 Dec 12 15:02 base
    -rw-r--r--@  1 jafaeldon  staff  223595 Dec 12 15:06 new.json
    -rw-r--r--@  1 jafaeldon  staff  223310 Dec 12 15:09 old.json
    drwxr-xr-x@ 27 jafaeldon  staff     864 Dec 12 15:02 repo
    -rw-r--r--@  1 jafaeldon  staff   13188 Dec 12 15:13 report-old.md
    -rw-r--r--@  1 jafaeldon  staff   13331 Dec 12 15:11 report.md
    exit 0
    total 944
    drwxr-xr-x@ 27 jafaeldon  staff     864 Dec 12 15:02 base
    -rw-r--r--@  1 jafaeldon  staff  223595 Dec 12 15:06 new.json
    -rw-r--r--@  1 jafaeldon  staff  223310 Dec 12 15:09 old.json
    drwxr-xr-x@ 27 jafaeldon  staff     864 Dec 12 15:02 repo
    -rw-r--r--@  1 jafaeldon  staff   13188 Dec 12 15:13 report-old.md
    -rw-r--r--@  1 jafaeldon  staff   13331 Dec 12 15:11 report.md

    [exited with code 0]
    15:13  up 2 days,  9:11, 2 users, load averages: 94.98 87.40 79.09

### Call 10

Command:
    S=<tmp>/tmp.C0JXi8VLx1; mkdir -p $S/tools && cat > $S/tools/cmp.py <<'EOF'
    import json, sys, subprocess, statistics, re
    S = sys.argv[1]
    n = json.load(open(S + "/new.json"))["cost"]
    o = json.load(open(S + "/old.json"))["cost"]
    pv = n.pop("per_version")
    print("changes keys:", sorted(n["changes"][0]))
    diff = [k for k in set(n) | set(o) if n.get(k) != o.get(k)]
    print("cost keys differing besides per_version:", diff)
    print("per_change:", json.dumps(n["per_change"]))
    print("per_version:", json.dumps(pv))
    for t, vs in pv.items():
        pc = n["per_change"][t]
        print("tier", t, "n", sum(r["n"] for r in vs.values()), "vs", pc["n"],
              "usd", round(sum(r["usd"]["total"] for r in vs.values()), 2), "vs", pc["usd"]["total"],
              "min", round(sum(r["minutes"]["total"] for r in vs.values()), 2), "vs", pc["minutes"]["total"])
    # independent regroup: plugin= of each Close commit, joined to each change's own figures
    log = subprocess.run(["git", "-C", S + "/repo", "log", "--first-parent", "--format=%x01%s%n%B"],
                         capture_output=True, text=True, check=True).stdout
    ran = {}
    for msg in log.split("\x01")[1:]:
        subj = msg.split("\n", 1)[0]
        if subj.startswith("Close "):
            m = re.search(r"^Sdlc-Runtime:.*?\bplugin=(\S+)", msg, re.M)
            ran.setdefault(subj.split()[1], m.group(1) if m else None)
    groups = {}
    for c in n["changes"]:
        if c.get("dropped") or c.get("usd") is None:
            continue
        name = c.get("change") or c.get("name")
        v = ran.get(name)
        vs = set(v.split(",")) - {""} if v else set()
        key = vs.pop() if len(vs) == 1 else "mixed" if vs else "unrecorded"
        tier = str(c.get("tier") or (c.get("rec") or {}).get("tier"))
        groups.setdefault((tier, key), []).append(c["usd"])
    mine = {k: (len(x), round(statistics.median(x), 4), round(sum(x), 4)) for k, x in groups.items()}
    theirs = {(t, v): (r["n"], r["usd"]["median"], r["usd"]["total"]) for t, vs in pv.items() for v, r in vs.items()}
    print("independent regroup matches:", mine == theirs, len(mine), len(theirs))
    for k in sorted(set(mine) | set(theirs)):
        if mine.get(k) != theirs.get(k):
            print("  differ", k, mine.get(k), theirs.get(k))
    EOF
    python3 -I $S/tools/cmp.py $S
Exit: 0
Output:
    changes keys: ['minutes', 'name', 'parts', 'runs', 'state', 'tier', 'usd']
    cost keys differing besides per_version: []
    per_change: {"2": {"n": 4, "usd": {"median": 11.0129, "total": 46.6552}, "minutes": {"median": 34.5424, "total": 142.9175}}}
    per_version: {"2": {"1.14.1": {"n": 4, "usd": {"median": 11.0129, "total": 46.6552}, "minutes": {"median": 34.5424, "total": 142.9175}}}}
    tier 2 n 4 vs 4 usd 46.66 vs 46.6552 min 142.92 vs 142.9175
    independent regroup matches: True 1 1

### Call 11

Command:
    S=<tmp>/tmp.C0JXi8VLx1; diff $S/report-old.md $S/report.md
Exit: 0
Output:
    192a193,198
    >
    > By plugin version:
    >
    > | Tier | Plugin | Changes | Median dollars | Total dollars |
    > |---|---|---|---|---|
    > | 2 | 1.14.1 | 4 | 11.0129 | 46.6552 |

### Call 12

Command:
    git log --first-parent --format='%h %ad %s' --date=short --grep='^Retrospective ' -3
Exit: 0
Output:
    6fb91754 2026-12-11 Retrospective 2026-12-11
    53830318 2026-12-07 Retrospective 2026-12-07
    c4e14aa9 2026-11-22 Retrospective 2026-11-22

### Call 13

Command:
    S=<tmp>/tmp.C0JXi8VLx1; git -C $S/repo stash list | head -1; cp $S/repo/.sdlc/config.toml $S/tools/config.toml && git -C $S/repo checkout -q -f -B main 6fb91754^ && cp $S/tools/config.toml $S/repo/.sdlc/config.toml && mv $S/new.json $S/new-head.json && cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/new.json && python3 -I $S/tools/cmp.py $S 2>&1 | grep -v '^cost keys' 
Exit: 0
Output:
    changes keys: ['minutes', 'name', 'parts', 'runs', 'state', 'tier', 'usd']
    per_change: {"1": {"n": 22, "usd": {"median": 4.6421, "total": 112.2623}, "minutes": {"median": 23.7619, "total": 575.4393}}, "2": {"n": 24, "usd": {"median": 9.7002, "total": 320.517}, "minutes": {"median": 58.8188, "total": 1710.8923}}}
    per_version: {"1": {"1.13.0": {"n": 21, "usd": {"median": 4.708, "total": 109.8514}, "minutes": {"median": 20.053, "total": 540.1029}}, "1.14.1": {"n": 1, "usd": {"median": 2.4109, "total": 2.4109}, "minutes": {"median": 35.3364, "total": 3
    tier 1 n 22 vs 22 usd 112.26 vs 112.2623 min 575.44 vs 575.4393
    tier 2 n 24 vs 24 usd 320.52 vs 320.517 min 1710.89 vs 1710.8923
    independent regroup matches: True 5 5
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 14

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 22.03s

### Call 15

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/retro.py
     M tests/test_retro.py
    ?? .sdlc/work/342-cost-by-plugin-version/

### Call 16

Command:
    S=<tmp>/tmp.C0JXi8VLx1; cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/new.json && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/old.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 17

Command:
    S=<tmp>/tmp.C0JXi8VLx1; python3 -I $S/tools/cmp.py $S
Exit: 0
Output:
    changes keys: ['minutes', 'name', 'parts', 'runs', 'state', 'tier', 'usd']
    cost keys differing besides per_version: []
    per_change: {"1": {"n": 22, "usd": {"median": 4.6421, "total": 112.2623}, "minutes": {"median": 23.7619, "total": 575.4393}}, "2": {"n": 24, "usd": {"median": 9.7002, "total": 320.517}, "minutes": {"median": 58.8188, "total": 1710.8923}}}
    per_version: {"1": {"1.13.0": {"n": 21, "usd": {"median": 4.708, "total": 109.8514}, "minutes": {"median": 20.053, "total": 540.1029}}, "1.14.1": {"n": 1, "usd": {"median": 2.4109, "total": 2.4109}, "minutes": {"median": 35.3364, "total": 3
    tier 1 n 22 vs 22 usd 112.26 vs 112.2623 min 575.44 vs 575.4393
    tier 2 n 24 vs 24 usd 320.52 vs 320.517 min 1710.89 vs 1710.8923
    independent regroup matches: True 5 5

### Call 18

Command:
    S=<tmp>/tmp.C0JXi8VLx1; git -C $S/repo log -1 --format='%h %s' && git -C $S/repo diff --stat
Exit: 0
Output:
    b31696f4 Close 335-change-folder-paths-ignored
     .sdlc/config.toml | 24 +-----------------------
     1 file changed, 1 insertion(+), 23 deletions(-)

