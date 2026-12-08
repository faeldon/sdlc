# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 88324bde-3b85-4939-a884-43bea201a98b
Task: review

### Call 1

Command:
    ls .sdlc/work/313-host-skill-cases .sdlc/work/313-host-skill-cases/build && git status --short && git log --oneline -5 && git diff --stat main
Exit: 0
Output:
    ?? tests/test_host_cases.py
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
     .sdlc/setup.json                   |   2 +
     .sdlc/work/inbox.md                |  39 +++---
     AGENTS.md                          |  16 ++-
     docs/REFERENCE.md                  |  42 +++++-
     plugins/factory/README.md          |   6 +-
     plugins/factory/scripts/landing.py |  57 +++++---
     scripts/retro.py                   |  18 +--
     scripts/sdlc.py                    | 257 ++++++++++++++++++++++++++++++++++---
     skills/ship/cases.md               |  38 +++---
     tests/test_config_resolution.py    |  30 +++++
     tests/test_land.py                 |  65 ++++++++++
     tests/test_retro.py                |   1 +
     tests/test_surface.py              |  18 +++
     13 files changed, 504 insertions(+), 85 deletions(-)

### Call 2

Command:
    git diff HEAD -- scripts/sdlc.py plugins/factory/scripts/landing.py skills/ship/cases.md scripts/retro.py .sdlc/setup.json
Exit: 0
Output:
         nits = [
             {**n, "shown": f"[nit] {n['title']} ({n['theme']}, {n['cost']}, {n['value']}; "
    @@ -561,7 +560,8 @@ def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | No
             "checks": [{"name": c["name"], "command": c["command"], "passed": passed}
                        for c in checks],
             "person": factory.person_steps(folder),
    -        "cases": _cases_part(root or folder.parents[2], folder, scope) if scope else {},
    +        "cases": _cases_part(root or folder.parents[2], folder, pre["cases"])
    +        if _cases_due(pre) else {},
             "undone": undone,
             "assumed": [{"id": d["id"], "text": d["text"],
                          "default": d["options"][0]["option"] if d["options"] else None,
    @@ -575,19 +575,37 @@ def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | No
         }  # fmt: skip


    -def _cases_part(root: Path, folder: Path, scope: list[str]) -> dict:
    -    """A change's skills' cases as the landing shows them: the `scope` and `cap_usd`, whether its
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "def cmd_cases" -A90 plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py; grep -n "CASES_RE\b\|def read_cases_note\|\"cases\"\|'cases'\|run-cases" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1697:        if "cases" in ready_["before"]:
    plugins/factory/scripts/factory.py:228:    "cases", "land-fix", "ready", "escapes", "report-dir", "score", "slice", "answer", "autopilot",
    plugins/factory/scripts/factory.py:6388:    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "fix", "gate", "recheck",
    plugins/factory/scripts/factory.py:8091:# cases: copies of `sdlc.py`'s `FRESH_RE`, `CASES_RE` and `CASE_CAP["change"]`, pinned by a test.
    plugins/factory/scripts/factory.py:8093:CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    plugins/factory/scripts/factory.py:8101:def read_cases_note(folder: Path) -> dict | None:
    plugins/factory/scripts/factory.py:8109:        m = CASES_RE.match(line.strip())
    plugins/factory/scripts/factory.py:8542:    """Run the skills' cases change `ident`'s diff calls for through `sdlc.py run-cases`, under its
    plugins/factory/scripts/factory.py:8543:    own cost cap, and write what ship reads into `findings.md`'s note: run-cases' own `note`, as
    plugins/factory/scripts/factory.py:8560:            _record_land(root, folder, "cases")
    plugins/factory/scripts/factory.py:8562:        _note_line(folder, CASES_RE, note)
    plugins/factory/scripts/factory.py:8565:        _record_land(root, folder, "cases")
    plugins/factory/scripts/factory.py:8566:    code, found, said = _sdlc(["run-cases", folder.name], root)
    plugins/factory/scripts/factory.py:8568:        why = f"sdlc.py run-cases: {said.strip()[-500:]}"
    plugins/factory/scripts/factory.py:8573:    elif isinstance(found.get("note"), str) and CASES_RE.match(found["note"]):
    plugins/factory/scripts/factory.py:8576:        why = "sdlc.py run-cases printed no note to write"
    plugins/factory/scripts/factory.py:8578:    _note_line(folder, CASES_RE, note)
    plugins/factory/scripts/factory.py:8583:    "cases",
    plugins/factory/scripts/factory.py:8584:    "run a change's skills' cases through sdlc.py run-cases; paid, never allowed",
    plugins/factory/scripts/autopilot.py:1291:        if any(k == "cases" for k, _ in pairs):

### Call 4

Command:
    ls tests/test_host_cases.py && grep -n "^def test_\|^@pytest" tests/test_host_cases.py; ls .sdlc/work/313-host-skill-cases/runs; grep -n "def _sh\b" -A8 scripts/sdlc.py; grep -n "CASES_RE = " -A3 scripts/sdlc.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    spec-questions.md
    spec-writer.sessions
    step.md
    821:def _sh(command: str) -> list[str]:
    822-    """The argv that runs a host's command, or a check's, through `sh -c` on every platform:
    823-    `/bin/sh`, as `shell=True` uses, and on Windows the `sh` on PATH, Git for Windows', never
    824-    `cmd.exe`, so one config means one thing everywhere. Raises OSError when Windows has none.
    825-    `trackers/command.py` keeps a copy, pinned to this one by a test."""
    826-    if os.name != "nt":
    827-        return ["/bin/sh", "-c", command]
    828-    found = shutil.which("sh")
    829-    if found is None:
    plugins/factory/scripts/factory.py:8093:CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    plugins/factory/scripts/factory.py-8094-CASE_CAP_USD = 5
    plugins/factory/scripts/factory.py-8095-CONFIRMED = "the assumed default, confirmed when landing"
    plugins/factory/scripts/factory.py-8096-# The lists `sdlc.py`'s `cases_note()` puts after `ran, <passed> of <cases>`, each `<word>: …`.
    scripts/sdlc.py:1326:CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    scripts/sdlc.py-1327-# And, for each of ship's passes that applies (`_passes_report()`), whether it ran: `ui` is said
    scripts/sdlc.py-1328-# as two lines, the UI and the UX review.
    scripts/sdlc.py-1329-SECURITY_RE = re.compile(r"^>?\s*Security review:\s*(ran|skipped)\b,?\s*(.*)$")

### Call 5

Command:
    mktemp -d /tmp/behaviour313.XXXXXX; uv run --quiet --script scripts/sdlc.py new --help
Exit: 0
Output:
    /tmp/behaviour313.5fDZgZ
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

### Call 6

Command:
    cat > /tmp/behaviour313.5fDZgZ/setup.sh <<'EOF'
    set -e
    H=/tmp/behaviour313.5fDZgZ/host
    mkdir -p $H/.sdlc $H/tools $H/skills/reopen-drafts
    cd $H
    git init -q -b main
    cat > .sdlc/config.toml <<'T'
    [archive]
    target = "none"

    [cases]
    scope = "sh tools/fake-cases.sh scope {base}"
    run = "sh tools/fake-cases.sh run {base} {out}"
    T
    cat > tools/fake-cases.sh <<'T'
    echo "$1 $2 pwd=$(pwd)" >> /tmp/behaviour313.5fDZgZ/calls.log
    if [ "$1" = scope ]; then
      echo '{"skills":["reopen-drafts"],"cases":[{"name":"reopen-drafts","suite":"s","allowance":1}],"cap_usd":2}'
    else
      ls "$3" >> /tmp/behaviour313.5fDZgZ/calls.log
      echo "working"
      echo "Skill evals: ran, 0 of 1; failed: reopen-drafts"
      exit 1
    fi
    T
    echo one > skills/reopen-drafts/SKILL.md
    git add -A
    git commit -qm init
    EOF
    sh /tmp/behaviour313.5fDZgZ/setup.sh && cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py new reopen-drafts --worktree
Exit: 0
Output:
      created  worktree /private/tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts  (branch 001-reopen-drafts, from main, main checkout /private/tmp/behaviour313.5fDZgZ/host)
      created  /private/tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)

    ■ 001-reopen-drafts — tier 1, stage: plan
        next: fill in /private/tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome → Approach)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 7

Command:
    cd /tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts && echo two >> skills/reopen-drafts/SKILL.md && git add -A && git commit -qm edit && git status --short
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 8

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py config
Exit: 0
Output:
        },
        "findings.md": {
          "path": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/templates/findings.md",
          "source": "plugin"
        },
        "retro.md": {
          "path": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/templates/retro.md",
          "source": "plugin"
        },
        "changelog.md": {
          "path": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/templates/changelog.md",
          "source": "plugin"
        }
      },
      "warnings": [
        "docs.process: .sdlc/SDLC.md doesn't exist",
        "docs.policy: CLAUDE.md doesn't exist"
      ]
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 9

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py cases 001
Exit: 0
Output:
    {
      "available": true,
      "source": "host",
      "skills": [
        "reopen-drafts"
      ],
      "scope": [
        "reopen-drafts"
      ],
      "cases": {
        "reopen-drafts": {
          "suite": "s",
          "allowance": 1
        }
      },
      "cap_usd": 2
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 10

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py preflight 001
Exit: 0
Output:
          "why": null
        }
      },
      "branches": [
        "docs.md",
        "cases.md"
      ],
      "untracked": [],
      "ci": {
        "state": "unknown",
        "branch": "main",
        "sha": null,
        "runs": [],
        "failed": [],
        "url": null,
        "why": "no origin/main tracking ref"
      },
      "problems": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 11

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py run-cases 001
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
        "reopen-drafts"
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

### Call 12

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py run-cases
Exit: 2
Output:
    usage: sdlc.py run-cases [-h] [--full] [--keep] [id]
    sdlc.py run-cases: error: one of the arguments id --full is required

### Call 13

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py cases
Exit: 0
Output:
    {
      "available": true,
      "source": "host"
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 14

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py ship 001
Exit: 1
Output:
    ⚠  001-reopen-drafts touches a skill with cases, and its findings.md doesn't say whether they ran: add `Skill evals: ran, <score>`, or `Skill evals: skipped, <why>`, to its note and re-run. Not stamping.

### Call 15

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
Exit: 1
Output:
    {
      "run": ".sdlc/reports/cases-2026-12-08-2",
      "scope": "change",
      "change": "001-reopen-drafts",
      "cases": [
        "reopen-drafts"
      ],
      "source": "host",
      "skills": [
        "reopen-drafts"
      ],
      "cap_usd": 2,
      "failed": [
        "reopen-drafts"
      ],
      "environment": [],
      "passed_on_rerun": [],
      "passed": false,
      "note": "Skill evals: ran, 0 of 1; failed: reopen-drafts; run: .sdlc/reports/cases-2026-12-08-2"
    }

### Call 16

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py run-cases --full
Exit: 0
Output:
    {
      "skipped": "a host's [cases] runs a change's scope only"
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 17

Command:
    cd /tmp/behaviour313.5fDZgZ/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py status
Exit: 0
Output:
    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 1
        001  T1 plan       0d  reopen-drafts                findings intent~  · touched 0m ago
                                  001 — reopen drafts
        ~ = scaffolded from the template, not written yet

    ■ Landing: 0

    ■ Setup: no record of the plugin version that set this repo up (now 1.13.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 18

Command:
    cat /tmp/behaviour313.5fDZgZ/calls.log /tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/findings.md; git -C /tmp/behaviour313.5fDZgZ/host status --short
Exit: 0
Output:
    > What a change's review found, one `## ` section a finding, committed with the change.
    > `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
    > write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
    > fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
    > own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
    > one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
    > never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
    > heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
    > ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
    > words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
    > or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
    > `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
    > line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
    > their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
    > ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
    > `## Evidence` section: each command on a `$ ` line, then the tail of its output.

    Skill evals: ran, 0 of 1; failed: reopen-drafts; run: .sdlc/reports/cases-2026-12-08-2
    ?? .claude/

### Call 19

Command:
    uv run --quiet --script scripts/sdlc.py cases 313
Exit: 0
Output:
            {
              "case": "ship-behaviour",
              "score": 0.7407407407407406,
              "result": "failed"
            },
            {
              "case": "ship-open-finding",
              "score": 1.0,
              "result": "passed"
            },
            {
              "case": "spec",
              "score": 1.0,
              "result": "passed"
            }
          ]
        }
      ],
      "claude": "2.1.332"
    }

### Call 20

Command:
    uv run --quiet --script scripts/sdlc.py config
Exit: 0
Output:
        },
        "checks.md": {
          "path": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/templates/checks.md",
          "source": "plugin"
        },
        "findings.md": {
          "path": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/templates/findings.md",
          "source": "plugin"
        },
        "retro.md": {
          "path": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/templates/retro.md",
          "source": "plugin"
        },
        "changelog.md": {
          "path": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/templates/changelog.md",
          "source": "plugin"
        }
      },
      "warnings": []
    }

### Call 21

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/313-host-skill-cases/guide/review.md"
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

### Call 22

Command:
    uv run --group dev pytest -q -n auto tests/test_host_cases.py tests/test_config_resolution.py tests/test_surface.py tests/test_land.py tests/test_evals.py tests/test_findings.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 18%]
    ........................................................................ [ 37%]
    ........................................................................ [ 55%]
    ........................................................................ [ 74%]
    ........................................................................ [ 92%]
    ............................                                             [100%]
    388 passed in 128.21s (0:02:08)

### Call 23

Command:
    cd /tmp/behaviour313.5fDZgZ/host/.claude/worktrees/001-reopen-drafts && printf 'echo boom >&2\nexit 3\n' > tools/fake-cases.sh && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/scripts/sdlc.py run-cases 001
Exit: 0
Output:
    {
      "skipped": "the host's scope failed: exit 3: boom"
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 24

Command:
    rm -rf /tmp/behaviour313.5fDZgZ && git status --short
Exit: 0
Output:
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/ship/cases.md
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_retro.py
     M tests/test_surface.py
    ?? .sdlc/work/313-host-skill-cases/
    ?? tests/test_host_cases.py

