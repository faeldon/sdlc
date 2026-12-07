# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cb5a53c0-802a-4b22-afde-97c7967819fe
Task: land-review

### Call 1

Command:
    ls .sdlc/work/307-retro-figure-gaps .sdlc/work/307-retro-figure-gaps/build .sdlc/work/307-retro-figure-gaps/reviews/* && git log --oneline f133fc8b9d1f25080a6bb58cca7ab8c8ac21ce72..HEAD && git diff --stat f133fc8b9d1f25080a6bb58cca7ab8c8ac21ce72...HEAD
Exit: 0
Output:
     .../work/307-retro-figure-gaps/runs/spec-draft.md  |  151 ++
     .../307-retro-figure-gaps/runs/spec-questions.md   |   14 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/307-retro-figure-gaps/runs/step.md      |    6 +
     .sdlc/work/307-retro-figure-gaps/spec.md           |  151 ++
     docs/PROCESS.md                                    |    2 +-
     docs/REFERENCE.md                                  |   37 +-
     scripts/closing.py                                 |    5 +-
     scripts/factory_records.py                         |   34 +-
     scripts/metrics.py                                 |    4 +-
     scripts/retro.py                                   |  188 +-
     scripts/sdlc.py                                    |  139 +-
     skills/spec/SKILL.md                               |   11 +-
     tests/test_archive.py                              |   91 +-
     tests/test_modules.py                              |   22 +
     tests/test_retro.py                                |  203 ++
     tests/test_sdlc.py                                 |   68 +
     tests/test_skills.py                               |   14 +
     tests/test_surface.py                              |  130 +
     82 files changed, 7038 insertions(+), 43 deletions(-)

### Call 2

Command:
    ls .sdlc/work/307-retro-figure-gaps/checks.md; git diff f133fc8b9d1f25080a6bb58cca7ab8c8ac21ce72...HEAD -- scripts skills docs; git status --short
Exit: 0
Output:
       plan -->|Tier 2, factory| fspec["/sdlc-factory:spec<br/>calls: config, start, fresh, agent, write-spec, stage"]
       spec --> wspec["WAIT: /sdlc:spec"]
       fspec --> wfspec["WAIT: /sdlc-factory:spec"]
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index e5e5121e..1bbefdba 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -1418,7 +1418,12 @@ kind of line. A skill's use is the runs on its `Sdlc-Skill` lines, a command's t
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
    git status --short; grep -n "def \(run\|repo\|world\)\b\|^def test_" tests/test_archive.py | grep -i "hand" ; grep -n "def test_.*\(fixe\|titled\|milestone_whose\|autonomy\|autopilot_overturn\|surface_keys\|every_run\|mark_spec\)" tests/*.py
Exit: 0
Output:
    tests/test_retro.py:3349:def test_autonomy_counts_read_each_ledger_answer_by_its_mark() -> None:
    tests/test_retro.py:3390:def test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line() -> None:
    tests/test_retro.py:3404:def test_autonomy_counts_tell_a_landing_mend_from_a_build_mend() -> None:
    tests/test_retro.py:3414:def test_autonomy_counts_read_each_mend_cause() -> None:
    tests/test_retro.py:3631:def test_retro_autonomy_leaves_hand_built_changes_out(tmp_path: Path) -> None:
    tests/test_retro.py:3672:def test_retro_autonomy_counts_autopilot_overturns(tmp_path: Path) -> None:
    tests/test_retro.py:3706:def test_autonomy_text_names_autopilot_overturns() -> None:
    tests/test_retro.py:3738:def test_retro_autonomy_counts_auto_landed_from_the_change_commit(tmp_path: Path) -> None:
    tests/test_retro.py:3766:def test_retro_autonomy_names_stops_by_cause(tmp_path: Path) -> None:
    tests/test_retro.py:3785:def test_autonomy_text_names_stops_by_cause() -> None:
    tests/test_retro.py:3816:def test_retro_autonomy_rates_kept_defaults_without_the_landings_yes(tmp_path: Path) -> None:
    tests/test_retro.py:3840:def test_retro_autonomy_says_a_decision_it_cannot_read(tmp_path: Path) -> None:
    tests/test_retro.py:3854:def test_retro_says_what_autonomy_cannot_count(tmp_path: Path) -> None:
    tests/test_retro.py:5176:def test_the_pillar_sections_show_autonomy_pipeline_and_cost(tmp_path: Path) -> None:
    tests/test_ship_rounds.py:319:def test_preflight_fixes_writes_nothing(deep, monkeypatch, capsys) -> None:
    tests/test_ship_rounds.py:340:def test_preflight_fixes_is_refused_with_question_or_preview(
    tests/test_ship_rounds.py:442:def test_a_fixes_round_note_counts_as_the_fresh_review_ran(deep, monkeypatch, capsys) -> None:
    tests/test_surface.py:324:def test_the_scan_tells_every_run_reads_from_branch_reads() -> None:
    tests/test_surface.py:343:def test_surface_keys_say_when_they_are_read(tmp_path: Path, monkeypatch) -> None:
    tests/test_train.py:2899:def test_train_begin_refuses_a_bad_fix(tmp_path, capsys, by, fixes, says) -> None:

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py retro --help; uv run --quiet --script scripts/sdlc.py close --help; uv run --quiet --script scripts/sdlc.py ship --help; cat .sdlc/config.toml; grep -n "def _repo\|def repo\|def _spec\|def _hand" tests/test_archive.py tests/test_sdlc.py | head -30
Exit: 0
Output:
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the four scripts,
    # with the commits since the last retrospective that rewrote some of it and its size, read from
    # the base branch. Then comment health for the Quality pillar, Cost its guardrail: each script's
    # comment density and the files outside 0.10-0.40, docstring coverage of long and hot functions,
    # the share of comments that narrate their line, and comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    tests/test_sdlc.py:747:def _repo(tmp_path: Path, trunk: str = "main") -> Path:
    tests/test_archive.py:52:def _repo(tmp_path: Path, github: bool = True, trunk: str = "main") -> Path:
    tests/test_archive.py:2923:def _spec_line(root: Path) -> str:

### Call 5

Command:
    sed -n 280,320p tests/test_adoption.py; sed -n 1,60p tests/test_adoption.py | tail -30; cat .sdlc/work/307-retro-figure-gaps/notes.md
Exit: 0
Output:
            check=True,
            env=os.environ | GIT_ID,
        )
        return out.stdout.strip()


    def _track(root: Path, remote: Path, trunk: str) -> None:
        """Give `root` an origin holding `trunk`, with `origin/HEAD` naming it, as a clone has."""
        _git(root, "remote", "add", "origin", str(remote))
        _git(root, "push", "-q", "origin", trunk)
        _git(root, "remote", "set-head", "origin", trunk)
    # Notes

    - [x] A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory now gets
      its drift too (round 3, D1: `sdlc.with_hand_spec()` falls back whenever `spec_counts()` has
      no writer, keeping the run's own fields).
    - [x] `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer → dropped: a rare miscount that the spec's design already states, and core can't run the factory's placeholder pass to fix it
      holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who
      re-ticks such a line with autopilot's same answer reads as `overturned`. Rare, and stated in
      the spec's design; a fix would compare after the same placeholder pass, which core can't run.

### Call 6

Command:
    sed -n 1095,1180p tests/test_retro.py; grep -n "Groups:" tests/test_retro.py | head -5; grep -n '"direction"' scripts/sdlc.py | head
Exit: 0
Output:
        _close(root, "011-keep-one-draft", idea="[2026-10-01] [seed] Reopen drafts from the list")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "DIRECTION.md").write_text(
            '## Milestones\n\n### M1. Drafts\n\nGroups: "Reopen drafts from the list"\n',
            encoding="utf-8",
        )
        rows = _retro(root)["direction"]["milestones"]["M1"]
        assert [(r["verdict"], r.get("change")) for r in rows] == [("shipped", "011-keep-one-draft")]


    933:Groups: 011-keep-one-draft, "Reopen drafts from the list"
    939:Groups: 014
    1014:        '### M1. One draft\n\nGroups: 011, "Reopen drafts"\nServes: G1, O4 and then some\n'
    1016:        "### M2. Titles\n\nGroups: 012\n\n"
    1031:        "## Goals\n\n- G1. Kept\n\n## Milestones\n\n### M1. One\n\nGroups: 011\n",
    276:        "direction": ".sdlc/DIRECTION.md",
    385:    "process", "review", "policy", "health", "direction", "project", "product", "insights",
    693:    optional = ("direction", "project", "product", "health", "insights")
    8058:    path = home / cfg["docs"]["direction"]
    12286:                          "direction": direction_open(home, cfg),

### Call 7

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.sh" <<'EOF'
    set -e
    SDLC="$1/scripts/sdlc.py"
    R=$(mktemp -d)/repo
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
    run() { uv run --quiet --script "$SDLC" "$@"; }
    mkdir -p "$R" && cd "$R"
    echo x > README.md; echo .claude/worktrees/ > .gitignore
    git init -q -b main && git add -A && git commit -qm init
    BUG=$(run next-entry)
    mkdir -p .sdlc/work
    printf '# Inbox\n\n## [%s] [bug] The report loses its last row\n\nIt does.\n\nSeverity: high\nPaths: report.txt\n' "$BUG" > .sdlc/work/inbox.md
    printf '## Milestones\n\n### M1. Bugs\n\nGroups: %s\n' "$BUG" > .sdlc/DIRECTION.md
    git add .sdlc/DIRECTION.md && git commit -qm direction
    run inbox-commit >/dev/null
    run new fix-report --tier 2 --worktree >/dev/null
    T="$R/.claude/worktrees/001-fix-report"; F="$T/.sdlc/work/001-fix-report"
    cd "$T"
    echo "--- refusal on scaffold"; run mark-spec 001 || echo "exit $?"
    printf -- '---\nid: 001\nslug: fix-report\nkind: spec\n---\n\n# 001 - spec\n\n## Requirements\n\n1. **R1.** keeps every row.\n2. **R2.** keeps order.\n' > "$F/spec.md"
    printf '# plan\n\n## Steps\n\n1. do it\n' > "$F/plan.md"
    sed -i '' -e 's/^impact:$/impact: patch/' -e "s/^depends_on:$/depends_on:\\
    fixes: [$BUG]/" "$F/intent.md"
    echo "--- mark"; run mark-spec 001
    grep -nE '^(id|spec_hash|fixes):' "$F/intent.md"; git hash-object "$F/spec.md"
    echo "--- refusal on base"; (cd "$R" && run mark-spec 001) || echo "exit $?"
    sed -i '' 's/keeps order\./keeps the order given./' "$F/spec.md"
    echo every row > report.txt
    echo "--- ship"; run ship 001 || echo "ship exit $?"
    git log -1 --format=%s
    cd "$R"
    echo "--- close"; run close 001 || echo "close exit $?"
    echo "--- trailers"; git log -3 --format='%s%n%(trailers)'
    echo "--- retro"; run retro > "$R/../retro.json"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d["direction"]["milestones"]); print(d["autonomy"]["autopilot_overturned"] if d.get("autonomy") else d.get("autonomy")); print(d["spec"]["n"], d["spec"]["where"])' "$R/../retro.json"
    EOF
    bash "$S/e2e.sh" "$PWD"
Exit: 0
Output:
        "<tmp>/tmp.7ume4dqu7F/repo/.claude/worktrees/001-fix-report has uncommitted or untracked files"
      ],
      "done": [],
      "skipped": [],
      "worktree": "<tmp>/tmp.7ume4dqu7F/repo/.claude/worktrees/001-fix-report",
      "branch": "001-fix-report",
      "kind": "plan"
    }
    close exit 1
    --- trailers
    File 2026-12-08-1

    direction

    init

    --- retro
    {'M1': [{'entry': '2026-12-08-1', 'kind': 'seed', 'verdict': 'open'}]}
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}
    0 {'at_yes': 0, 'in_build': 0, 'after_yes': 0, 'n': 0}

### Call 8

Command:
    sed -n 320,350p tests/test_adoption.py; grep -n "Behaviour check:" tests/test_adoption.py | head
Exit: 0
Output:
        closed = _run(root, "close", "001")
        assert closed.returncode == 0, closed.stdout + closed.stderr
        body = _git(root, "log", "-1", "--format=%B")
        today = bug_id.rsplit("-", 1)[0]
        assert f"Sdlc-Fixes: {bug_id} severity=high reported={today} introduced_by=unknown" in body
        assert bug_id not in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
        assert ".sdlc/work/inbox.md" in _git(root, "show", "--name-only", "--format=").splitlines()
        bugs = json.loads(_run(root, "retro").stdout)["bugs"]
        assert bugs["fixed"] == {"high": 1} and bugs["open"] == [] and bugs["unattributed"] == 1


    @TRUNKS
    def test_a_bare_repo_releases_and_publishes_what_it_closed(tmp_path: Path, trunk: str) -> None:
        """The release loop after the change loop: one change closed with `impact: minor`, then a
        release that reads it from history and a publish to a remote, here a bare repo on disk."""
        root = tmp_path / "bare"
        root.mkdir()
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / "VERSION").write_text('version = "0.1.0"\n', encoding="utf-8")
        (root / ".sdlc").mkdir(exist_ok=True)

### Call 9

Command:
    S=<tmp>/tmp.Z6VLf4Vn8X && python3 -I - "$S/e2e.sh" <<'EOF'
    import sys
    p=sys.argv[1]; t=open(p).read()
    t=t.replace('echo "--- ship"; run ship 001 || echo "ship exit $?"\n',
     'printf \'# Findings\\n\\nBehaviour check: ran\\n\' > "$F/findings.md"\necho "--- ship"; run ship 001 --add report.txt || echo "ship exit $?"\ngit commit -qm "ship 001"\n')
    open(p,'w').write(t)
    EOF
    bash "$S/e2e.sh" "$PWD"
Exit: 1
Output:
    --- refusal on base
    {
      "change": null,
      "spec_hash": null,
      "refusals": [
        "this checkout is on the base branch main: mark a spec from its change's worktree"
      ]
    }
    exit 1
    --- ship
    ⚠  001-fix-report's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.
    ship exit 1
    On branch 001-fix-report
    Untracked files:
      (use "git add <file>..." to include in what will be committed)
    	.sdlc/last-id
    	.sdlc/work/001-fix-report/
    	report.txt

    nothing added to commit but untracked files present (use "git add" to track)

### Call 10

Command:
    S=<tmp>/tmp.Z6VLf4Vn8X && python3 -I - "$S/e2e.sh" <<'EOF'
    import sys
    p=sys.argv[1]; t=open(p).read()
    t=t.replace('Behaviour check: ran\\n', 'Behaviour check: ran\\nDocs review: skipped, scratch\\nSecurity review: skipped, scratch\\nUI review: skipped, scratch\\nUX review: skipped, scratch\\n')
    open(p,'w').write(t)
    EOF
    bash "$S/e2e.sh" "$PWD"
Exit: 0
Output:
    Close 001-fix-report
    Sdlc-Mode: manual
    Sdlc-Coverage: none: no transcripts for this repo
    Sdlc-Totals: elapsed=430 required=5 target=6 allowance=1
    Sdlc-Rework: final=1
    Sdlc-Happy: intent=unknown design=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0
    Sdlc-Lead: lead=0 ready_wait=0 source=git
    Sdlc-Runtime: plugin=1.13.0
    Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2
    Sdlc-Base: 6dd216c08c2c8c8993c6ecca5ed56d39b42c41ca
    Sdlc-Fixes: 2026-12-08-1 severity=high reported=2026-12-08 introduced_by=unknown paths=report.txt

    ship 001

    File 2026-12-08-1

    --- retro
    {'M1': [{'entry': '2026-12-08-1', 'kind': 'seed', 'verdict': 'shipped', 'change': '001-fix-report', 'date': '2026-12-08'}]}
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}
    1 {'at_yes': 0, 'in_build': 0, 'after_yes': 1, 'n': 1}

### Call 11

Command:
    S=<tmp>/tmp.Z6VLf4Vn8X && cat > "$S/retro.sh" <<'EOF'
    set -e
    WT="$1"; C=$(mktemp -d)/clone
    git clone -q "$WT" "$C"
    cd "$C"
    git checkout -q -B main f133fc8b9d1f25080a6bb58cca7ab8c8ac21ce72
    python3 -I - <<'PY'
    import re
    p=".sdlc/config.toml"; t=open(p).read()
    t=t[:t.index("[retro]")] + '[retro]\ntest_paths = ["tests/"]\n'
    t=t.replace('target = "github"','target = "none"')
    open(p,"w").write(t)
    PY
    uv run --quiet --script "$WT/scripts/sdlc.py" retro > ../retro.json
    python3 -I - ../retro.json <<'PY'
    import json,sys,collections
    d=json.load(open(sys.argv[1]))
    for m,rows in d["direction"]["milestones"].items():
        print(m,[(r["entry"],r["verdict"],r.get("change")) for r in rows if r["kind"]=="seed"])
    print("autopilot_overturned", d["autonomy"]["autopilot_overturned"])
    print("overturned", d["autonomy"]["overturned"])
    keys=[i for i in d["surface"]["items"] if i["kind"]=="key"]
    print(collections.Counter(i.get("read_on") for i in keys))
    for i in keys: print(i["name"], i.get("read_on"), i.get("state"))
    print("spec", d["spec"]["n"], d["spec"]["from_history"], d["spec"]["where"])
    PY
    uv run --quiet --script "$WT/scripts/sdlc.py" retro --report > ../report.md
    grep -nE "Autopilot's calls overturned|keys read on every" ../report.md
    git -C "$C" status --short
    EOF
    bash "$S/retro.sh" "$PWD"
Exit: 0
Output:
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
    spec 8 0 {'at_yes': 0, 'in_build': 0, 'after_yes': 0, 'n': 8}
    191:- Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.
    300:The plugin's surface used: 0.65 (skills 0.43, commands 0.31, keys 0.93); keys read on every run 18, only on a branch 24.
     M .sdlc/config.toml

### Call 12

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_a_bug_a_change_fixed_reads_shipped_under_its_milestone tests/test_retro.py::test_a_titled_group_ref_is_not_matched_by_a_fix_id tests/test_retro.py::test_a_milestone_whose_bug_was_fixed_follows_through_as_done tests/test_retro.py::test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line tests/test_retro.py::test_retro_autonomy_counts_autopilot_overturns tests/test_retro.py::test_autonomy_text_names_autopilot_overturns tests/test_retro.py::test_retro_says_what_autonomy_cannot_count tests/test_modules.py::test_autopilot_note_line_copy_matches tests/test_surface.py::test_the_scan_tells_every_run_reads_from_branch_reads tests/test_surface.py::test_surface_keys_say_when_they_are_read tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md tests/test_sdlc.py::test_mark_spec_refuses_and_writes_nothing tests/test_skills.py::test_spec_marks_the_spec_after_its_wait
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........................                                                [100%]
    25 passed in 12.98s

### Call 13

Command:
    bash <tmp>/tmp.Z6VLf4Vn8X/e2e.sh "$PWD"
Exit: 0
Output:
    Close 001-fix-report
    Sdlc-Mode: manual
    Sdlc-Coverage: none: no transcripts for this repo
    Sdlc-Totals: elapsed=431 required=5 target=6 allowance=1
    Sdlc-Rework: final=1
    Sdlc-Happy: intent=unknown design=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0
    Sdlc-Lead: lead=0 ready_wait=0 source=git
    Sdlc-Runtime: plugin=1.13.0
    Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2
    Sdlc-Base: e62c67542544526ef262518f18709f29d08bdb79
    Sdlc-Fixes: 2026-12-08-1 severity=high reported=2026-12-08 introduced_by=unknown paths=report.txt

    ship 001

    File 2026-12-08-1

    --- retro
    {'M1': [{'entry': '2026-12-08-1', 'kind': 'seed', 'verdict': 'shipped', 'change': '001-fix-report', 'date': '2026-12-08'}]}
    {'overturned': 0, 'stood': 0, 'n': 0, 'rate': None, 'unread': 0, 'missing': "a later change's reversal of a landed call: no record names the call it reverses"}
    1 {'at_yes': 0, 'in_build': 0, 'after_yes': 1, 'n': 1}

### Call 14

Command:
    bash <tmp>/tmp.Z6VLf4Vn8X/retro.sh "$PWD"
Exit: 0
Output:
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
    spec 8 0 {'at_yes': 0, 'in_build': 0, 'after_yes': 0, 'n': 8}
    191:- Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.
    300:The plugin's surface used: 0.65 (skills 0.43, commands 0.31, keys 0.93); keys read on every run 18, only on a branch 24.
     M .sdlc/config.toml

### Call 15

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/307-retro-figure-gaps/runs/land-step.md
     M .sdlc/work/307-retro-figure-gaps/runs/land-times.jsonl
     M .sdlc/work/307-retro-figure-gaps/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/307-retro-figure-gaps/build/land-1.gate.md

