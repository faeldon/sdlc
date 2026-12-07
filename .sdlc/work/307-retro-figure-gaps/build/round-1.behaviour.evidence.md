# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b9e53e98-91b6-42bd-8002-aca192a94224
Task: review

### Call 1

Command:
    cd .sdlc/work/307-retro-figure-gaps && ls -R . ; git -C . log --oneline -8; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28
     M ../../../docs/PROCESS.md
     M ../../../docs/REFERENCE.md
     M ../../../scripts/closing.py
     M ../../../scripts/factory_records.py
     M ../../../scripts/metrics.py
     M ../../../scripts/retro.py
     M ../../../scripts/sdlc.py
     M ../../../skills/spec/SKILL.md
     M ../../../tests/test_archive.py
     M ../../../tests/test_modules.py
     M ../../../tests/test_retro.py
     M ../../../tests/test_sdlc.py
     M ../../../tests/test_skills.py
     M ../../../tests/test_surface.py
    ?? ./

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/307-retro-figure-gaps && ls .sdlc/work/307-retro-figure-gaps/ ; git diff -- scripts skills docs
Exit: 0
Output:
       plan -->|Tier 2, factory| fspec["/sdlc-factory:spec<br/>calls: config, start, fresh, agent, write-spec, stage"]
       spec --> wspec["WAIT: /sdlc:spec"]
       fspec --> wfspec["WAIT: /sdlc-factory:spec"]
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index eb93027f..962f89e7 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -1405,7 +1405,12 @@ kind of line. A skill's use is the runs on its `Sdlc-Skill` lines, a command's t
     the base branch's `.sdlc/config.toml` setting it, a default alone being no setting, and its
     readers' uses: each `sdlc.py` command that reads it by name, through every function it calls
     (`load_config()` included, so `git.base` and `git.push` are read by every command that loads the
    -config), and each skill whose files name it as `section.key`. A key is `unused` when a reader a
    +config), and each skill whose files name it as `section.key`. A key a command reads carries
    +`read_on`: `every run` when some command reads it at a site no branch, loop, handler, later
    +`and`/`or` operand, comprehension or lambda holds, before any exit, in a function the command
    +reaches by calls made the same way; `branch` when its commands read it only otherwise (a function
    +reached only by being mentioned, a callback or a dispatch table, included). The report's
    +*Simplicity* counts each. A key is `unused` when a reader a
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/config.toml; cat .sdlc/work/307-retro-figure-gaps/notes.md
Exit: 0
Output:
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    # Notes

    - [ ] A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory has a
      `decision.md`, so `factory_records.spec_counts()` gives a dict (with `draft: None`), never None,
      and R8's fallback to `hand_spec_counts()` doesn't run: its `Sdlc-Spec` keeps `model=hand` with
      no drift even when `mark-spec` recorded a `spec_hash:`. The spec scopes the fallback to
      `spec_counts()` returning None; extending it to `draft is None and not writer` would cover this
      case too.
    - [ ] `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer
      holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who
      re-ticks such a line with autopilot's same answer reads as `overturned`. Rare, and stated in
      the spec's design; a fix would compare after the same placeholder pass, which core can't run.

### Call 4

Command:
    W="$PWD"; S=$(mktemp -d); echo "S=$S"; git clone -q "$W" "$S/clone" && git -C "$S/clone" checkout -q main && git -C "$S/clone" log --oneline -1; uv run --quiet --script scripts/sdlc.py retro --help; uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py close --help; uv run --quiet --script scripts/sdlc.py ship --help
Exit: 0
Output:
    options:
      -h, --help  show this help message and exit
      --check     preconditions only, write nothing
    usage: sdlc.py ship [-h] [--leave PATH] [--add PATH] [--fixed IDS]
                        [--through ID] [--confirmed IDS]
                        id

    positional arguments:
      id               the 3-digit id, e.g. 001

    options:
      -h, --help       show this help message and exit
      --leave PATH     a path not to stage, to commit apart; repeatable
      --add PATH       an untracked file outside the change's folder to stage with
                       it; repeatable
      --fixed IDS      the findings a yes approved fixing, `F2,F4`: each must read
                       fixed
      --through ID     the highest finding id the question was asked over
      --confirmed IDS  a factory run's open defaults the yes confirmed as shown,
                       `D2,D3`: ticked

### Call 5

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; cat > $S/strip.py <<'EOF'
    import re, sys, pathlib
    p = pathlib.Path(sys.argv[1]); t = p.read_text()
    t = t[: t.index("[retro]")] + '[retro]\ntest_paths = ["tests/"]\n'
    t = t.replace('target = "github"\n', '')
    p.write_text(t)
    EOF
    python3 -I $S/strip.py $S/clone/.sdlc/config.toml; git -C $S/clone diff --stat; cat > $S/show.py <<'EOF'
    import json, sys, collections
    d = json.load(open(sys.argv[1]))
    print("autopilot_overturned", d["autonomy"]["autopilot_overturned"])
    print("overturned", d["autonomy"]["overturned"])
    print("window", d.get("since"), d["autonomy"].get("n"))
    for m in d["direction"]["milestones"] if isinstance(d["direction"]["milestones"], list) else [d["direction"]["milestones"]]:
        print("milestone", json.dumps(m)[:1500])
    k = [i for i in d["surface"]["items"] if i["kind"] == "key"]
    print(collections.Counter(i.get("read_on") for i in k))
    for i in k: print(i["name"], i.get("read_on"), i.get("state"))
    print("spec", json.dumps(d["spec"])[:1500])
    EOF
    echo ok
Exit: 0
Output:
     .sdlc/config.toml | 20 --------------------
     1 file changed, 20 deletions(-)
    ok

### Call 6

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; W="$PWD"; (cd $S/clone && uv run --quiet --script "$W/scripts/sdlc.py" retro > $S/retro.json); echo $?; python3 -I $S/show.py $S/retro.json
Exit: 0
Output:
    release.publish branch used
    release.deprecations every run used
    release.due_after_changes branch used
    release.due_after_days branch used
    retro.after_releases branch used
    retro.evidence every run used
    retro.indicators branch used
    retro.test_times branch used
    retro.test_paths branch used
    retro.doc_paths branch unmeasured
    metrics.transcripts branch used
    metrics.idle_minutes branch used
    metrics.stop_allowance branch used
    review.sensitive branch used
    review.irreversible branch used
    git.base every run used
    git.attribution every run used
    git.push branch used
    git.nudge_after_changes branch used
    spec {"n": 7, "from_history": 0, "missing_because": {}, "where": {"at_yes": 0, "in_build": 0, "after_yes": 0, "n": 7}, "by_tier": {"2": {"n": 7, "revised": {"share": 0.0, "n": 7}, "drifted": {"share": 0.0, "n": 7}, "untestable": {"share": 0

### Call 7

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; W="$PWD"; (cd $S/clone && uv run --quiet --script "$W/scripts/sdlc.py" retro --report > $S/report.md); echo $?; grep -nE "Autopilot's calls|keys read on every|^## " $S/report.md
Exit: 0
Output:
    0
    14:## Window
    18:## Scorecard
    57:## Insights
    61:## Experience
    69:## Speed
    132:## Quality
    177:## Indicators
    181:## Autonomy
    191:- Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.
    194:## Cost
    226:## Spend
    287:## Simplicity
    297:The plugin's surface used: 0.65 (skills 0.43, commands 0.31, keys 0.93); keys read on every run 18, only on a branch 24.
    305:## Hosts

### Call 8

Command:
    head -30 .sdlc/work/inbox.md | cut -c1-200; grep -n "Groups:" -B3 .sdlc/direction.md | head -20 | cut -c1-200; ls .sdlc; grep -n "def test_a_bug_a_change_fixed_reads_shipped_under_its_milestone" -B30 -A30 tests/test_retro.py
Exit: 0
Output:
    1124-    (root / ".sdlc" / "DIRECTION.md").write_text(
    1125-        "## Milestones\n\n### M1. Bugs\n\nGroups: 2026-10-01-1, 2026-10-01-2, 2026-10-01-3, "
    1126-        "2026-10-01-4\n",
    1127-        encoding="utf-8",
    1128-    )
    1129-    rows = _retro(root)["direction"]["milestones"]["M1"]
    1130-    assert {r["entry"]: (r["verdict"], r.get("change"), r.get("date")) for r in rows} == {
    1131-        "2026-10-01-1": ("shipped", "011-fix-both", "2026-10-03"),
    1132-        "2026-10-01-2": ("shipped", "012-fix-trailer", "2026-10-04"),
    1133-        "2026-10-01-3": ("shipped", "013-fix-intent", "2026-10-05"),
    1134-        "2026-10-01-4": ("vanished", None, None),
    1135-    }
    1136-
    1137-
    1138-def test_a_titled_group_ref_is_not_matched_by_a_fix_id(tmp_path: Path) -> None:
    1139-    """307 R2: a fix names its bug by id; a `Groups:` reference by quoted title is never matched
    1140-    by it, even when the title is the bug's, which the register's history holds."""
    1141-    root = _repo(tmp_path)
    1142-    bug = "## [2026-10-01-1] [bug] Drafts vanish\n\nWhy.\n\n"
    1143-    _filed(root, "# Inbox\n\n" + bug)

### Call 9

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; cat > $S/e2e.sh <<'EOF'
    # usage: e2e.sh <plugin-checkout> <scratch>
    W="$1"; R="$2/host"
    sdlc() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; }
    git init -q -b main "$R" && cd "$R"
    git config user.email t@example.com; git config user.name t
    mkdir -p .sdlc/work
    printf '[commands]\ncheck = "true"\n[git]\nattribution = false\n' > .sdlc/config.toml
    printf '# Ideas\n\n## [2026-10-01-1] [bug] Drafts vanish\n\nThey vanish.\nSeverity: high\n' > .sdlc/work/inbox.md
    printf '# Direction\n\n## Milestones\n\n### M1. Bugs\n\nGroups: 2026-10-01-1\n' > .sdlc/DIRECTION.md
    echo '.claude/worktrees/' > .gitignore
    git add -A; git commit -qm init
    sdlc new reopen-drafts --tier 2 --worktree
    cd .claude/worktrees/001-reopen-drafts
    F=.sdlc/work/001-reopen-drafts
    printf -- '# spec\n\n## Requirements\n\n1. **R1.** Drafts reopen.\n2. **R2.** Drafts stay.\n' > $F/body
    python3 -I - $F <<'PY'
    import sys, re, pathlib
    f = pathlib.Path(sys.argv[1])
    for name in ("intent.md", "plan.md", "spec.md"):
        t = (f / name).read_text()
        head = t[: t.index("\n---", 4) + 4]
        if name == "intent.md":
            head = head.replace("\n---", "\nfixes: [2026-10-01-1]\n---") if "fixes:" not in head else re.sub(r"fixes:.*", "fixes: [2026-10-01-1]", head)
        body = (f / "body").read_text() if name == "spec.md" else "# x\n\n## Problem\n\nDone.\n"
        (f / name).write_text(head + "\n\n" + body)
    (f / "body").unlink()
    PY
    echo "--- mark-spec"; sdlc mark-spec 001; echo "exit $?"
    echo "blob: $(git hash-object $F/spec.md)"; grep -n . $F/intent.md | head -20
    echo "--- mark-spec again after an edit"; echo "3. **R3.** Drafts sort." >> $F/spec.md; sdlc mark-spec 001; grep -c '^spec_hash:' $F/intent.md
    echo "--- drift after approval"; echo "4. **R4.** Drafts export." >> $F/spec.md
    git add -A; git commit -qm work
    echo "--- ship"; sdlc ship 001; echo "exit $?"
    cd "$R"
    echo "--- mark-spec on main"; sdlc mark-spec 001; echo "exit $?"
    echo "--- close"; sdlc close 001; echo "exit $?"
    echo "--- trailers"; git log --first-parent -1 --format=%B
    echo "--- retro"; sdlc retro > "$2/host.json"; echo "exit $?"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d["direction"]["milestones"]); print(d["spec"]["by_model"]); print(d["autonomy"]["autopilot_overturned"])' "$2/host.json"
    EOF
    bash $S/e2e.sh "$PWD" $S
Exit: 0
Output:
        "kept_because": "archive.target is none"
      },
      "refusals": [
        "001-reopen-drafts isn't shipped: <tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md with stage: shipped is missing. Run /sdlc:ship fir
      ],
      "done": [],
      "skipped": [],
      "worktree": "<tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts",
      "branch": "001-reopen-drafts",
      "kind": "plan"
    }
    exit 1
    --- trailers
    init

    --- retro
    exit 0
    {'M1': [{'entry': '2026-10-01-1', 'kind': 'seed', 'verdict': 'open'}]}
    {}
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}

### Call 10

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; cat > $S/finish.sh <<'EOF'
    # usage: finish.sh <plugin-checkout> <scratch>
    W="$1"; R="$2/host"
    sdlc() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; }
    cd "$R/.claude/worktrees/001-reopen-drafts"
    printf '# 001 findings\n\nBehaviour check: skipped, scratch run\n' > .sdlc/work/001-reopen-drafts/findings.md
    echo "--- ship"; sdlc ship 001; echo "exit $?"
    git status --short
    git diff --cached --quiet || git commit -qm 'Drafts reopen'
    cd "$R"
    echo "--- close"; sdlc close 001; echo "exit $?"
    echo "--- trailers"; git log --first-parent -3 --format='== %s%n%b'
    echo "--- retro"; sdlc retro > "$2/host.json"; echo "exit $?"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d["direction"]["milestones"]); print(d["spec"]["by_model"]); print(d["autonomy"]["autopilot_overturned"])' "$2/host.json"
    EOF
    bash $S/finish.sh "$PWD" $S
Exit: 0
Output:
      },
      "refusals": [
        "001-reopen-drafts isn't shipped: <tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md with stage: shipped is missing. Run /sdlc:ship fir
        "<tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts has uncommitted or untracked files"
      ],
      "done": [],
      "skipped": [],
      "worktree": "<tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts",
      "branch": "001-reopen-drafts",
      "kind": "plan"
    }
    exit 1
    --- trailers
    == init

    --- retro
    exit 0
    {'M1': [{'entry': '2026-10-01-1', 'kind': 'seed', 'verdict': 'open'}]}
    {}
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}

### Call 11

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; sed -i '' "s/skipped, scratch run\\\\n'/skipped, scratch run\\\\nDocs review: skipped, scratch run\\\\n'/" $S/finish.sh; bash $S/finish.sh "$PWD" $S
Exit: 0
Output:
      },
      "refusals": [
        "001-reopen-drafts isn't shipped: <tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md with stage: shipped is missing. Run /sdlc:ship fir
        "<tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts has uncommitted or untracked files"
      ],
      "done": [],
      "skipped": [],
      "worktree": "<tmp>/tmp.vWFOtWhkFQ/host/.claude/worktrees/001-reopen-drafts",
      "branch": "001-reopen-drafts",
      "kind": "plan"
    }
    exit 1
    --- trailers
    == init

    --- retro
    exit 0
    {'M1': [{'entry': '2026-10-01-1', 'kind': 'seed', 'verdict': 'open'}]}
    {}
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}

### Call 12

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; sed -i '' "s/^impact:.*/impact: patch/" $S/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md; git -C $S/host/.claude/worktrees/001-reopen-drafts commit -qam impact; bash $S/finish.sh "$PWD" $S
Exit: 0
Output:
    Sdlc-Mode: manual
    Sdlc-Coverage: none: no transcripts for this repo
    Sdlc-Totals: elapsed=30 required=5 target=6 allowance=1
    Sdlc-Rework: final=0
    Sdlc-Happy: intent=unknown design=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0
    Sdlc-Lead: lead=1 ready_wait=0 source=git
    Sdlc-Runtime: plugin=1.13.0
    Sdlc-Spec: requirements=4 model=hand drift=1 drift_reqs=1 drift_ids=R4
    Sdlc-Base: 2f15eee2b6a5c286a7ea60935c8992d22ffab861
    Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=unknown paths=unknown

    == Drafts reopen

    == impact

    --- retro
    exit 0
    {'M1': [{'entry': '2026-10-01-1', 'kind': 'seed', 'verdict': 'shipped', 'change': '001-reopen-drafts', 'date': '2026-12-08'}]}
    {'hand': {'n': 1, 'revised': {'share': None, 'n': 0}, 'drifted': {'share': 1.0, 'n': 1}, 'untestable': {'share': None, 'n': 0}, 'escalated': {'share': None, 'n': 0}, 'restarted': {'share': None, 'n': 0}, 'drift_median': {'median': 1, 'n': 1
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}

### Call 13

Command:
    uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "fixed or titled_group or grouped_seed or seed_named_by_id or mark_spec or marks_the_spec or hand_spec or autonomy or autopilot_note or scan or reader_of_it or every_key_has_a_reader or read_on or when_they_are_read"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ............................................                             [100%]
    44 passed in 39.35s

### Call 14

Command:
    S=<tmp>/tmp.vWFOtWhkFQ; python3 -I - $S <<'EOF'
    import sys, pathlib
    s = pathlib.Path(sys.argv[1])
    a = (s / "e2e.sh").read_text()
    b = (s / "finish.sh").read_text()
    a = a[: a.index('echo "--- ship"')].replace("git add -A; git commit -qm work", "sed -i '' 's/^impact:.*/impact: patch/' $F/intent.md\ngit add -A; git commit -qm work")
    a += 'cd "$R"\necho "--- mark-spec on main"; sdlc mark-spec 001; echo "exit $?"\n'
    b = b[b.index('cd "$R/.claude'):]
    (s / "full.sh").write_text('set -u\n' + a.replace('R="$2/host"', 'R="$2/host2"') + b.replace("host.json", "host2.json"))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 15

Command:
    bash <tmp>/tmp.vWFOtWhkFQ/full.sh "$PWD" <tmp>/tmp.vWFOtWhkFQ
Exit: 0
Output:
    Sdlc-Mode: manual
    Sdlc-Coverage: none: no transcripts for this repo
    Sdlc-Totals: elapsed=31 required=5 target=6 allowance=1
    Sdlc-Rework: final=0
    Sdlc-Happy: intent=unknown design=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0
    Sdlc-Lead: lead=1 ready_wait=0 source=git
    Sdlc-Runtime: plugin=1.13.0
    Sdlc-Spec: requirements=4 model=hand drift=1 drift_reqs=1 drift_ids=R4
    Sdlc-Base: 85641f3398d9a208863cd69504db910b06e3f1fb
    Sdlc-Fixes: 2026-10-01-1 severity=high reported=2026-10-01 introduced_by=unknown paths=unknown

    == Drafts reopen

    == work

    --- retro
    exit 0
    {'M1': [{'entry': '2026-10-01-1', 'kind': 'seed', 'verdict': 'shipped', 'change': '001-reopen-drafts', 'date': '2026-12-08'}]}
    {'hand': {'n': 1, 'revised': {'share': None, 'n': 0}, 'drifted': {'share': 1.0, 'n': 1}, 'untestable': {'share': None, 'n': 0}, 'escalated': {'share': None, 'n': 0}, 'restarted': {'share': None, 'n': 0}, 'drift_median': {'median': 1, 'n': 1
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}

### Call 16

Command:
    git status --short
Exit: 0
Output:
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/spec/SKILL.md
     M tests/test_archive.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_surface.py
    ?? .sdlc/work/307-retro-figure-gaps/

