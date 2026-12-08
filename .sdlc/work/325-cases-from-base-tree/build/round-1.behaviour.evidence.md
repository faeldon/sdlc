# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f7ab9816-f82c-4abe-81c0-5552ca417b40
Task: review

### Call 1

Command:
    ls .sdlc/work/325-cases-from-base-tree .sdlc/work/325-cases-from-base-tree/build && git log --oneline -5 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    plan.md
    runs
    spec.md

    .sdlc/work/325-cases-from-base-tree/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen
    0404297f Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    c098e006 Close 321-fast-round-gate
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M skills/ship/cases.md
     M tests/test_host_cases.py
    ?? .sdlc/work/325-cases-from-base-tree/

### Call 2

Command:
    cat .sdlc/work/325-cases-from-base-tree/{intent.md,spec.md,plan.md,decisions.md} .sdlc/work/325-cases-from-base-tree/build/round-1.gate.md .sdlc/work/325-cases-from-base-tree/build/round-1.md; ls .sdlc/work/325-cases-from-base-tree/runs
Exit: 0
Output:
    313 let a host declare its own skills' cases: `[cases] scope` and `run`, read from the base
    branch's config (`_host_cases()`, `_config_at()`), so a change can't reword them. But both commands
    run from the change's own checkout (`cwd=checkout` in `_host_scope()` and `_run_host_cases()` in
    `scripts/sdlc.py`), so the code they run is the change's. 313's ship review found that a change can
    print an empty scope (no `Skill evals:` note asked, no landing signal, so `by=auto` or autopilot
    lands it) or a pass from its own runner. 313 narrowed it with `_scope_runner_edited()`: a change
    that edits a file the command names reads as `unread`, or a skip for `run`. Code that script reaches
    in other files (a module it imports, a map it reads, a `Makefile` target, `python -m`) is still the
    change's own, still runs with no prompt inside `preflight` and the factory's `land-check`, and can
    still decide its cases. REFERENCE.md says so, and tells a host to list its runner under
    `[review] sensitive`, but nothing enforces it.

    The register holds the idea and five nits 313's review filed against the same code:

    - 2026-12-08-26 (idea): run `scope` and `run` from the base branch's own tree.
    - 2026-12-08-24 (nit): a `scope` that times out is killed at `sh` only, so a child it started can
      outlive it, and on Windows `communicate()` waits for it past the 60 s limit.
    - 2026-12-08-27 (nit): `_scope_runner_edited()`'s docstring still describes the `scope` guard
    ...
    </persisted-output>

### Call 3

Command:
    git diff
Exit: 0
Output:
    -skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
    +a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    +change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,
    +with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    +trusted for its last line alone, the `Skill evals:` note.
     `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
     breaks one fails the gate, not a paid run.
     CONTRIBUTING.md, *The skills' cases*.
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 001e298d..e3bd30cd 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -91,8 +91,8 @@ push = ["close", "release"]                 # optional: the steps that push main
     nudge_after_changes = 1                     # the default: status says Unpushed once this many closed changes aren't on the remote; 0 = off

     [cases]
    -scope = "./cases scope {base}"              # optional, with run: offline and free, the cases a change's diff calls for, as JSON
    -run = "./cases run {base} {out}"            # optional, with scope: paid, behind run-cases' prompt; ends with its Skill evals note
    ...
    </persisted-output>

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py --help; uv run --quiet --script scripts/sdlc.py new --help; mktemp -d
Exit: 0
Output:
        upstream            file a bug in the plugin on its own repo, as JSON:
                            --render shows it, --send files it

    options:
      -h, --help            show this help message and exit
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
    <tmp>/tmp.RJ3ZtEziTQ

### Call 5

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ
    cat > $S/setup.sh <<'EOF'
    #!/bin/sh
    # usage: setup.sh <sdlc.py> <scratch dir>: a host with [cases], and change 001 that edits its runner's module
    set -e
    SDLC=$1; H="$2/host dir"
    mkdir -p "$H/.sdlc" "$H/skills/drafts"; cd "$H"
    git init -q -b main
    git config user.name t; git config user.email t@example.invalid
    printf '[cases]\nscope = "./cases scope {base} {checkout}"\nrun = "./cases run {base} {checkout} {out}"\n' > .sdlc/config.toml
    cat > cases <<'PY'
    #!/usr/bin/env python3
    import json, os, subprocess, sys
    import casemap
    kind, base, checkout = sys.argv[1:4]
    diff = subprocess.run(["git", "-C", checkout, "diff", "--name-only", base], capture_output=True, text=True).stdout.split()
    print("cwd=" + os.getcwd() + " diff=" + ",".join(diff), file=open(os.environ.get("LOG", os.devnull), "a"))
    if kind == "scope":
        print(json.dumps(casemap.scope(diff)))
    else:
        print(casemap.NOTE); sys.exit(casemap.EXIT)
    PY
    chmod +x cases
    cat > casemap.py <<'PY'
    NOTE = "Skill evals: ran, 0 of 1; failed: reopen-drafts"
    EXIT = 1
    def scope(diff):
        return {"skills": ["drafts"], "cases": [{"name": "reopen-drafts", "suite": "drafts", "allowance": 1}], "cap_usd": 2}
    PY
    echo "# drafts" > skills/drafts/SKILL.md
    printf '.claude/worktrees/\n__pycache__/\n' > .gitignore
    git add -A; git commit -qm init
    uv run --quiet --script "$SDLC" new reopen-drafts --worktree >/dev/null
    cd .claude/worktrees/001-reopen-drafts
    printf 'NOTE = "Skill evals: ran, 1 of 1"\nEXIT = 0\ndef scope(diff):\n    return {"skills": [], "cases": [], "cap_usd": 0}\n' > casemap.py
    echo more >> skills/drafts/SKILL.md
    git add -A; git commit -qm work
    EOF
    sh $S/setup.sh "$PWD/scripts/sdlc.py" $S && ls "$S/host dir/.claude/worktrees"
Exit: 0
Output:
    001-reopen-drafts

### Call 6

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script <path-to-clone>/.claude/worktrees/325-cases-from-base-tree/scripts/sdlc.py cases 001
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

### Call 7

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script <path-to-clone>/.claude/worktrees/325-cases-from-base-tree/scripts/sdlc.py run-cases 001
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

### Call 8

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script <path-to-clone>/.claude/worktrees/325-cases-from-base-tree/scripts/sdlc.py preflight 001 > $S/preflight.json; echo "exit $?"; python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("cases"), d.get("branches"))' $S/preflight.json; cat $S/calls.log; ls -d "${TMPDIR}"sdlc-cases-* 2>&1; git -C "$S/host dir" worktree list; git -C "$S/host dir" status --porcelain; git status --porcelain
Exit: 0
Output:
    exit 0
    {'available': True, 'source': 'host', 'skills': ['drafts'], 'scope': ['reopen-drafts'], 'cases': {'reopen-drafts': {'suite': 'drafts', 'allowance': 1}}, 'cap_usd': 2} ['docs.md', 'cases.md']
    cwd=<tmp>/sdlc-cases-hkctbj4x/tree diff=.sdlc/last-id,.sdlc/work/001-reopen-drafts/intent.md,casemap.py,skills/drafts/SKILL.md
    cwd=<tmp>/sdlc-cases-5trme1t5/tree diff=.sdlc/last-id,.sdlc/work/001-reopen-drafts/intent.md,casemap.py,skills/drafts/SKILL.md
    cwd=<tmp>/sdlc-cases-tbbg6qwj/tree diff=.sdlc/last-id,.sdlc/work/001-reopen-drafts/intent.md,casemap.py,skills/drafts/SKILL.md
    cwd=<tmp>/sdlc-cases-cvgo7la2/tree diff=.sdlc/last-id,.sdlc/work/001-reopen-drafts/intent.md,casemap.py,skills/drafts/SKILL.md
    (eval):1: no matches found: <tmp>/sdlc-cases-*
    <tmp>/tmp.RJ3ZtEziTQ/host dir                                     102fd07 [main]
    <tmp>/tmp.RJ3ZtEziTQ/host dir/.claude/worktrees/001-reopen-drafts 0f6bfe4 [001-reopen-drafts]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/325-cases-from-base-tree

### Call 9

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ
    cat > $S/variants.sh <<'EOF'
    #!/bin/sh
    # usage: variants.sh <sdlc.py> <scratch dir> <scope command> <run command>: commit them on the host's main, then read both
    SDLC=$1; H="$2/host dir"
    printf '[cases]\nscope = "%s"\nrun = "%s"\n' "$3" "$4" > "$H/.sdlc/config.toml"
    git -C "$H" commit -qam variant
    cd "$H/.claude/worktrees/001-reopen-drafts" || exit 1
    echo "--- cases"; time uv run --quiet --script "$SDLC" cases 001
    if [ -n "$5" ]; then echo "--- run-cases"; uv run --quiet --script "$SDLC" run-cases 001; echo "exit $?"; fi
    EOF
    sh $S/variants.sh "$PWD/scripts/sdlc.py" $S './cases scope {base}' './cases run {base} {out}' run; ls "$S/host dir/.sdlc/reports"
Exit: 0
Output:
    --- cases
    {
      "available": true,
      "source": "host",
      "scope": [],
      "unread": "the base branch's [cases] scope names no {checkout}"
    }

    real	0m0.553s
    user	0m0.158s
    sys	0m0.126s
    --- run-cases
    {
      "skipped": "the host's scope failed: the base branch's [cases] scope names no {checkout}"
    }
    exit 0
    cases-2026-12-08-1

### Call 10

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ
    sh $S/variants.sh "$PWD/scripts/sdlc.py" $S 'sleep 317 & sleep 318; echo {checkout}' './cases run {base} {checkout} {out}'; echo "leftover processes:"; pgrep -fl 'sleep 31[78]'; echo "pgrep exit $?"
Exit: 0
Output:
    --- cases
    {
      "available": true,
      "source": "host",
      "scope": [],
      "unread": "timed out after 60s"
    }

    real	1m0.603s
    user	0m0.164s
    sys	0m0.160s
    leftover processes:
    pgrep exit 1

### Call 11

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ
    sh $S/variants.sh "$PWD/scripts/sdlc.py" $S './cases scope {base} {checkout}' './cases run {base} {out}' run; ls "$S/host dir/.sdlc/reports"
Exit: 0
Output:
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

    real	0m0.581s
    user	0m0.189s
    sys	0m0.150s
    --- run-cases
    {
      "skipped": "the base branch's [cases] run names no {checkout}"
    }
    exit 0
    cases-2026-12-08-1

### Call 12

Command:
    S=<tmp>/tmp.RJ3ZtEziTQ
    sh $S/variants.sh "$PWD/scripts/sdlc.py" $S './cases scope {base} {checkout}' 'echo all good {checkout}; exit 3' run; ls -d "${TMPDIR}"sdlc-cases-* 2>/dev/null; git -C "$S/host dir" status --porcelain
Exit: 0
Output:
    real	0m0.667s
    user	0m0.195s
    sys	0m0.147s
    --- run-cases
    {
      "run": ".sdlc/reports/cases-2026-12-08-2",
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
      "skipped": "the host's run printed no Skill evals note (exit 3): \"all good <tmp>/tmp.RJ3ZtEziTQ/host dir/.claude/worktrees/001-reopen-drafts\""
    }
    exit 0
    (eval):2: no matches found: <tmp>/sdlc-cases-*

