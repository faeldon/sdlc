# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 10340f59-d8bb-4d9c-b2b8-201fc6db6bb4
Task: review

### Call 1

Command:
    ls -R .sdlc/work/303-held-build-continues && git log --oneline | head -5 && git status --short
Exit: 0
Output:
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening
    de576a95 The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps
    4e8fa754 Close 306-status-seed-groups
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

### Call 2

Command:
    ls .sdlc/work/303-held-build-continues/checks.md; cat .sdlc/work/303-held-build-continues/reviews/round-2/behaviour.md; cat .sdlc/work/303-held-build-continues/build/round-3.restart.md
Exit: 0
Output:
      - `hold --wait` named all three reasons.
      - `hold --release`, run before the drop, refused and wrote nothing.
      - `status` still said `starts its approved run, with no question` here. That is the open default D6, so I haven't raised it.
      - My first command on this repo stopped at the drop, because 001 had uncommitted work in my scratch setup. The next command committed that work and ran the drop and the wait.
    - **UX changes:** `plugins/factory/skills/build/SKILL.md` now says the run starts by itself only while the session stays open. When the wait comes back still waiting, it reruns the wait with no Step 0, `fresh` or question.
    - **Test changes:** I read each of the eight kept test gaps in the diff and found them filled. The named tests I selected passed (66).
    - **Landing report:** I didn't run a real train. R8 rests on its tests in `tests/test_land.py` and `tests/test_train.py`, which were among those run.
    - **Not run:** I started no agent session, so the build skill's own behaviour (background wait, no question, builder start) is only read from `SKILL.md`. The spec's Verification section leaves that paid run to the person.
    - **`checks.md`:** the change has none, so there is nothing to predict.
    - **Whole suite:** `build/round-2.gate.md` reads PASS on its second attempt. I didn't rerun it.

    ## Evidence

    $ S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; cd $S/a/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" start 002 --for build > $S/start.json; python3 -I -c "import j
    $ S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/001-open-one && uv run --quiet --script "$C" ship 001 >/dev/null && git commit -qam "Change named_fn" && c
    $ S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/b && H=$S/b/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build |
    $ S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/c && H=$S/c/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build |
    $ S=<tmp>/tmp.NALGUBSrpL; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/c/host; cd $H/.claude/worktrees/001-open-one && git commit -qam wip && uv run --quiet --script "$C" drop 001 && cd ../002-reopen-drafts &&
    $ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py -k "held_question_approves or run_digest or run_fields or approving_hold or hold_from_before or relea
    RESTART: decision-1.md

### Call 3

Command:
    git diff plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/skills/build/SKILL.md plugins/factory/README.md
Exit: 0
Output:
     (or a seed's drafts) names, for the person to confirm, with a measure of each shared file: the
     lines it changes, and whether it is the same code (a function, symbol or section the intent or
     spec names, whose lines the open change edits), layout only, or only mentioned. On a change no
    -builder has started, the question's first answer is `yes, hold until <numbers> land` for a
    +builder has started, the question's first answer is `yes, build once <numbers> land` for a
     `depends_on:` wait or one in the same code (the rule is `waits_on()`'s docstring). A smaller
     overlap is still shown, with its measure, but `yes` comes first: the landing train absorbs it,
    -and the hold is taken only when typed. That answer opens the
    -change, for a seed through `open-seed` and for a Tier 2 through `write-spec` and `stage design`.
    -It then runs `hold <NNN> --on <numbers>`, which sets `depends_on:` in place, writes `runs/held.md`
    -and starts no agent. `/sdlc:status` and the board show what the change waits on, and name
    -`/sdlc-factory:build NNN` once the last of those has closed.
    +and the hold is taken only when typed. That answer approves the run the question names (the
    +gate, each depth's reviewers and rounds, every role's model, `max_runs`, the mode), to start once
    +those changes land, with no second question. It opens the change, for a seed through `open-seed`
    +and for a Tier 2 through `write-spec` and `stage design`. It then runs `hold <NNN> --on <numbers>
    +--approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
    +with `APPROVES:` and `RUN:`, the digest of that run (`run_digest()`), vouched by the records
    ...
    </persisted-output>

### Call 4

Command:
    grep -n "spend_hold\|_start_out\|def release_state\|def cmd_start\|def hold_wait\|def released_by\|def cmd_hold\|voided" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py; grep -n -A60 "def test_the_run_fields_are_the_run_start_names" tests/test_factory.py
Exit: 0
Output:
    1284-        state = factory.release_state(tree, folder, {**start, key: value})
    1285-        assert state["starts"] is False, key
    1286-        assert "a restart, an upgrade or a reask under way" in " | ".join(state["why"]), key
    1287-    intent = folder / "intent.md"
    1288-    intent.write_text(intent.read_text(encoding="utf-8").replace(
    1289-        "stage: design", "stage: build"), encoding="utf-8", newline="\n")  # fmt: skip
    1290-    files = _files(folder)
    1291-    code, out = _run(capsys, factory.cmd_hold, tree, "008", None, None, None, True)
    1292-    assert code == 1 and _files(folder) == files, out
    1293-    assert any("past where a hold stands" in r for r in out["refusals"]), out
    1294-
    1295-
    1296-@pytest.mark.portable
    1297-def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:
    1298-    """303 R10, round 1: the wait gets the two hours its bound assumes, its return is read before
    1299-    Step 0 so a hold still waiting is waited on again with no question, and the report says the
    1300-    run starts by itself only while the session stays open."""
    1301-    skill = _flat("plugins/factory/skills/build/SKILL.md")
    1302-    assert "`timeout: 7200000`" in skill
    1303-    assert "with no Step 0, no `fresh` and no question" in skill

### Call 5

Command:
    python3 -c "
    l=open('plugins/factory/scripts/factory.py').read().split('\n')
    for a,b in ((2257,2332),(5575,5660)):
        print('\n'.join(l[a-1:b]))
    "; grep -n -B3 -A25 "released" plugins/factory/skills/build/SKILL.md | head -120
Exit: 0
Output:
    404-Ask `start`'s `question` literally, as printed; never word your own. The script words it in the
    405-form this run takes (a spec draft, none, a `restart`, `upgraded`), so what the yes approves is
    406-what the run does. Its fullest form without a spec draft, each clause there only when the base
    407-branch's config names what it says (a `[commands] check`, `[review] sensitive` paths, a `[ui]`
    --
    481-the change, and start no agent yet. For a seed, run `open-seed` first, as below. With a spec draft,
    482-run `write-spec` and `stage <NNN> design`, as below, and never `stage <NNN> build`. For a seed
    483-asked with `hold_only`, run `open-seed` and `hold` only, with no `write-spec` and no `stage`: the
    484:change stays a Tier 2 at `stage: plan`, and its spec is drafted once the hold is released. Then,
    485-on `hold.answer`:
    486-
    487-```bash
    488-uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
    489-```
    490-
    491-or, on `hold.plain`:
    492-
    493-```bash
    494-uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    495-```

### Call 6

Command:
    grep -n "release_state\|\"released\"\|\[\"released\"\]\|cmd_start(" plugins/factory/scripts/*.py; grep -n -A30 "def waits_on" plugins/factory/scripts/factory.py | head -60; grep -rn "for spec\b\|--for spec" plugins/factory/skills/spec/SKILL.md | head; grep -n -A75 "^## Step 3\|After an approving hold\|--wait" plugins/factory/skills/build/SKILL.md | sed -n '1,60p'; grep -n "def _host\b\|def _open\b" -A45 tests/test_factory.py | head -110
Exit: 0
Output:
    83-
    84-
    85-def _said(waits: list[dict]) -> list[dict]:
    86-    """Each wait's `change` and `why`, as 291 gave them (302 R10)."""
    87-    return [{"change": w["change"], "why": w["why"]} for w in waits]
    88-
    89-
    90-def _waits(capsys, tree: Path, ident: str = "008") -> dict:
    91-    code, out = _run(capsys, factory.cmd_start, tree, ident, "build")
    92-    assert code == 0, out
    93-    return out
    94-
    95-
    96-def test_start_reports_what_a_change_waits_on(tmp_path, capsys) -> None:
    97-    """R1: an open change and one shipped but not closed are waited on; a closed one is met; a
    98-    dropped one and one that names nothing are warnings, never a wait; ids by number, never by
    99-    prefix (`28` names 028, never 288)."""
    100-    root = _host(tmp_path)
    101-    _open(root, "288-open-one")
    102-    _open(root, "028-near-id")

### Call 7

Command:
    sed -n 2385,2410p plugins/factory/scripts/factory.py; S=$(mktemp -d); echo $S; cat > $S/setup.sh <<'EOF'
    set -e
    H=$1/host
    mkdir -p $H/src $H/.sdlc && cd $H
    printf 'def named_fn():\n    return 1\n' > src/drafts.py
    printf '.claude/worktrees/\n' > .gitignore
    printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml
    git init -q -b main && git add -A && git commit -qm init
    mk() { # name tier stage deps
      T=$H/.claude/worktrees/$1
      git -C $H worktree add -q -b $1 $T main
      F=$T/.sdlc/work/$1; mkdir -p $F
      printf -- '---\nid: %s\nslug: %s\ntier: %s\nstage: %s\ncreated: 2026-12-08\nupdated: 2026-12-08\ndepends_on: [%s]\n---\n\n# %s — t\n\n## Problem\n\nReal prose.\n\n## Outcome\n\nIt works.\n\n## Approach\n\nChange it.\n' "${1%%-*}" "${1#*-}" $2 $3 "$4" "${1%%-*}" > $F/intent.md
      git -C $T add -A && git -C $T commit -qm "wip $1"
    }
    mk 001-open-one 1 build ""
    mk 002-reopen-drafts 1 plan 001
    EOF
    bash $S/setup.sh $S/a && echo ok
Exit: 0
Output:
            out["warnings"] += warned
            fresh = (tier, stage) in HOLDS and not (out.get("restart") or out["upgraded"])
            out["question"] = build_question(out, check, _sensitive(root, base))
            if out["waits_on"] and fresh and not out.get(REASK):
                run = run_digest(_run_fields(root, tier), check, _sensitive(root, base))
                out["question"], out["hold"] = held_question(
                    out["question"], out["waits_on"], folder.name, seed=False, run=run
                )
            waits = out["waits_on"] if out["hold"] else None
            spec = _upgraded_spec(root, folder) if out["upgraded"] else None
            out["preview"] = build_preview(out, check, spec, _sensitive(root, base), waits=waits)
            # An approving hold, read only where a hold may stand; a spent one approves nothing.
            if (tier, stage) in HOLDS and held_approves(folder):
                out["released"] = release_state(root, folder, out)
        return out, folder


    @command(
    <tmp>/tmp.GB7KU1CdWE
    ok

### Call 8

Command:
    S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" start 002 --for build > $S/start.json && python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print(d['question']);print(d['hold']);print(d['released'],d['refusals'])" $S/start.json && RUN=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))['hold']['run'])" $S/start.json) && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$C" status
Exit: 0
Output:
                                  → waits on 001 to land, then builds on its approved run

    ■ Designing: 0

    ■ Building: 1
        001  T1 build      0d  open-one                     intent  · touched 0m ago
                                  001 — t

    ■ Ready: 0

    ■ Landing: 0

    ■ Setup: no record of the plugin version that set this repo up (now 1.13.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 9

Command:
    S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/001-open-one && printf '# one\n' > src/one.py && uv run --quiet --script "$C" ship 001 >/dev/null && git add -A && git commit -qm "Add one" && cd $H && uv run --quiet --script "$C" close 001 >/dev/null && git log --oneline -3 && cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait && uv run --quiet --script "$C" status | grep -A3 ' 002 ' && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('start released',d['released'],d['hold'],d['refusals'])" && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002 && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('after release',d['released'])"; uv run --quiet --script "$F" hold 002 --release; echo "second release exit $?"
Exit: 0
Output:
    ⚠  001-open-one/intent.md: impact must be one of major|minor|patch|none, got ''. Say what this change does to someone holding the previous release (the process doc, Releases) and re-run. Not stamping.
    {
      "change": "002-reopen-drafts",
      "released": {
        "approves": "build",
        "on": [
          "001"
        ],
        "since": "2026-12-07T21:51:33Z",
        "starts": false,
        "why": [
          "still waits on 001"
        ]
      },
      "refusals": [
        "still waits on 001"
      ]
    }
    second release exit 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 10

Command:
    S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; bash $S/setup.sh $S/b && H=$S/b/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN >/dev/null && git -C $H commit -q --allow-empty -m "Close 001-open-one" && printf 'rounds = 2\n' > $H/.sdlc/factory.toml && git -C $H add .sdlc/factory.toml && git -C $H commit -qm rounds && cp .sdlc/work/002-reopen-drafts/runs/held.md $S/held.before && uv run --quiet --script "$F" hold 002 --wait && cmp $S/held.before .sdlc/work/002-reopen-drafts/runs/held.md && echo "wait wrote nothing" && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('start released',d['released'],d['refusals'])" && cat .sdlc/work/002-reopen-drafts/runs/held.md && git -C $H revert --no-edit HEAD >/dev/null && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('after revert',d['released'],d['question'][:80])"
Exit: 0
Output:
        "approves": "build",
        "on": [
          "001"
        ],
        "since": "2026-12-07T21:51:47Z",
        "starts": false,
        "why": [
          "the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"
        ]
      }
    }
    wait wrote nothing
    start released {'approves': 'build', 'on': ['001'], 'since': '2026-12-07T21:51:47Z', 'starts': False, 'why': ["the run the yes approved is not the run that would start now: the base branch's factory config or gate changed"], 'voided': '2026
    HELD: 001
    SINCE: 2026-12-07T21:51:47Z
    APPROVES: build
    RUN: f4bf5c1704c376b04d6ebd3ca93eb6337446c1262fd20ef43b247857bf518e8e
    RELEASED: 2026-12-07T21:51:49Z
    after revert None Run the factory on 002-reopen-drafts: the builder plans and builds it, the base
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held_question_approves or run_digest or run_fields or approving_hold or hold_from_before or released_hold or release_is_spent or hold_wait or hold_refuses or mixed_wait or past_where_it_stands or released_holds or holds_it_released or docs_name_the_approving or held_step_names or starts_a_released or waits_out_a_hold or held_record or stop_that_asks or land_skill_reports"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 40.99s

### Call 12

Command:
    S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/001-open-one && sed -i '' 's/^tier: 1$/tier: 1\
    impact: patch/' .sdlc/work/001-open-one/intent.md && uv run --quiet --script "$C" ship 001 >/dev/null && git add -A && git commit -qm "Add one" && cd $H && uv run --quiet --script "$C" close 001 >/dev/null && git log --oneline -3 && cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait && uv run --quiet --script "$C" status | grep -A3 ' 002 ' && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('start released',d['released'],d['hold'],d['refusals'])" && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002 && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('after release',d['released'])"
Exit: 1
Output:
    ⚠  untracked outside the change's folder: src/one.py. Name each with --add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stamping.

### Call 13

Command:
    S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; cd $S/a/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --release
Exit: 1
Output:
    {
      "change": "002-reopen-drafts",
      "released": {
        "approves": "build",
        "on": [
          "001"
        ],
        "since": "2026-12-07T21:51:33Z",
        "starts": false,
        "why": [
          "still waits on 001"
        ]
      },
      "refusals": [
        "still waits on 001"
      ]
    }

### Call 14

Command:
    S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/001-open-one && uv run --quiet --script "$C" ship 001 --add src/one.py >/dev/null && git add -A && git commit -qm "Add one" && cd $H && uv run --quiet --script "$C" close 001 >/dev/null && git log --oneline -3 && cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait && uv run --quiet --script "$C" status | grep -A3 ' 002 ' && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('start released',d['released'],d['hold'],d['refusals'])" && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002 && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('after release',d['released'])"
Exit: 0
Output:
      ],
      "released": "2026-12-07T21:52:52Z"
    }
    {
      "change": "002-reopen-drafts",
      "state": "resolved",
      "base": "main",
      "behind": 3,
      "from": "77a3ce2",
      "head": "bcac485",
      "undo": "sdlc.py resolve 002-reopen-drafts --abort (the work as it was is commit a53e670837c6, refs/sdlc/aside/002-reopen-drafts)",
      "refusals": []
    }
    HELD: 001
    SINCE: 2026-12-07T21:51:33Z
    APPROVES: build
    RUN: f4bf5c1704c376b04d6ebd3ca93eb6337446c1262fd20ef43b247857bf518e8e
    RELEASED: 2026-12-07T21:52:52Z
    after release None
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/303-held-build-continues

