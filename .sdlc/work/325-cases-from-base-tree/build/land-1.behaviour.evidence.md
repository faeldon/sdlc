# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6d414b00-f05a-412b-ae2e-ee1b4e7f834e
Task: land-review

### Call 1

Command:
    ls .sdlc/work/325-cases-from-base-tree .sdlc/work/325-cases-from-base-tree/build .sdlc/work/325-cases-from-base-tree/reviews/* && git log --oneline -5 && git diff --stat 10083026dd25afb8a4df01891e96675d83c24d34...HEAD
Exit: 0
Output:
     .../325-cases-from-base-tree/runs/builder.sessions |    1 +
     .../work/325-cases-from-base-tree/runs/costs.jsonl |   14 +
     .sdlc/work/325-cases-from-base-tree/runs/held.md   |    6 +
     .../325-cases-from-base-tree/runs/land-step.md     |    6 +
     .../325-cases-from-base-tree/runs/land-times.jsonl |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../325-cases-from-base-tree/runs/spec-draft.md    |  170 +++
     .../runs/spec-questions.md                         |   15 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/325-cases-from-base-tree/runs/step.md   |    6 +
     .sdlc/work/325-cases-from-base-tree/spec.md        |  170 +++
     AGENTS.md                                          |    7 +-
     docs/REFERENCE.md                                  |   49 +-
     scripts/sdlc.py                                    |  220 +++-
     skills/ship/cases.md                               |    2 +-
     tests/test_host_cases.py                           |  492 +++++++-
     46 files changed, 4220 insertions(+), 151 deletions(-)

### Call 2

Command:
    ls .sdlc/work/325-cases-from-base-tree/checks.md; cat .sdlc/work/325-cases-from-base-tree/build/round-2.gate.md | head -30; git diff 10083026dd25afb8a4df01891e96675d83c24d34...HEAD -- scripts/sdlc.py docs skills AGENTS.md
Exit: 0
Output:
    +# `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, with no
    +# prompt, from a fresh checkout of the base branch's tip (`_base_tree()`, 325), the change's
    +# checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
    +# its paid `run` runs only in `run-cases`, which keeps asking.
     READ_ONLY = (
         "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
         "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    diff --git a/skills/ship/cases.md b/skills/ship/cases.md
    index 01f0fe70..200b16f6 100644
    --- a/skills/ship/cases.md
    +++ b/skills/ship/cases.md
    @@ -12,7 +12,7 @@ why) and that the run is paid and capped at the part's `cap_usd` (an unread scop
     say its cap is unknown), and only then run `sdlc.py
     run-cases <NNN>`, the same way as `accept`: no rule here, so the person answers the prompt it
     raises, and never a command line with `eval` in it, which the harness refuses from a worktree. A
    -host's run is the host's own runner, and `run-cases` reads only its last line, the note; what
    +host's run is the base branch's own runner, and `run-cases` reads only its last line, the note; what
     follows about reruns and the sandbox is this plugin's suite. There, a case that fails reruns alone,
     once, inside that run and under its cap, and fails only when its rerun fails too; a run whose trace
     shows the sandbox couldn't start git is `environment`, never rerun or counted against the skill. It

### Call 3

Command:
    sed -n 1,200p tests/test_host_cases.py; grep -n "def cmd_run_cases\|def cmd_cases\b\|def cmd_new\|add_parser(\"run-cases\"\|add_parser(\"cases\"\|def _remove_workspace" -A3 scripts/sdlc.py; cat .sdlc/work/325-cases-from-base-tree/findings.md | head -60
Exit: 0
Output:
    ## F3. [important] [contract] the comment above `READ_ONLY` still says `preflight` runs a host's `[cases] scope` "from the change's checkout, so code the change can edit runs with no prompt".

    scripts/sdlc.py:10543: the comment above `READ_ONLY` still says `preflight` runs a host's `[cases] scope` "from the change's checkout, so code the change can edit runs with no prompt". This change makes that false, and it is the comment tha

    Evidence: scripts/sdlc.py:10543
    Class: code review, round 1
    Disposition: fixed
    By: code

    ## F4. [nit] [correctness] `tempfile.mkdtemp()` and `tree.mkdir()` can raise `OSError` (temp folder full or unwritable), which would end `preflight` in a traceback instead of an `unread` scope with a reason

    scripts/sdlc.py:4475: `tempfile.mkdtemp()` and `tree.mkdir()` can raise `OSError` (temp folder full or unwritable), which would end `preflight` in a traceback instead of an `unread` scope with a reason

    Evidence: scripts/sdlc.py:4475
    Class: code review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: code

    ## F5. [nit] [correctness] where symlinks can't be made, the whole test skips, including the `cd` case, which needs no symlink; parametrize the two as R3 says

### Call 4

Command:
    S=$(mktemp -d); echo "$S"; cat > "$S/mk.sh" <<'EOF'
    set -eu
    S=$1; H="$S/host dir"
    mkdir -p "$H/tools" "$H/.sdlc/work"; cd "$H"
    git init -q -b main
    printf 'a host\n' > README.md
    printf '[cases]\nscope = "./cases scope {base} {checkout}"\nrun = "./cases run {base} {checkout} {out}"\n' > .sdlc/config.toml
    cat > cases <<'P'
    #!/usr/bin/env python3
    import os, subprocess, sys
    sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "tools"))
    import casemap
    kind, base, co = sys.argv[1:4]
    diff = subprocess.run(["git","-C",co,"diff","--name-only",base],capture_output=True,text=True).stdout.split()
    new = subprocess.run(["git","-C",co,"ls-files","--others","--exclude-standard"],capture_output=True,text=True).stdout.split()
    open(os.environ["LOG"],"a").write(f"{kind} cwd={os.getcwd()} base={base[:8]} co={co} diff={[p for p in diff+new if p.startswith('skills/')]}\n")
    print(casemap.SCOPE if kind == "scope" else casemap.RUN)
    sys.exit(0 if kind == "scope" else casemap.CODE)
    P
    chmod +x cases
    cat > tools/casemap.py <<'P'
    SCOPE = '{"skills":["drafts"],"cases":[{"name":"reopen-drafts","suite":"drafts","allowance":1}],"cap_usd":2}'
    RUN = "Skill evals: ran, 0 of 1; failed: reopen-drafts"
    CODE = 1
    P
    git add -A; git -c user.name=t -c user.email=t@example.invalid commit -qm init
    W="$H/.claude/worktrees/001-reopen-drafts"
    git worktree add -q -b 001-reopen-drafts "$W"
    mkdir -p "$W/.sdlc/work/001-reopen-drafts" "$W/skills/drafts"
    printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 1\nimpact: patch\nstage: build\ncreated: 2026-12-08\nupdated: 2026-12-08\nidea:\ndepends_on:\n---\n\n# 001 — Reopen drafts\n' > "$W/.sdlc/work/001-reopen-drafts/intent.md"
    cat > "$W/tools/casemap.py" <<'P'
    SCOPE = '{"skills":[],"cases":[],"cap_usd":0}'
    RUN = "Skill evals: ran, 1 of 1"
    CODE = 0
    P
    git -C "$W" add -A; git -C "$W" -c user.name=t -c user.email=t@example.invalid commit -qm work
    printf 'drafts\n' > "$W/skills/drafts/SKILL.md"
    printf 'staged\n' > staged.txt; git add staged.txt
    EOF
    sh "$S/mk.sh" "$S" && echo made
Exit: 0
Output:
    <tmp>/tmp.yI6Azl75Nj
    made

### Call 5

Command:
    S=<tmp>/tmp.yI6Azl75Nj; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" cases 001
Exit: 0
Output:
    {
      "available": true,
      "source": "host",
      "skills": [
        "drafts"
      ],
      "scope": [
        "reopen-drafts"
      ],
      "cases": {
        "reopen-drafts": {
          "suite": "drafts",
          "allowance": 1
        }
      },
      "cap_usd": 2
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-tree

### Call 6

Command:
    S=<tmp>/tmp.yI6Azl75Nj; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" run-cases 001
Exit: 1
Output:
    {
      "run": ".sdlc/reports/cases-2026-12-08-1",
      "scope": "change",
      "change": "001-reopen-drafts",
      "cases": [
        "reopen-drafts"
      ],
      "source": "host",
      "skills": [
        "drafts"
      ],
      "cap_usd": 2,
      "failed": [
        "reopen-drafts"
      ],
      "environment": [],
      "passed_on_rerun": [],
      "passed": false,
      "note": "Skill evals: ran, 0 of 1; failed: reopen-drafts; run: .sdlc/reports/cases-2026-12-08-1"
    }

### Call 7

Command:
    S=<tmp>/tmp.yI6Azl75Nj; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" preflight 001 > $S/preflight.json; echo "exit $?"; python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("cases"))' $S/preflight.json; cat $S/calls.log; ls -d "${TMPDIR}"sdlc-cases-* 2>&1; git -C "$S/host dir" worktree list; git -C "$S/host dir" status --porcelain; git status --porcelain
Exit: 0
Output:
    exit 0
    {'available': True, 'source': 'host', 'skills': ['drafts'], 'scope': ['reopen-drafts'], 'cases': {'reopen-drafts': {'suite': 'drafts', 'allowance': 1}}, 'cap_usd': 2}
    scope cwd=<tmp>/sdlc-cases-c5lwwfmh/tree base=f5671f29 co=<tmp>/tmp.yI6Azl75Nj/host dir/.claude/worktrees/001-reopen-drafts diff=['skills/
    scope cwd=<tmp>/sdlc-cases-cuablo_g/tree base=f5671f29 co=<tmp>/tmp.yI6Azl75Nj/host dir/.claude/worktrees/001-reopen-drafts diff=['skills/
    run cwd=<tmp>/sdlc-cases-xi61jswt/tree base=f5671f29 co=<tmp>/tmp.yI6Azl75Nj/host dir/.claude/worktrees/001-reopen-drafts diff=['skills/dr
    scope cwd=<tmp>/sdlc-cases-794qvfzq/tree base=f5671f29 co=<tmp>/tmp.yI6Azl75Nj/host dir/.claude/worktrees/001-reopen-drafts diff=['skills/
    (eval):1: no matches found: <tmp>/sdlc-cases-*
    <tmp>/tmp.yI6Azl75Nj/host dir                                     f5671f2 [main]
    <tmp>/tmp.yI6Azl75Nj/host dir/.claude/worktrees/001-reopen-drafts 2a024aa [001-reopen-drafts]
    A  staged.txt
    ?? .claude/
    ?? skills/
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-tree

### Call 8

Command:
    uv run --group dev pytest tests/test_host_cases.py -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....................................................................     [100%]
    68 passed in 40.74s

