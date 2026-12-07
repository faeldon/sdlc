# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e484b67b-1541-448f-b224-d1193c6f5154
Task: review

### Call 1

Command:
    cd .sdlc/work/303-held-build-continues && ls -R . && git -C ../../.. status --short && git -C ../../.. log --oneline -5 && git -C ../../.. diff main --stat
Exit: 0
Output:
     plugins/factory/skills/build/SKILL.md |  93 ++++++--
     plugins/factory/skills/land/SKILL.md  |   6 +
     scripts/board.html                    |   2 +-
     scripts/board.py                      |   2 +
     scripts/factory_records.py            |  40 ++--
     scripts/sdlc.py                       |  84 +++-----
     skills/status/SKILL.md                |   9 +-
     tests/test_board.py                   |   4 +-
     tests/test_evidence_record.py         |  67 ------
     tests/test_factory.py                 | 367 ++++++++++++++++++++++++++++---
     tests/test_factory_edits.py           |  23 --
     tests/test_factory_seed.py            |  34 +--
     tests/test_function_heat.py           |  11 +-
     tests/test_land.py                    | 179 +++------------
     tests/test_modules.py                 |  51 +++--
     tests/test_next_up.py                 | 135 +-----------
     tests/test_skills.py                  |   3 +-
     tests/test_train.py                   | 145 ++-----------
     tests/test_windows.py                 |  15 +-
     28 files changed, 1242 insertions(+), 1010 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/303-held-build-continues && ls .sdlc/work/303-held-build-continues; cat .sdlc/work/303-held-build-continues/build/round-1.md; git diff HEAD --stat
Exit: 0
Output:
    ## Evidence

    $ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_registry.py
    $ uv run --group dev pytest -q -n 6 tests/test_factory.py tests/test_modules.py
     docs/REFERENCE.md                     |   5 +-
     plugins/factory/README.md             |  33 ++-
     plugins/factory/scripts/factory.py    | 369 +++++++++++++++++++++++++++++-----
     plugins/factory/scripts/landing.py    |  70 ++++++-
     plugins/factory/skills/build/SKILL.md |  93 +++++++--
     plugins/factory/skills/land/SKILL.md  |   6 +
     scripts/board.py                      |   2 +
     scripts/factory_records.py            |  17 ++
     scripts/sdlc.py                       |  16 +-
     tests/test_board.py                   |   4 +-
     tests/test_factory.py                 | 367 ++++++++++++++++++++++++++++++---
     tests/test_factory_seed.py            |  14 +-
     tests/test_land.py                    |  28 +++
     tests/test_modules.py                 |  33 ++-
     tests/test_train.py                   |  15 ++
     15 files changed, 943 insertions(+), 129 deletions(-)

### Call 3

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    +        if not path.is_file():
    +            return cfg, warnings
    +        text = path.read_text(encoding="utf-8")
         try:
    -        data = tomllib.loads(path.read_text(encoding="utf-8"))
    +        data = tomllib.loads(text)
         except tomllib.TOMLDecodeError as e:
             return cfg, [*warnings, f"{CONFIG_FILE} won't parse: {e}"]
         warnings += [f"unknown key {key}" for key in data if key not in DEFAULTS]
    @@ -1482,6 +1485,38 @@ def _docs_round_can(start: dict) -> bool:
         return start["light"]["rounds"] < start["rounds"]


    +# The fields of a run a build's yes approves, as its question and preview name them (303 R2): with
    +# the base branch's `[commands] check` and `[review] sensitive`, `run_digest()` hashes them.
    +RUN_KEYS = ("tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui")
    +
    +
    ...
    </persisted-output>

### Call 4

Command:
    git diff HEAD -- plugins/factory/skills scripts docs plugins/factory/README.md
Exit: 0
Output:
    +            return f"waits on {', '.join(waits)} to land, then builds on its approved run"
    +        return f"{build} starts its approved run, with no question"
         return f"waits on {', '.join(waits)} to land, then {build}" if waits else build


    @@ -12224,10 +12230,10 @@ def cli_status(root: Path, home: Path, args) -> int:
         ]
         for rec in a["open"]:
             rec["waits_on"] = waiting_on(rec, alive)
    -        rec["held"] = (
    -            factory_records.held(Path(root, rec["dir"]))
    -            if rec["stage"] in ("plan", "design")
    -            else None
    +        holding = rec["stage"] in ("plan", "design")
    +        rec["held"] = factory_records.held(Path(root, rec["dir"])) if holding else None
    +        rec["held_approves"] = (
    +            factory_records.held_approves(Path(root, rec["dir"])) if rec["held"] else None
             )
         a["all"] = getattr(args, "all", False)
         open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]

### Call 5

Command:
    grep -n "^def \|^class " tests/test_factory.py | grep -i -B3 -A12 "held\|hold" | head -80; grep -n "def _repo\|def repo\|^def _change\|def _run\|def factory" tests/test_factory.py tests/conftest.py | head -30
Exit: 0
Output:
    747:def test_an_edits_wait_carries_its_overlap(tmp_path, capsys) -> None:
    760:def test_a_named_function_the_open_change_edits_is_touched(tmp_path, capsys) -> None:
    770:def test_a_rewrap_is_layout_only(tmp_path, capsys) -> None:
    779:def test_a_hold_is_offered_only_for_the_same_code(tmp_path, capsys) -> None:
    799:def _touched(wait: dict) -> tuple[list[str], bool]:
    806:def test_the_diff_is_read_against_the_fork_in_its_old_lines(tmp_path, capsys) -> None:
    823:def test_a_users_diff_config_changes_no_hunk(tmp_path, capsys) -> None:
    831:def test_a_deleted_or_unread_path_holds(tmp_path, capsys) -> None:
    844:def _measure(path: str = "src/run_state.py", **fields) -> dict:
    850:def test_each_wait_is_shown_with_its_measure(tmp_path, capsys) -> None:
    878:def test_a_mixed_wait_holds_only_on_the_same_code(tmp_path, capsys) -> None:
    904:def test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed(tmp_path, capsys) -> None:
    941:def test_the_hold_rule_is_stated_where_it_is_read() -> None:
    968:def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
    1017:def test_a_release_is_spent_once(tmp_path, capsys) -> None:
    1039:def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    1070:def _flat(rel: str) -> str:
    1075:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    1086:def test_the_land_skill_reports_released_holds() -> None:
    1095:def test_the_docs_name_the_approving_hold() -> None:

### Call 6

Command:
    S=$(mktemp -d) && echo $S; uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py ship --help; uv run --quiet --script scripts/sdlc.py close --help; ls templates
Exit: 0
Output:
                       `D2,D3`: ticked
    usage: sdlc.py close [-h] [--check] [id]

    positional arguments:
      id          the change, e.g. 023 (default: this checkout's)

    options:
      -h, --help  show this help message and exit
      --check     preconditions only, write nothing
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 7

Command:
    S=<tmp>/tmp.8ebNPzuQF0
    cat > $S/setup.sh <<'EOF'
    set -e
    S=$1; W=$2; H=$S/host
    mkdir -p $H && cd $H
    git init -q -b main
    git config user.name t; git config user.email t@example.com
    mkdir -p .sdlc
    printf '[commands]\ncheck = "true"\n[git]\nbase = "main"\n' > .sdlc/config.toml
    printf '.claude/worktrees/\n' > .gitignore
    echo one > app.txt
    git add -A && git commit -qm init
    for slug in open-one reopen-drafts; do
      uv run --quiet --script $W/scripts/sdlc.py new $slug --tier 1 --worktree >/dev/null
    done
    for t in .claude/worktrees/*; do
      n=$(basename $t); f=$t/.sdlc/work/$n/intent.md
      python3 - "$f" <<'PY'
    import sys,re
    p=sys.argv[1]; s=open(p).read()
    head=s.split('\n---\n')[0]
    title=re.search(r'^# .*$',s,re.M).group(0)
    head=re.sub(r'stage: \S+','stage: plan',head)
    if 'reopen' in p: head=re.sub(r'depends_on:.*','depends_on: [001]',head) if 'depends_on:' in head else head+'\ndepends_on: [001]'
    open(p,'w').write(head+'\n---\n\n'+title+'\n\n## Problem\n\nReal prose.\n\n## Outcome\n\nIt works.\n\n## Approach\n\nEdit a file.\n')
    PY
      git -C $t add -A; git -C $t commit -qm "open $n"
    done
    ls .claude/worktrees
    EOF
    bash $S/setup.sh $S "$PWD"
Exit: 0
Output:
    001-open-one
    002-reopen-drafts

### Call 8

Command:
    S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; cd $S/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" start 002 --for build
Exit: 0
Output:
          "why": "depends_on",
          "hold": true
        }
      ],
      "hold": {
        "on": [
          "001"
        ],
        "answer": "yes, build once 001 land",
        "plain": "hold until 001 land, then ask me",
        "first": true,
        "approves": "build",
        "run": "f4bf5c1704c376b04d6ebd3ca93eb6337446c1262fd20ef43b247857bf518e8e",
        "typed": [
          "hold until 001 land, then ask me"
        ]
      },
      "released": null
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 9

Command:
    S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; cd $S/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run f4bf5c1704c376b04d6ebd3ca93eb6337446c1262fd20ef43b247857bf518e8e && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$C" status; git status --short
    cd ../001-open-one && echo two >> app.txt && uv run --quiet --script "$C" ship 001; cd $S/host && uv run --quiet --script "$C" close 001
Exit: 1
Output:
    ?? .sdlc/work/002-reopen-drafts/runs/
    ⚠  001-open-one/intent.md: impact must be one of major|minor|patch|none, got ''. Say what this change does to someone holding the previous release (the process doc, Releases) and re-run. Not stamping.
    {
      "change": "001-open-one",
      "main_checkout": "<tmp>/tmp.8ebNPzuQF0/host",
      "archive": {
        "target": "none",
        "location": null,
        "kept_because": "archive.target is none"
      },
      "refusals": [
        "001-open-one isn't shipped: <tmp>/tmp.8ebNPzuQF0/host/.claude/worktrees/001-open-one/.sdlc/work/001-open-one/intent.md with stage: shipped is missing. Run /sdlc:ship first, or /sdlc:dr
        "<tmp>/tmp.8ebNPzuQF0/host/.claude/worktrees/001-open-one has uncommitted or untracked files"
      ],
      "done": [],
      "skipped": [],
      "worktree": "<tmp>/tmp.8ebNPzuQF0/host/.claude/worktrees/001-open-one",
      "branch": "001-open-one",
      "kind": "plan"
    }

### Call 10

Command:
    S=<tmp>/tmp.8ebNPzuQF0; C="$PWD/scripts/sdlc.py"; cd $S/host/.claude/worktrees/001-open-one && python3 -c "import re,sys;p='.sdlc/work/001-open-one/intent.md';s=open(p).read();s=re.sub(r'impact:.*','impact: patch',s) if 'impact:' in s else s.replace('tier: 1','tier: 1\nimpact: patch');open(p,'w').write(s)" && uv run --quiet --script "$C" ship 001; git log --oneline -3; git status --short; cd $S/host && uv run --quiet --script "$C" close 001; git log --oneline -4
Exit: 0
Output:
        "target": "none",
        "location": null,
        "kept_because": "archive.target is none"
      },
      "refusals": [
        "<tmp>/tmp.8ebNPzuQF0/host/.claude/worktrees/001-open-one has uncommitted or untracked files"
      ],
      "done": [],
      "skipped": [],
      "worktree": "<tmp>/tmp.8ebNPzuQF0/host/.claude/worktrees/001-open-one",
      "branch": "001-open-one",
      "kind": "shipped",
      "register": {
        "file": [],
        "retire": [],
        "gone": []
      }
    }
    578fd1a init
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 11

Command:
    S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; git -C $S/host/.claude/worktrees/001-open-one commit -qm "Add a line" && cd $S/host && uv run --quiet --script "$C" close 001 >/dev/null; git log --oneline -4; cd .claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait; echo "wait exit $?"; uv run --quiet --script "$C" status | grep -A3 '002 '; uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['released'],d['hold'],d['refusals'],d['behind'],d['warnings'])"
Exit: 0
Output:
      "change": "002-reopen-drafts",
      "released": {
        "approves": "build",
        "on": [
          "001"
        ],
        "since": "2026-12-07T17:01:09Z",
        "starts": true,
        "why": []
      }
    }
    wait exit 0
        002  T1 plan       0d  reopen-drafts                intent  · behind main by 3: /sdlc:ship brings it up to date  · touched 0m ago
                                  002 — reopen drafts
                                  → /sdlc-factory:build 002 starts its approved run, with no question

    ■ Designing: 0

    {'approves': 'build', 'on': ['001'], 'since': '2026-12-07T17:01:09Z', 'starts': True, 'why': []} None [] 3 []
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 12

Command:
    S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; cd $S/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002; echo "exit $?"; cat .sdlc/work/002-reopen-drafts/runs/held.md; git status --short; uv run --quiet --script "$F" hold 002 --release; echo "second release exit $?"
Exit: 0
Output:
    ?? .sdlc/work/002-reopen-drafts/runs/
    {
      "change": "002-reopen-drafts",
      "released": {
        "approves": "build",
        "on": [
          "001"
        ],
        "since": "2026-12-07T17:01:09Z",
        "starts": false,
        "why": [
          "its yes was spent: released 2026-12-07T17:01:25Z"
        ]
      },
      "refusals": [
        "its yes was spent: released 2026-12-07T17:01:25Z"
      ]
    }
    second release exit 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 13

Command:
    S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/b "$PWD" >/dev/null && H=$S/b/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN >/dev/null && printf 'rounds = 2\n' > $H/.sdlc/factory.toml && git -C $H add -A .sdlc/factory.toml && git -C $H commit -qm rounds && python3 -c "p='$H/.claude/worktrees/001-open-one/.sdlc/work/001-open-one/intent.md';s=open(p).read().replace('stage: plan','stage: dropped');open(p,'w').write(s)" && uv run --quiet --script "$F" hold 002 --wait; uv run --quiet --script "$F" hold 002 --release; echo "release exit $?"; cat .sdlc/work/002-reopen-drafts/runs/held.md; uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['question']);print(d['hold'],d['warnings'])"
Exit: 0
Output:
        "since": "2026-12-07T17:01:37Z",
        "starts": false,
        "why": [
          "001 was dropped, not landed",
          "the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"
        ]
      },
      "refusals": [
        "001 was dropped, not landed",
        "the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"
      ]
    }
    release exit 1
    HELD: 001
    SINCE: 2026-12-07T17:01:37Z
    APPROVES: build
    RUN: f4bf5c1704c376b04d6ebd3ca93eb6337446c1262fd20ef43b247857bf518e8e
    Run the factory on 002-reopen-drafts: the builder plans and builds it, the base branch's gate true runs on each build before any reviewer (up to 2 fixes a round), code, security, test and behaviour review it in up to 3 rounds, an arbiter we
    None ['depends_on: 001 names 001-open-one, a dropped change: nothing waits']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 14

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_close_reports_the_holds_it_released tests/test_train.py::test_the_loop_reports_released_holds tests/test_modules.py::test_the_held_record_is_one_name
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............                                                            [100%]
    13 passed in 31.81s

### Call 15

Command:
    S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/c "$PWD" >/dev/null && H=$S/c/host && cd $H/.claude/worktrees/002-reopen-drafts && sed -i '' 's/^tier: 1/tier: 2/' .sdlc/work/002-reopen-drafts/intent.md && git commit -qam tier2 && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves spec --run $RUN >/dev/null && python3 -c "import re;p='$H/.claude/worktrees/001-open-one/.sdlc/work/001-open-one/intent.md';s=open(p).read();s=re.sub(r'impact:.*','impact: patch',s);open(p,'w').write(s)" && (cd ../001-open-one && echo two >> app.txt && uv run --quiet --script "$C" ship 001 >/dev/null && git commit -qm "Add a line") && (cd $H && uv run --quiet --script "$C" close 001 >/dev/null) && uv run --quiet --script "$F" hold 002 --wait && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002
Exit: 0
Output:
    }
    {
      "change": "002-reopen-drafts",
      "approves": "spec",
      "on": [
        "001"
      ],
      "released": "2026-12-07T17:02:30Z"
    }
    {
      "change": "002-reopen-drafts",
      "state": "resolved",
      "base": "main",
      "behind": 3,
      "from": "8855845",
      "head": "1dbafcb",
      "undo": "sdlc.py resolve 002-reopen-drafts --abort (the work as it was is commit b0e7f0666f72, refs/sdlc/aside/002-reopen-drafts)",
      "refusals": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 16

Command:
    uv run --group dev pytest -q tests/test_factory.py -k "held_question_approves or run_digest or approving_hold or hold_from_before or released_hold or release_is_spent or hold_wait or hold_refuses or released_holds or docs_name_the_approving or held_step_names or starts_a_released" tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............................................                             [100%]
    44 passed, 123 deselected in 37.61s

