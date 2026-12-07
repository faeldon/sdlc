# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 998412fd-04df-4dfa-bb32-b57fb0cdf4a6
Task: review

### Call 1

Command:
    ls .sdlc/work/303-held-build-continues .sdlc/work/303-held-build-continues/build .sdlc/work/303-held-build-continues/reviews/* && git status --short && git log --oneline -5
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_train.py
    ?? .sdlc/work/303-held-build-continues/
    b4f8c091 Close 302-hold-by-overlap-degree
    f3742af0 Offer a hold only when an open change's overlap is more than a shared file
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends

### Call 2

Command:
    ls .sdlc/work/303-held-build-continues/checks.md 2>/dev/null; git diff --stat; git diff plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/skills
Exit: 0
Output:
    -def load_config(root: Path) -> tuple[dict, list[str]]:
    +def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
         """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    -    never quietly ignored: a reviewer spelled `secruity` would otherwise never run."""
    +    never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
    +    that is the file's text, read in place of this checkout's (`_run_fields()`)."""
         light = DEFAULTS["light"]
         cfg = {
             "reviewers": list(DEFAULTS["reviewers"]),
    @@ -656,10 +657,12 @@ def load_config(root: Path) -> tuple[dict, list[str]]:
         cfg["models"], models_warnings = _models(base_models)
         warnings += models_warnings
         path = root / CONFIG_FILE
    -    if not path.is_file():
    -        return cfg, warnings
    +    if text is None:
    ...
    </persisted-output>

### Call 3

Command:
    git diff plugins/factory/scripts/factory.py | head -520
Exit: 0
Output:
    +    now = held_record(folder)
    +    want = (ids, approves, run, seen, None)
    +    body = None
    +    if now is None or (
    +        now["on"], now["approves"], now["run"], now["seen"], now["released"]
    +    ) != want:  # fmt: skip
    +        body = f"HELD: {', '.join(ids)}\nSINCE: {_stamp_of(_clock())}\n"
    +        if approves:
    +            body += f"APPROVES: {approves}\nRUN: {run}\n"
    +            body += f"SEEN: {', '.join(seen)}\n" if seen else ""
    +            try:
    +                _vouch(root, folder, record, body)
    +            except OSError as e:
    +                why = f"couldn't vouch for {HELD.as_posix()}, so wrote nothing: {e}"
    +                return emit({**out, "refusals": [why]}, 1)
         if held_text != text:
             intent.write_text(held_text, encoding="utf-8", newline="\n")
    -    record = folder / HELD
    -    if held(folder) != ids:
    +    if body is not None:

### Call 4

Command:
    git diff plugins/factory/skills plugins/factory/scripts/landing.py
Exit: 0
Output:
     **For a seed, first open the change** the yes approved:

    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index db32653f..592fae22 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -360,6 +360,12 @@ cases' score or why they were skipped (run before any stack), each undone item's
     where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
     what was pushed, or that nothing was, and that nothing was tagged.

    +Then each hold the landing released, from the loop's `released`, naming the change: each open
    +change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    +null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    +in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    +whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks.
    +
     ## Out of scope

     - A change built by hand: `/sdlc:ship` and `/sdlc:close`.

### Call 5

Command:
    S=$(mktemp -d) && echo $S && uv run --quiet --script scripts/sdlc.py new --help; grep -n "def tree\|def hold_host\|def _hold\|def held_host\|def test_a_mixed_wait_releases" -A30 tests/test_factory.py | head -120
Exit: 0
Output:
    1180-    hold = _waits(capsys, tree)["hold"]
    1181-    assert hold["on"] == ["288"] and hold["first"] is True, hold
    1182-    code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
    1183-    assert code == 0, out
    1184-    assert "SEEN: 289\n" in (folder / "runs" / "held.md").read_text(encoding="utf-8")
    1185-    assert factory.vouched(tree, folder, folder / "runs" / "held.md")
    1186-    _close(root, "288-open-one")
    1187-    out = _waits(capsys, tree)
    1188-    assert out["hold"] and out["hold"]["on"] == ["289"], "289 still overlaps, offered typed"
    1189-    assert out["released"]["starts"] is True, out["released"]
    1190-
    1191-    _write(_open(root, "290-open-three") / "src" / "evidence.py", heat)
    1192-    out = _waits(capsys, tree)
    1193-    assert out["released"]["starts"] is False, out["released"]
    1194-    assert "a new wait the yes didn't weigh: 290-open-three" in " | ".join(out["released"]["why"])
    1195-
    1196-
    1197-BASE_FACTORY = """\
    1198-reviewers = ["code", "test"]
    1199-rounds = 2

### Call 6

Command:
    grep -n "^def _code_host\|^def _open\|^def _close\|^EDIT_NAMED\|^EVIDENCE\|^SAME\|^def _write\|^def _waits\|^RUN_STATE\|^def _host\b\|^def _repo" -A22 tests/test_factory.py | head -170
Exit: 0
Output:
    750-NAMES_SECTION = "It rewrites *Writing a tracker* in `docs/guide.md`."
    751-
    752-
    753-def test_an_edits_wait_carries_its_overlap(tmp_path, capsys) -> None:
    754-    """302 R1: an `edits` wait keeps `change` and `why` as 291 gave them, and gains `hold` and
    755-    one `overlap` entry per shared path, each field there."""
    756-    [wait] = _wait(tmp_path, capsys, SAME, EDIT_NAMED)
    757-    assert (wait["change"], wait["why"]) == ("288-open-one", "edits src/run_state.py"), wait
    758-    assert wait["hold"] is True, wait
    759-    assert wait["overlap"] == [{
    760-        "path": "src/run_state.py", "added": 1, "removed": 1, "lines": 6,
    761-        "layout_only": False, "named": ["named_fn"], "touched": ["named_fn"],
    762-        "sensitive": False, "unread": False,
    763-    }], wait["overlap"]  # fmt: skip
    764-
    765-
    766-def test_a_named_function_the_open_change_edits_is_touched(tmp_path, capsys) -> None:
    767-    """302 R4: an edit inside the named function touches it; one inside another function of the
    768-    same file touches nothing named."""
    769-    [wait] = _wait(tmp_path / "a", capsys, SAME, EDIT_NAMED)

### Call 7

Command:
    S=<tmp>/tmp.NALGUBSrpL; cat > $S/setup.sh <<'EOF'
    # usage: setup.sh <dir>  — a host with 001 (edits the named function), 003 (light overlap), 002 (held)
    set -e
    H=$1/host; mkdir -p $H/src $H/.sdlc; cd $H
    git init -q -b main
    printf 'def named_fn(x):\n    return x + 1\n\n\ndef other_fn(y):\n    return y * 2\n' > src/run_state.py
    printf 'FILES = [\n    "a.md",\n]\n\n\ndef heat():\n    return 1\n' > src/evidence.py
    printf '.claude/worktrees/\n' > .gitignore
    printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml
    git add -A; git commit -qm init
    open() { # name problem
      T=$H/.claude/worktrees/$1; git worktree add -q -b $1 $T main; F=$T/.sdlc/work/$1; mkdir -p $F
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nimpact: patch\nstage: plan\ncreated: 2026-12-08\nupdated: 2026-12-08\n---\n\n# %s — %s\n\n## Problem\n\n%s\n\n## Outcome\n\n- Real outcome.\n\n## Approach\n\nReal approach.\n' ${1%%-*} ${1#*-} ${1%%-*} ${1#*-} "$2" > $F/intent.md
      git -C $T add -A; git -C $T commit -qm "wip $1"
    }
    open 001-open-one "Real prose."
    sed -i '' 's/x + 1/x + 2/' $H/.claude/worktrees/001-open-one/src/run_state.py
    open 003-open-two "Real prose."
    sed -i '' 's/return 1/return 2/' $H/.claude/worktrees/003-open-two/src/evidence.py
    open 002-reopen-drafts 'It changes `src/run_state.py`'"'"'s `named_fn()`. Heat files: `src/evidence.py`.'
    EOF
    bash $S/setup.sh $S/a && echo ok
Exit: 0
Output:
    ok

### Call 8

Command:
    S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; cd $S/a/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" start 002 --for build > $S/start.json; python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print(d['question']);print(d['hold']);print(d['released'],d['refusals'])" $S/start.json && RUN=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))['hold']['run'])" $S/start.json) && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN; cat .sdlc/work/002-reopen-drafts/runs/held.md; uv run --quiet --script "$C" status | grep -B1 -A3 '002'
Exit: 0
Output:
      "depends_on": [
        "001"
      ],
      "held": ".sdlc/work/002-reopen-drafts/runs/held.md",
      "approves": "build"
    }
    HELD: 001
    SINCE: 2026-12-07T17:39:25Z
    APPROVES: build
    RUN: f4bf5c1704c376b04d6ebd3ca93eb6337446c1262fd20ef43b247857bf518e8e
    SEEN: 003
    <tmp>/tmp.NALGUBSrpL/a/host/.claude/worktrees/002-reopen-drafts/.sdlc/work — 3 open, 3 total   today: 2026-12-08

    ■ Planned: 1
        002  T1 plan       0d  reopen-drafts                intent  · touched 0m ago  · waits on 001
                                  002 — reopen-drafts
                                  → waits on 001 to land, then builds on its approved run

    ■ Designing: 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 9

Command:
    S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/001-open-one && uv run --quiet --script "$C" ship 001 >/dev/null && git commit -qam "Change named_fn" && cd $H && uv run --quiet --script "$C" close 001 >/dev/null && git log --oneline -3 && cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait && uv run --quiet --script "$C" status | grep -A3 ' 002 ' && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002; echo "exit $?"; cat .sdlc/work/002-reopen-drafts/runs/held.md; uv run --quiet --script "$F" hold 002 --release; echo "second release exit $?"
Exit: 0
Output:
    RELEASED: 2026-12-07T17:39:31Z
    {
      "change": "002-reopen-drafts",
      "released": {
        "approves": "build",
        "on": [
          "001"
        ],
        "since": "2026-12-07T17:39:25Z",
        "starts": false,
        "why": [
          "its yes was spent: released 2026-12-07T17:39:31Z"
        ]
      },
      "refusals": [
        "its yes was spent: released 2026-12-07T17:39:31Z"
      ]
    }
    second release exit 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 10

Command:
    S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/b && H=$S/b/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN >/dev/null && { (sleep 5; cd $H/.claude/worktrees/002-reopen-drafts && printf '\n## Dropped\n\nNot wanted.\n' >> .sdlc/work/002-reopen-drafts/intent.md && uv run --quiet --script "$C" drop 002 >$S/drop.log 2>&1; cd $H && uv run --quiet --script "$C" close 002 >$S/close.log 2>&1) & uv run --quiet --script "$F" hold 002 --wait; echo "wait exit $?"; wait; ls $H/.claude/worktrees; git -C $H log --oneline -2; }
Exit: 0
Output:
    {
      "change": "002-reopen-drafts",
      "released": null
    }
    wait exit 0
    001-open-one
    003-open-two
    31c0d9b Drop 002-reopen-drafts
    1f323df Record why 002-reopen-drafts was dropped
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 11

Command:
    S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/c && H=$S/c/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN >/dev/null && git -C $H worktree add -q -b 004-open-three $H/.claude/worktrees/004-open-three main && mkdir -p $H/.claude/worktrees/004-open-three/.sdlc/work/004-open-three && sed 's/^id: 003/id: 004/; s/open-two/open-three/g; s/003/004/g' $H/.claude/worktrees/003-open-two/.sdlc/work/003-open-two/intent.md > $H/.claude/worktrees/004-open-three/.sdlc/work/004-open-three/intent.md && sed -i '' 's/return 1/return 3/' $H/.claude/worktrees/004-open-three/src/evidence.py && printf 'rounds = 2\n' > $H/.sdlc/factory.toml && git -C $H add .sdlc/factory.toml && git -C $H commit -qm rounds && (cd ../001-open-one && printf '\n## Dropped\n\nNot wanted.\n' >> .sdlc/work/001-open-one/intent.md && uv run --quiet --script "$C" drop 001 >/dev/null) && uv run --quiet --script "$F" hold 002 --wait; uv run --quiet --script "$F" hold 002 --release; echo "release exit $?"; cat .sdlc/work/002-reopen-drafts/runs/held.md
Exit: 0
Output:
        "starts": false,
        "why": [
          "still waits on 001",
          "a new wait the yes didn't weigh: 004-open-three (edits src/evidence.py: src/evidence.py +1 -1 of 7 lines, mentioned only)",
          "the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"
        ]
      },
      "refusals": [
        "still waits on 001",
        "a new wait the yes didn't weigh: 004-open-three (edits src/evidence.py: src/evidence.py +1 -1 of 7 lines, mentioned only)",
        "the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"
      ]
    }
    release exit 1
    HELD: 001
    SINCE: 2026-12-07T17:40:20Z
    APPROVES: build
    RUN: f4bf5c1704c376b04d6ebd3ca93eb6337446c1262fd20ef43b247857bf518e8e
    SEEN: 003
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py -k "held_question_approves or run_digest or run_fields or approving_hold or hold_from_before or released_hold or release_is_spent or hold_wait or hold_refuses or mixed_wait or past_where_it_stands or released_holds or holds_it_released or docs_name_the_approving or held_step_names or starts_a_released or waits_out_a_hold or held_record"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..................................................................       [100%]
    66 passed in 24.13s

### Call 13

Command:
    S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/c/host; cd $H/.claude/worktrees/001-open-one && git commit -qam wip && uv run --quiet --script "$C" drop 001 && cd ../002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait; uv run --quiet --script "$C" status | grep -A3 ' 002 '
Exit: 0
Output:
      "released": {
        "approves": "build",
        "on": [
          "001"
        ],
        "since": "2026-12-07T17:40:20Z",
        "starts": false,
        "why": [
          "001 was dropped, not landed",
          "a new wait the yes didn't weigh: 004-open-three (edits src/evidence.py: src/evidence.py +1 -1 of 7 lines, mentioned only)",
          "the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"
        ]
      }
    }
        002  T1 plan       0d  reopen-drafts                intent  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
                                  002 — reopen-drafts
                                  → /sdlc-factory:build 002 starts its approved run, with no question

    ■ Designing: 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 14

Command:
    git diff -U6 tests/test_train.py tests/test_land.py tests/test_board.py; grep -n -A32 "^def test_the_run_fields_are\|^def test_a_hold_past_where\|^def test_hold_wait_returns\|^def _pauses\|^def test_hold_refuses" tests/test_factory.py; grep -n "_clock\|never under autopilot" tests/test_factory.py | head -30; git status --short
Exit: 0
Output:
    1273-    assert "only while this session stays open" in skill
    518:        assert out["refusals"] == ["a hold is the person's answer: never under autopilot"], out
    543:    later = factory._clock() + timedelta(hours=1)
    544:    monkeypatch.setattr(factory, "_clock", lambda: later)
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_train.py
    ?? .sdlc/work/303-held-build-continues/

