# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d4ec6720-c0f2-45e8-82fd-97967341fe0a
Task: review

### Call 1

Command:
    ls -R .sdlc/work/341-retro-intent-titles && cat .sdlc/work/341-retro-intent-titles/intent.md && git log --oneline -8 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named
     M .sdlc/setup.json
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M docs/RETRO-SCORECARD.md
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M skills/retro/SKILL.md
     M templates/direction.md
     M tests/test_autopilot.py
     M tests/test_next_up.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
    ?? .sdlc/work/341-retro-intent-titles/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles/.sdlc/work/341-retro-intent-titles && cat decisions.md build/round-1.gate.md build/round-1.md notes.md; ls checks.md 2>/dev/null
Exit: 1
Output:
    $ ! git grep -n "NO_INTENTS" -- scripts
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    ## The gate's one red test

    The full run (`factory.py check 341`) passed 5505 tests and failed one,
    `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist`. It fails alone
    too, at close's `Close` commit: `cannot run gpg`. The test runs the script on a PATH holding only
    `git`, `uv` and `python3`, and this machine's global git config sets `commit.gpgsign = true`, so
    git can't find `gpg` to sign. Nothing this change touches is on that path; it is the machine's
    config meeting a test that doesn't isolate git's.

    - [ ] `test_adoption.py`'s narrowed-PATH tests could run git with `commit.gpgsign=false` (or
      `GIT_CONFIG_GLOBAL` pointed at an empty file), so a signing setup on the machine can't fail
      them.

### Call 3

Command:
    git diff HEAD -- scripts skills templates docs .sdlc/setup.json
Exit: 0
Output:
       "templates": {
         "changelog.md": "sha256:48b581908d580275",
         "checks.md": "sha256:d2cbc1875958c570",
    -    "direction.md": "sha256:c5ad891b8c064f84",
    +    "direction.md": "sha256:795c8351e1a36492",
         "findings.md": "sha256:3184b40a834fcc2f",
         "inbox.md": "sha256:77c328fccf86dfd3",
         "intent.md": "sha256:bfb0464c4b5e5f71",
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 8ce657ea..c1bd8e03 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -61,6 +61,7 @@ graph LR
     - **`finding`**: one thing a review raised about a change, ranked important, nit or pre-existing, with its evidence and what was done about it. Specified: `templates/findings.md`. Depends on: `findings.md`.
     - **`nit`**: a finding approved unfixed, kept in the register with its cost and value, so later changes pay it down. Specified: `guide/process.md`. Depends on: `finding`, `seed`.
     - **`impact`**: what a change does to someone holding the previous release, settled at ship; a release takes the highest. Specified: `guide/process.md`. Depends on: `change`.
    +- **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to score the proposal. Spe
     - **`origin:`**: where a change's finding came from, on its intent: `host`, found using the plugin in another repo, or `self`, found working on this one; never which repo, and unknown with no line. Specified: `scripts/sdlc.py`. Depends on:
    ...
    </persisted-output>

### Call 4

Command:
    git diff HEAD -- scripts templates skills
Exit: 0
Output:
     >
     > Groups: 009
    +>
    +> - I1. Drafts survive a crash
     > ```
     >
     > A goal ends with the outcomes in the product doc it answers to, and a milestone's `Serves:` line
    @@ -56,6 +58,12 @@ met, ending with the outcomes it answers to, `(O1, O3)`; a closed one struck,
     before ids) it groups, and a `Serves:` line naming the goal it reaches (and so its outcomes) or the
     outcomes themselves. In the order they should land.>

    +## Proposed intents
    +
    +<Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
    +from one retrospective to the next until a change opens it (`/sdlc:intent I<n>`) or it is struck,
    +`- ~~I<n>. …~~ Done: <change>`, `Dropped: <reason>`. "None proposed" is an answer.>
    +
     ## Next major release

     <What the next release that changes what its users do would contain, and why it is major (see the

### Call 5

Command:
    cat .sdlc/config.toml; grep -n '"--json"\|"--insights"\|def cmd_retro(' -A2 scripts/sdlc.py scripts/retro.py | head -60; grep -n 'Retrospective {' scripts/retro.py scripts/sdlc.py | head
Exit: 0
Output:
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    scripts/sdlc.py:4896:    return [*argv, "--json", str(run / "result.json")]
    scripts/sdlc.py-4897-
    scripts/sdlc.py-4898-
    --
    scripts/sdlc.py:8479:        "--insights",
    scripts/sdlc.py-8480-        action="store_true",
    scripts/sdlc.py-8481-        help="each synthesis question with its pillar's figures, as JSON; runs no host command",
    --
    scripts/sdlc.py:11634:            [claude, "plugin", "list", "--json"],
    scripts/sdlc.py-11635-            capture_output=True,
    scripts/sdlc.py-11636-            encoding="utf-8",
    --
    scripts/sdlc.py:12277:        "--json",
    scripts/sdlc.py-12278-        action="store_true",
    scripts/sdlc.py-12279-        help="Next up's ranked items and each seed's standing (seeds) as JSON",
    scripts/retro.py:5326:def cmd_retro(
    scripts/retro.py-5327-    root: Path, metrics: bool = False, report: bool = False, insights: bool = False
    scripts/retro.py-5328-) -> int:

### Call 6

Command:
    sed -n 8460,8495p scripts/sdlc.py; sed -n 5326,5420p scripts/retro.py; grep -n '_value_text\|## Value' scripts/retro.py
Exit: 0
Output:
        if root.resolve() != home.resolve():
            refusals.append(f"run it from the main checkout ({home}), not a change's worktree")
        trunk = cfg["git"]["base"]
        if why := sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"]):
            refusals.append(why)
        elif sdlc._git(home, "branch", "--show-current") != trunk:
            refusals.append(f"the main checkout ({home}) isn't on {trunk}")
        # Staged, unstaged and untracked, by name: porcelain's columns don't survive `_git`'s strip.
        tracked = sdlc._git(home, "-c", "core.quotePath=false", "diff", "--name-only", "HEAD") or ""
        untracked = (
            sdlc._git(home, "-c", "core.quotePath=false", "ls-files", "--others", "--exclude-standard")
            or ""
        )
        changed = sorted({p for p in (*tracked.splitlines(), *untracked.splitlines()) if p})
        # The report is the script's to write, below, once nothing refuses; one already there was
        # written by hand, or by a retrospective today.
    2071:def _value_text(value: dict) -> str:
    2284:    """`## Scorecard`: the Value band (`_value_text()`) and how outcomes are scored, the pillar
    2290:        parts += [_value_text(value), OUTCOMES_MOVED]
    2660:            values["window"] += "\n\n" + _value_text(value)

### Call 7

Command:
    S=$(mktemp -d); echo "$S"; git clone -q <path-to-clone> "$S/clone" && python3 - "$S/clone/.sdlc/config.toml" <<'EOF'
    import re,sys
    p=sys.argv[1]; t=open(p).read()
    t=t[:t.index('[retro]')].replace('target = "github"','target = "none"')
    open(p,'w').write(t)
    EOF
    git -C "$S/clone" log --oneline -1; git -C "$S/clone" log --grep '^Retrospective' --oneline | head -3
Exit: 0
Output:
    <tmp>/tmp.z5OU0hG755
    207a4a8a The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
    6fb91754 Retrospective 2026-12-11
    53830318 Retrospective 2026-12-07
    c4e14aa9 Retrospective 2026-11-22

### Call 8

Command:
    cd <tmp>/tmp.z5OU0hG755/clone && uv run --quiet --script <path-to-clone>/.claude/worktrees/341-retro-intent-titles/scripts/sdlc.py retro > ../retro.json; echo "exit $?"; python3 -c "
    import json;d=json.load(open('../retro.json'));ft=d.get('follow_through') or d.get('value',{}).get('follow_through');print(json.dumps(ft,indent=1)[:1500]); print(ft['intents'], ft['missing'])"; uv run --quiet --script <path-to-clone>/.claude/worktrees/341-retro-intent-titles/scripts/sdlc.py retro --report | grep -i -n 'follow-through'
Exit: 0
Output:
       },
       {
        "id": "M25",
        "verdict": "done"
       },
       {
        "id": "M31",
        "verdict": "done"
       },
       {
        "id": "M32",
        "verdict": "done"
       }
      ]
     },
     "intents": null
    }
    None ["the retrospective of 2026-12-11 didn't record its intent titles"]
    24:Follow-through on the retrospective of 2026-12-11: 7 of 13 done or dropped (54%), seeds 4 of 9, milestones 3 of 4 and intents unread.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/341-retro-intent-titles

### Call 9

Command:
    S=<tmp>/tmp.z5OU0hG755
    cat > $S/e2e.sh <<'EOF'
    set -e
    P=<path-to-clone>/.claude/worktrees/341-retro-intent-titles/scripts/sdlc.py
    S="$1"; R="$S/host"
    export GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
    s() { uv run --quiet --script "$P" "$@"; }
    git init -q -b main "$R"; cd "$R"
    mkdir -p .sdlc/work; printf '[git]\nattribution = false\n' > .sdlc/config.toml
    printf '.claude/worktrees/\n.sdlc/reports/\n' > .gitignore
    git add -A; git commit -qm init
    DOC=$(s config | python3 -c 'import json,sys;print(json.load(sys.stdin)["docs"]["direction"])')
    echo "DOC=$DOC"; mkdir -p "$(dirname "$DOC")"
    printf '# Direction\n\n## Proposed intents\n\n- I1. Drafts survive a crash\n- I2. Reopen a closed draft\n- I3. Export drafts\n- I4. Search drafts\n- I5. Share drafts\n- I6. Sort drafts\n- I7. Tag drafts\n' > "$DOC"
    echo "--- retro-commit first"; s retro-commit
    git log --oneline | head -2
    echo "--- status direction"; s status --json | python3 -c 'import json,sys;print(json.load(sys.stdin)["direction"])'
    open_change() { # slug proposed
      s new "$1" --tier 1 > "$S/new.json"
      W=$(ls -d .claude/worktrees/*-"$1")
      F=$(ls -d "$W"/.sdlc/work/*-"$1")/intent.md
      [ -n "$2" ] && python3 - "$F" "$2" <<'PY'
    import sys,re
    p,v=sys.argv[1:]; t=open(p).read()
    t=re.sub(r'(?m)^(depends_on:.*\n)', r'\g<1>proposed: [%s]\n'%v, t,1); open(p,'w').write(t)
    PY
      echo "$W"
    }
    open_change crash I1 >/dev/null
    W=$(open_change export-drafts "")
    python3 - $W/.sdlc/work/*/intent.md <<'PY'
    import sys,re
    p=sys.argv[1]; t=open(p).read()
    t=re.sub(r'(?m)^# (\d+) — .*$', r'# \1 — Export drafts', t,1); open(p,'w').write(t)
    PY
    open_change share "I5" >/dev/null
    printf '# Direction\n\n## Proposed intents\n\n- I1. Drafts survive a crash\n- I2. Reopen a closed draft\n- I3. Export drafts\n- ~~I4. Search drafts~~ Done: 052\n- I5. Share drafts\n- ~~I6. Sort drafts~~ Dropped: not wanted\n' > "$DOC"
    echo "--- follow-through"; s retro | python3 -c 'import json,sys;print(json.dumps(json.load(sys.stdin)["follow_through"],indent=1))'
    echo "--- report line"; s retro --report | grep -i follow-through
    echo "--- retro-commit drops open I7"; s retro-commit || echo "refused exit $?"
    EOF
    bash $S/e2e.sh $S
Exit: 1
Output:
    DOC={'path': '.sdlc/DIRECTION.md', 'exists': False, 'source': 'host'}
    --- retro-commit first
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [],
      "refusals": [
        "only .sdlc/DIRECTION.md and .sdlc/PRODUCT.md and .sdlc/work/inbox.md may be uncommitted; also changed: {'path': '.sdlc/DIRECTION.md', 'exists': False, 'source': 'host'}"
      ],
      "done": []
    }

### Call 10

Command:
    S=<tmp>/tmp.z5OU0hG755
    sed -i '' 's/\["docs"\]\["direction"\])/["docs"]["direction"]["path"])/' $S/e2e.sh; rm -rf $S/host; bash $S/e2e.sh $S
Exit: 1
Output:
    DOC=.sdlc/DIRECTION.md
    --- retro-commit first
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [
        ".sdlc/DIRECTION.md",
        ".sdlc/retros/2026-12-12.md"
      ],
      "refusals": [],
      "done": [
        "commit"
      ],
      "sha": "0e29b24"
    }
    0e29b24 Retrospective 2026-12-12
    9eaf23f init
    --- status direction
    {'goals': [], 'milestones': [], 'intents': [{'id': 'I1', 'title': 'Drafts survive a crash'}, {'id': 'I2', 'title': 'Reopen a closed draft'}, {'id': 'I3', 'title': 'Export drafts'}, {'id': 'I4', 'title': 'Search drafts'}, {'id': 'I5', 'title
    ls: .claude/worktrees/*-crash: No such file or directory

### Call 11

Command:
    cd <tmp>/tmp.z5OU0hG755; cat new.json; ls -a host host/.claude host/.claude/worktrees
Exit: 1
Output:
      created  <tmp>/tmp.z5OU0hG755/host/.sdlc/work/001-crash/intent.md  (plugin template)

    ■ 001-crash — tier 1, stage: plan
        next: fill in <tmp>/tmp.z5OU0hG755/host/.sdlc/work/001-crash/intent.md (Problem → Outcome → Approach)
    ls: host/.claude: No such file or directory
    ls: host/.claude/worktrees: No such file or directory
    host:
    .
    ..
    .git
    .gitignore
    .sdlc

### Call 12

Command:
    uv run --quiet --script <path-to-clone>/.claude/worktrees/341-retro-intent-titles/scripts/sdlc.py new --help
Exit: 0
Output:
    usage: sdlc.py new [-h] [--tier {1,2}] [--title TITLE] [--worktree]
                       [--base BASE]
                       slug

    positional arguments:
      slug           kebab-case name, e.g. reopen-drafts

    options:
      -h, --help     show this help message and exit
      --tier {1,2}   1 = intent only (default), 2 = intent + spec + plan
      --title TITLE  H1 for the artifacts (default: the slug, de-hyphenated)
      --worktree     create the change in its own worktree and branch,
                     .claude/worktrees/NNN-slug
      --base BASE    what --worktree branches from (git.base)

### Call 13

Command:
    S=<tmp>/tmp.z5OU0hG755
    sed -i '' 's/--tier 1 > /--tier 1 --worktree > /' $S/e2e.sh; rm -rf $S/host; bash $S/e2e.sh $S
Exit: 0
Output:
        "title": "Tag drafts",
        "verdict": "vanished"
       }
      ]
     }
    }
    --- report line
    Follow-through on the retrospective of 2026-12-12: 4 of 7 done or dropped (57%), seeds unread, milestones 0 of 0 and intents 4 of 7.
    --- retro-commit drops open I7
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-12.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-12 is already on main (e9d2c8c): one a day",
        "I7 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised"
      ],
      "done": []
    }
    refused exit 1

### Call 14

Command:
    S=<tmp>/tmp.z5OU0hG755
    cat > $S/drop.sh <<'EOF'
    set -e
    P=<path-to-clone>/.claude/worktrees/341-retro-intent-titles/scripts/sdlc.py
    cd "$1/host"
    export GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
    s() { uv run --quiet --script "$P" "$@"; }
    git checkout -q -- .sdlc/DIRECTION.md
    W=.claude/worktrees/002-export-drafts
    F=$W/.sdlc/work/002-export-drafts/intent.md
    python3 - $F <<'PY'
    import sys,re
    p=sys.argv[1]; t=open(p).read()
    t=re.sub(r'(?m)^(depends_on:.*\n)', r'\g<1>proposed: [I2]\n', t,1)
    t+='\n## Why dropped\n\nNot worth it.\n'
    open(p,'w').write(t)
    PY
    git -C $W add -A; git -C $W commit -qm intent
    (cd $W && s drop --help | head -5; s drop 002) 
    s close 002 || true
    git log --oneline | head -3; ls .claude/worktrees
    s retro | python3 -c 'import json,sys;print([r for r in json.load(sys.stdin)["follow_through"]["intents"]["rows"] if r["id"] in ("I2","I3")])'
    EOF
    bash $S/drop.sh $S
Exit: 1
Output:
    usage: sdlc.py drop [-h] [--check] [id]

    positional arguments:
      id          the change, e.g. 023 (default: this checkout's)

    {
      "change": "002-export-drafts",
      "reached": "plan",
      "paths": [],
      "refusals": [
        ".sdlc/work/002-export-drafts/intent.md has no `## Dropped` section saying why, or it's still a prompt"
      ],
      "done": [],
      "worktree": "<tmp>/tmp.z5OU0hG755/host/.claude/worktrees/002-export-drafts"
    }

### Call 15

Command:
    S=<tmp>/tmp.z5OU0hG755
    sed -i '' 's/## Why dropped/## Dropped/' $S/drop.sh; git -C $S/host/.claude/worktrees/002-export-drafts checkout -q -- . ; bash $S/drop.sh $S
Exit: 0
Output:
        "off_because": "git.push doesn't name close"
      },
      "measure": {
        "coverage": "none: no transcripts for this repo",
        "trailers": [
          "Sdlc-Mode: manual",
          "Sdlc-Coverage: none: no transcripts for this repo",
          "Sdlc-Totals: elapsed=887 required=3 target=4 allowance=1",
          "Sdlc-Rework: final=0",
          "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
          "Sdlc-Runtime: plugin=1.14.1"
        ]
      }
    }
    0d1dc0c Drop 002-export-drafts
    613ef9c Record why 002-export-drafts was dropped
    d597d3a intent
    001-crash
    003-share
    [{'id': 'I2', 'title': 'Reopen a closed draft', 'verdict': 'dropped', 'change': '002-export-drafts'}, {'id': 'I3', 'title': 'Export drafts', 'verdict': 'carried'}]

### Call 16

Command:
    grep -n 'status --json\|## Step 0' skills/intent/SKILL.md
Exit: 0
Output:
    37:## Step 0 — Orient (mechanical, no confirmation needed)
    57:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --json
    68:that proposal from the direction doc: read `direction.intents` from the same `status --json`, and

### Call 17

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/341-retro-intent-titles/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 18

Command:
    S=<tmp>/tmp.z5OU0hG755
    cat > $S/run.sh <<'EOF'
    set -e
    S=$(cd "$(dirname "$0")" && pwd)
    rm -rf "$S/host"
    bash "$S/e2e.sh" "$S"
    bash "$S/drop.sh" "$S"
    EOF
    cat > $S/old.sh <<'EOF'
    set -e
    P=<path-to-clone>/.claude/worktrees/341-retro-intent-titles/scripts/sdlc.py
    cd "$(dirname "$0")/clone"
    uv run --quiet --script "$P" retro > ../retro.json
    python3 -c "import json;ft=json.load(open('../retro.json'))['follow_through'];print(ft['intents'], ft['missing'], ft['n'])"
    uv run --quiet --script "$P" retro --report > ../report.md
    grep -i 'follow-through on' ../report.md
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 19

Command:
    bash <tmp>/tmp.z5OU0hG755/run.sh
Exit: 0
Output:
        "off_because": "git.push doesn't name close"
      },
      "measure": {
        "coverage": "none: no transcripts for this repo",
        "trailers": [
          "Sdlc-Mode: manual",
          "Sdlc-Coverage: none: no transcripts for this repo",
          "Sdlc-Totals: elapsed=887 required=3 target=4 allowance=1",
          "Sdlc-Rework: final=0",
          "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
          "Sdlc-Runtime: plugin=1.14.1"
        ]
      }
    }
    c01960b Drop 002-export-drafts
    4d5b45f Record why 002-export-drafts was dropped
    d74f232 intent
    001-crash
    003-share
    [{'id': 'I2', 'title': 'Reopen a closed draft', 'verdict': 'dropped', 'change': '002-export-drafts'}, {'id': 'I3', 'title': 'Export drafts', 'verdict': 'carried'}]

### Call 20

Command:
    bash <tmp>/tmp.z5OU0hG755/old.sh
Exit: 0
Output:
    None ["the retrospective of 2026-12-11 didn't record its intent titles"] 13
    Follow-through on the retrospective of 2026-12-11: 7 of 13 done or dropped (54%), seeds 4 of 9, milestones 3 of 4 and intents unread.

## Run 2

Session: b3cfe464-9aba-4684-bf66-31b2e4b0a7e4
Task: mend
Replaced: 4cb895dfca336749

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles/.sdlc/work/341-retro-intent-titles && ls -a . build reviews reviews/round-1 runs 2>/dev/null; cat intent.md
Exit: 0
Output:
    - `retro-commit` stays one commit holding only what it holds now: the titles go in a file it
      already commits.
    - An intent title is never matched to a change by title alone if a firmer link can be made. A
      register reference is an id or a quoted title (`ref_matches()`), and a title that is only text
      is read as a question for the person, not a count.
    - A host's direction doc with no such section, and every retrospective already in history, reads as
      it does today.

    ## Open questions

    - ~~Where do the titles live: a section of the direction doc, the report, or both?~~ Resolved: the
      direction doc, as `- I<n>.` lines under `## Proposed intents` (spec R1, R10).
    - ~~How is a proposed title linked to the change that opens it: by the title as written, an id the
      retrospective gives it, or an `idea:`-style line `/sdlc:intent` writes?~~ Resolved: an `I<n>` id
      and a `proposed: [I<n>]` line `/sdlc:intent I<n>` writes; a title alone is only a `same_title`
      question (spec R4, R6, R12).
    - ~~Should a title the next retrospective doesn't find be `carried` (proposed again) or
      `vanished`?~~ Resolved: `carried` while open in the doc, `vanished` once gone with no change
      naming it (spec R5).

### Call 2

Command:
    cat spec.md
Exit: 0
Output:
    - **Titles in the report.** The script renders the report from history and the insights draft, so the skill's titles would need a new draft file and a new `retro-commit` input. The direction doc already carries ids from one retrospective to
    - **An id from the register's id space (`next-entry`) on each title, linked through `idea:`.** `/sdlc:intent` stops on an id the register has no entry for, and ship and close retire whatever `idea:` names. That puts the register's mechanics
    - **Filing each proposed intent as a seed.** That's the Seed disposition. An intent title exists because it needs a decision now, and folding the two together loses the difference the retrospective draws.
    - **Matching by title.** The intent's constraint rules this out. A retitled draft would silently read as `vanished`, and a coincidental title as `done`. Title matches are shown as `same_title` instead.
    - **Ids that can never be reused** (for example, refusing an `I` id any earlier direction doc held). Goals and milestones already accept that a struck, removed id can be numbered again. Scoring considers only ids open at `since` and changes
    - **A `TEMPLATE_READS` entry.** See Contracts touched.

    ## Verification

    Commands that run unattended:

    - `./check.sh` passes: ruff, format, the whole pytest suite including R1–R13's tests, and `claude plugin validate --strict`.
    - `uv run --group dev pytest tests/test_retro.py tests/test_next_up.py tests/test_skills.py tests/test_defaults.py -q -n auto` is green.
    - `uv run --quiet --script scripts/sdlc.py drift` reports nothing for this repo.
    - `uv run --quiet --script scripts/sdlc.py retro --json` on the main checkout (whose last retrospective's doc has no section) shows `follow_through.intents: null` and one intent line in `missing`. The `## Value` text says `intents unread`.

    Checks only you can run:

    - Run `/sdlc:retro` once after this lands. Approve a draft with one proposed title and check that the `Retrospective` commit's direction doc holds `- I1. …` under `## Proposed intents`. Then open it with `/sdlc:intent I1` and check that the
    - `sdlc.py run-cases` for the retro and intent skills' cases, if you want the paid check on their wording.

### Call 3

Command:
    cat decisions.md notes.md build/round-1.gate.md build/round-1.md; cat build/round-1.files; ls checks.md 2>/dev/null; cat reviews/round-1/behaviour.md
Exit: 0
Output:
    **Drift.** `sdlc.py drift` reports nothing breaking, nothing to refresh and nothing to report.

    **Gate.** `build/round-1.gate.md` records a pass with `Scope: round`. The whole suite is left to the landing's gate.

    **checks.md.** The change has none, so there is nothing to predict.

    **Not run.**
    - The `/sdlc:retro` and `/sdlc:intent I<n>` skills themselves, which need a model session and a person's yes. I read their diffs against R11 and R12 and found no gap. The spec leaves this to the person, along with `run-cases`.
    - A change shipped and closed within the window. The fixture covered open changes and a closed drop; the shipped case rests on the gate record.

    D1 and D2 are already in `decisions.md` as defaults, so I haven't raised them again.

    ## Evidence

    $ bash <tmp>/tmp.z5OU0hG755/run.sh

    $ bash <tmp>/tmp.z5OU0hG755/old.sh

    $ cd <path-to-clone> && uv run --quiet --script scripts/sdlc.py drift

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles && git status --short && git diff scripts skills templates
Exit: 0
Output:
     >
     > Groups: 009
    +>
    +> - I1. Drafts survive a crash
     > ```
     >
     > A goal ends with the outcomes in the product doc it answers to, and a milestone's `Serves:` line
    @@ -56,6 +58,12 @@ met, ending with the outcomes it answers to, `(O1, O3)`; a closed one struck,
     before ids) it groups, and a `Serves:` line naming the goal it reaches (and so its outcomes) or the
     outcomes themselves. In the order they should land.>

    +## Proposed intents
    +
    +<Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
    +from one retrospective to the next until a change opens it (`/sdlc:intent I<n>`) or it is struck,
    +`- ~~I<n>. …~~ Done: <change>`, `Dropped: <reason>`. "None proposed" is an answer.>
    +
     ## Next major release

     <What the next release that changes what its users do would contain, and why it is major (see the

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles && grep -n "def fixture\|def retro_repo\|def test_follow_through_scores_the_proposed_intents\|def test_a_matching_title\|def test_retro_commit_refuses_dropping_an_open_proposed\|def _retro\b\|def commit_retro\|def closed\|def close_change" tests/test_retro.py | head -40; sed -n "/def test_follow_through_scores_the_proposed_intents/,+70p" tests/test_retro.py; grep -n "def cmd_retro_commit" -A40 scripts/retro.py | head -80; grep -n "retro-commit\|\"--direction\"\|--report-file\|--json\|\"retro\"" scripts/sdlc.py | head -30; cat .gitignore; ls .sdlc
Exit: 0
Output:
    .pytest_cache/
    .ruff_cache/
    .claude/worktrees/
    .sdlc/terms.local
    .sdlc/hosts.local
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

### Call 6

Command:
    mktemp -d; cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; sed -n 8470,8500p scripts/sdlc.py; cat .sdlc/config.toml; sed -n 5416,5520p scripts/retro.py; sed -n '/^def _retrospective/,+30p;/^def _repo(/,+30p;/^def _close(/,+30p;/^def _drop(/,+30p;/^def _open_change(/,+25p' tests/test_retro.py; grep -n "^INTENTS_THEN\|^INTENTS_NOW" -A20 tests/test_retro.py; sed -n '/def report_path\|def insights_rel\|def experience_rel/,+6p' scripts/retro.py
Exit: 0
Output:
    3388-# Direction
    3389-
    3390-## Proposed intents
    3391-
    3392-- I1. Closed by a change
    3393-- I2. Open as a change
    3394-- I3. Dropped as a change
    3395-- ~~I4. Struck done~~ Done: by hand
    3396-- ~~I5. Struck dropped~~ Dropped: not worth it
    3397-- ~~I6. Struck revised~~ Revised → I9: smaller
    3398-- I8. Still waiting
    3399-- I9. Smaller
    3400-"""
    3401-
    3402-
    3403-def _open_change(root: Path, name: str, title: str, proposed: str = "") -> None:
    3404-    """An open change's folder in the main checkout, its intent naming `proposed`."""
    3405-    nid, slug = name.split("-", 1)
    3406-    folder = root / ".sdlc" / "work" / name
    3407-    folder.mkdir(parents=True)

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; for c in new ship drop close; do uv run --quiet --script scripts/sdlc.py $c --help; done
Exit: 0
Output:
                       fixed
      --through ID     the highest finding id the question was asked over
      --confirmed IDS  a factory run's open defaults the yes confirmed as shown,
                       `D2,D3`: ticked
    usage: sdlc.py drop [-h] [--check] [id]

    positional arguments:
      id          the change, e.g. 023 (default: this checkout's)

    options:
      -h, --help  show this help message and exit
      --check     preconditions only, write nothing
    usage: sdlc.py close [-h] [--check] [id]

    positional arguments:
      id          the change, e.g. 023 (default: this checkout's)

    options:
      -h, --help  show this help message and exit
      --check     preconditions only, write nothing

### Call 8

Command:
    D=<tmp>/tmp.DjQC33iXso
    cat > $D/old.sh <<'EOF'
    set -e
    W=<path-to-clone>/.claude/worktrees/341-retro-intent-titles
    T=$(mktemp -d)
    git clone -q "$W" "$T/clone"
    cd "$T/clone"
    git branch -q main origin/main
    git checkout -q main
    # no host command runs and nothing reaches GitHub: drop [retro], set the tracker to none
    python3 -I - <<'PY'
    import re
    p = ".sdlc/config.toml"
    s = open(p).read()
    s = s[: s.index("[retro]")].replace('target = "github"', 'target = "none"')
    open(p, "w").write(s)
    PY
    uv run --quiet --script "$W/scripts/sdlc.py" retro > "$T/retro.json"
    python3 -I -c 'import json,sys; ft=json.load(open(sys.argv[1]))
    ft=ft.get("follow_through") or ft["value"]["follow_through"]
    print("since", ft["since"], "n", ft["n"], "share", ft["share"])
    print("intents", ft["intents"]); print("missing", ft["missing"])' "$T/retro.json"
    uv run --quiet --script "$W/scripts/sdlc.py" retro --report > "$T/report.md"
    grep -i 'follow-through on' "$T/report.md"
    EOF
    cat > $D/run.sh <<'EOF'
    W=<path-to-clone>/.claude/worktrees/341-retro-intent-titles
    T=$(mktemp -d)
    printf '[user]\nname = t\nemail = t@example.com\n[commit]\ngpgsign = false\n[tag]\ngpgsign = false\n' > "$T/gitconfig"
    export GIT_CONFIG_GLOBAL="$T/gitconfig"
    S() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; }
    mkdir "$T/host"; cd "$T/host"
    git init -q -b main; echo host > README.md; printf '.claude/worktrees/\n' > .gitignore
    git add -A; git commit -q -m init
    mkdir .sdlc
    printf '# Direction\n\n## Proposed intents\n\n- I1. Built by a change\n- I2. Dropped by a change\n- I3. Struck done\n- I4. Struck dropped\n- I5. Removed by hand\n- I6. Still waiting\n- I7. Same title\n' > .sdlc/DIRECTION.md
    echo "== first retro-commit"; S retro-commit; echo "exit $?"
    echo "== status direction.intents"
    S status --json > "$T/status.json"
    python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["direction"]["intents"])' "$T/status.json"

    open_change() {  # slug title proposed-line
      S new "$1" --title "$2" --worktree > "$T/new.json"; echo "new $1 exit $?"
    }
    fill() {  # dir proposed
      python3 -I - "$1" "$2" <<'PY'
    import sys, re, pathlib
    p = next(pathlib.Path(sys.argv[1], ".sdlc/work").glob("0*/intent.md"))
    s = p.read_text()
    head, _, _ = s.partition("\n# ")
    title = re.search(r"^# .*$", s, re.M).group(0)
    if sys.argv[2]:
        head = head.replace("\n---", f"\nproposed: {sys.argv[2]}\n---", 1) if head.count("---") > 1 else head
        if "proposed:" not in head:
            i = head.rindex("\n---")
            head = head[:i] + f"\nproposed: {sys.argv[2]}" + head[i:]
    p.write_text(f"{head}\n{title}\n\n## Problem\n\nA problem.\n\n## Outcome\n\n- An outcome.\n")
    PY
    }
    open_change built-change "Built by a change"; wt=.claude/worktrees/001-built-change
    fill $wt "[I1]"; echo code > $wt/built.txt; git -C $wt add -A
    echo "== ship 001"; S -h >/dev/null; (cd $wt && S ship 001 --add built.txt); echo "ship exit $?"
    git -C $wt log --oneline -3
    echo "== close 001"; S close 001; echo "close exit $?"

    open_change dropped-change "Dropped by a change"; wt=$(ls -d .claude/worktrees/002-*)
    fill $wt "[I2]"; printf '\n## Dropped\n\nNot needed.\n' >> $wt/.sdlc/work/002-*/intent.md
    (cd $wt && S drop 002); echo "drop exit $?"
    S close 002; echo "close exit $?"

    open_change same-title "Same title"
    git log --oneline --first-parent | head -8

    python3 -I - <<'PY'
    p = ".sdlc/DIRECTION.md"
    s = open(p).read()
    s = s.replace("- I3. Struck done", "- ~~I3. Struck done~~ Done: by hand")
    s = s.replace("- I4. Struck dropped", "- ~~I4. Struck dropped~~ Dropped: not worth it")
    s = s.replace("- I5. Removed by hand\n", "")
    open(p, "w").write(s)
    PY
    echo "== follow-through"
    S retro > "$T/retro.json"; echo "retro exit $?"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1]))
    ft=d.get("follow_through") or d["value"]["follow_through"]
    print("n", ft["n"], "share", ft["share"], "missing", ft["missing"])
    for r in ft["intents"]["rows"]: print(r)' "$T/retro.json"
    S retro --report > "$T/report.md"; grep -i 'follow-through on' "$T/report.md"
    echo "== retro-commit that drops the open I6"
    sed -i '' '/I6\. Still waiting/d' .sdlc/DIRECTION.md
    S retro-commit; echo "exit $?"
    echo "== drift"
    EOF
    bash $D/old.sh
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: b0w6w0w7n). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/b3cfe464

### Call 9

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/b3cfe464-9aba-4684-bf66-31b2e4b0a7e4/tasks/b0w6w0w7n.output; for i in $(seq 100); do grep -qi 'follow-through on\|Error\|fatal' $f && break; sleep 5; done; cat $f
Exit: 0
Output:
    since 2026-12-11 n 13 share 0.54
    intents None
    missing ["the retrospective of 2026-12-11 didn't record its intent titles"]
    Follow-through on the retrospective of 2026-12-11: 7 of 13 done or dropped (54%), seeds 4 of 9, milestones 3 of 4 and intents unread.

    [exited with code 0]

### Call 10

Command:
    bash <tmp>/tmp.DjQC33iXso/old.sh
Exit: 0
Output:
    since 2026-12-11 n 13 share 0.54
    intents None
    missing ["the retrospective of 2026-12-11 didn't record its intent titles"]
    Follow-through on the retrospective of 2026-12-11: 7 of 13 done or dropped (54%), seeds 4 of 9, milestones 3 of 4 and intents unread.

### Call 11

Command:
    bash <tmp>/tmp.DjQC33iXso/run.sh
Exit: 0
Output:
    {'id': 'I3', 'title': 'Struck done', 'verdict': 'done'}
    {'id': 'I4', 'title': 'Struck dropped', 'verdict': 'dropped'}
    {'id': 'I5', 'title': 'Removed by hand', 'verdict': 'vanished'}
    {'id': 'I6', 'title': 'Still waiting', 'verdict': 'carried'}
    {'id': 'I7', 'title': 'Same title', 'verdict': 'carried', 'same_title': ['003-same-title']}
    Follow-through on the retrospective of 2026-12-12: 4 of 7 done or dropped (57%), seeds unread, milestones 0 of 0 and intents 4 of 7.
    == retro-commit that drops the open I6
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-12.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-12 is already on main (9d28c77): one a day",
        "I5 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised",
        "I6 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised"
      ],
      "done": []
    }
    exit 1
    == drift

### Call 12

Command:
    cd <tmp>/tmp.DjQC33iXso && python3 -I - <<'EOF'
    s = open("run.sh").read()
    s = s.replace('p.write_text(f"{head}', 'head = re.sub(r"(?m)^impact:.*$", "impact: patch", head)\np.write_text(f"{head}')
    s = s.replace('echo "== drift"\n', '')
    s = s.replace('echo "== ship 001"; S -h >/dev/null; ', 'echo "== ship 001"; ')
    open("run.sh", "w").write(s)
    EOF
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/341-retro-intent-titles

### Call 13

Command:
    bash <tmp>/tmp.DjQC33iXso/run.sh
Exit: 0
Output:
    {'id': 'I2', 'title': 'Dropped by a change', 'verdict': 'dropped', 'change': '002-dropped-change'}
    {'id': 'I3', 'title': 'Struck done', 'verdict': 'done'}
    {'id': 'I4', 'title': 'Struck dropped', 'verdict': 'dropped'}
    {'id': 'I5', 'title': 'Removed by hand', 'verdict': 'vanished'}
    {'id': 'I6', 'title': 'Still waiting', 'verdict': 'carried'}
    {'id': 'I7', 'title': 'Same title', 'verdict': 'carried', 'same_title': ['003-same-title']}
    Follow-through on the retrospective of 2026-12-12: 4 of 7 done or dropped (57%), seeds unread, milestones 0 of 0 and intents 4 of 7.
    == retro-commit that drops the open I6
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-12.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-12 is already on main (3fea24e): one a day",
        "I5 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised",
        "I6 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised"
      ],
      "done": []
    }
    exit 1

### Call 14

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/341-retro-intent-titles/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 15

Command:
    python3 -I - <<'EOF'
    p = "<tmp>/tmp.DjQC33iXso/run.sh"
    s = open(p).read().replace("echo code > $wt/built.txt; git -C $wt add -A", "echo code > $wt/built.txt")
    open(p, "w").write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    bash <tmp>/tmp.DjQC33iXso/run.sh
Exit: 0
Output:
    {'id': 'I2', 'title': 'Dropped by a change', 'verdict': 'dropped', 'change': '002-dropped-change'}
    {'id': 'I3', 'title': 'Struck done', 'verdict': 'done'}
    {'id': 'I4', 'title': 'Struck dropped', 'verdict': 'dropped'}
    {'id': 'I5', 'title': 'Removed by hand', 'verdict': 'vanished'}
    {'id': 'I6', 'title': 'Still waiting', 'verdict': 'carried'}
    {'id': 'I7', 'title': 'Same title', 'verdict': 'carried', 'same_title': ['003-same-title']}
    Follow-through on the retrospective of 2026-12-12: 4 of 7 done or dropped (57%), seeds unread, milestones 0 of 0 and intents 4 of 7.
    == retro-commit that drops the open I6
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-12.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-12 is already on main (bf53036): one a day",
        "I5 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised",
        "I6 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised"
      ],
      "done": []
    }
    exit 1

### Call 17

Command:
    python3 -I - <<'EOF'
    p = "<tmp>/tmp.DjQC33iXso/run.sh"
    s = open(p).read().replace('echo "ship exit $?"', 'echo "ship exit $?"; git -C $wt commit -q -m "001: built change"')
    open(p, "w").write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    bash <tmp>/tmp.DjQC33iXso/run.sh
Exit: 0
Output:
    {'id': 'I2', 'title': 'Dropped by a change', 'verdict': 'dropped', 'change': '002-dropped-change'}
    {'id': 'I3', 'title': 'Struck done', 'verdict': 'done'}
    {'id': 'I4', 'title': 'Struck dropped', 'verdict': 'dropped'}
    {'id': 'I5', 'title': 'Removed by hand', 'verdict': 'vanished'}
    {'id': 'I6', 'title': 'Still waiting', 'verdict': 'carried'}
    {'id': 'I7', 'title': 'Same title', 'verdict': 'carried', 'same_title': ['003-same-title']}
    Follow-through on the retrospective of 2026-12-12: 4 of 7 done or dropped (57%), seeds unread, milestones 0 of 0 and intents 4 of 7.
    == retro-commit that drops the open I6
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-12.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-12 is already on main (4f8a931): one a day",
        "I5 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised",
        "I6 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised"
      ],
      "done": []
    }
    exit 1

