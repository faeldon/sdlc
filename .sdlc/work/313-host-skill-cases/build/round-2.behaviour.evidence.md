# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 60da71e8-19af-467f-b6f5-e69cffbd5d79
Task: review

### Call 1

Command:
    ls .sdlc/work/313-host-skill-cases .sdlc/work/313-host-skill-cases/build .sdlc/work/313-host-skill-cases/reviews/* && git log --oneline | head -5 && git status --short | head -30
Exit: 0
Output:
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M skills/ship/cases.md
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_retro.py
     M tests/test_surface.py
    ?? .sdlc/work/313-host-skill-cases/
    ?? tests/test_host_cases.py

### Call 2

Command:
    git diff plugins/factory/scripts/landing.py plugins/factory/skills/land/SKILL.md skills/ship/SKILL.md docs/REFERENCE.md
Exit: 0
Output:
    +- for a change with skills' cases in scope, or a host's scope `unread`, whose `cases` still
    +  isn't `noted` (Step 1 runs them;
       this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the
       `Skill evals:` line ship reads (a skipped run says why, and is no stop):
       `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`
    diff --git a/skills/ship/SKILL.md b/skills/ship/SKILL.md
    index ffbf6722..939e3fde 100644
    --- a/skills/ship/SKILL.md
    +++ b/skills/ship/SKILL.md
    @@ -107,8 +107,8 @@ Keep its output in view; the steps below read its parts by name, and run none of
       deepens the review, nothing else. The script reads `[review]` from the base branch's checkout,
       so a change can't lighten its own review by editing it.
     - **`context`**: the docs the context pass weighs in Step 3.
    -- **`cases`**: in this plugin's own repo, the skills' cases this diff calls for (`scope`), which
    -  Step 1 runs; `available: false` everywhere else, and then nothing below mentions them.
    +- **`cases`**: the cases this diff calls for (`scope`, or a host's `unread`), from `evals/` or a
    +  host's `[cases]`, run when `branches` names `cases.md`; `available: false` when there's neither.
     - **`branches`**: the files beside this skill this change calls for: `factory.md` (a change built
       by agents, with a `decision.md`), `assumed.md` (an open line in `decisions`), `undone.md`,
       `closes.md`, `recover.md`, `fresh.md`, then `security.md`, `behaviour.md`, `ui.md` and `docs.md`

### Call 3

Command:
    grep -n "half_set\|half set" -A30 tests/test_host_cases.py | head -60; sed -n 1,110p tests/test_host_cases.py; grep -n "inconclusive\|unread_scope_is_shown" -B3 -A25 tests/test_land.py | head -90; grep -n "def _run_host_cases" -A90 scripts/sdlc.py
Exit: 0
Output:
    4708-
    4709-def cmd_run_cases(root: Path, ident: str | None, keep: bool = False) -> int:
    4710-    """Run the skills' cases through `claude plugin eval`, a change's scope or the full suite, into
    4711-    a fresh folder under `.sdlc/reports/`, and print each case's verdict, the scores beside the
    4712-    last run's, and findings.md's `note`. In a change's scope a failed case reruns alone, once,
    4713-    under what's left of the cap (`case_verdicts()`); a run the sandbox spoiled is `environment`,
    4714-    never rerun or counted. A failed run's trace is kept in the run; each run's workspace is
    4715-    removed unless `keep`. Never pre-approved: every run is a paid model call. A missing
    4716-    `claude`, an unavailable eval or a first run the cost ceiling stopped is `skipped` with why,
    4717-    and exits 0; a case fails the run (exit 1) only when its verdict is `failed`."""
    4718-    path = _one_change(root, ident) if ident else None
    4719-    if ident and path is None:
    4720-        return 1
    4721-    report = _cases_report(root, path)
    4722-    if not report["available"]:
    4723-        print(json.dumps({"skipped": "this repo has no skill cases"}, indent=2))
    4724-        return 0
    4725-    if report.get("source") == "host":
    4726-        return _run_host_cases(root, path, report)
    4727-    scope = "change" if path is not None else "full"

### Call 4

Command:
    grep -n "^def _ready\b\|^def _repo\b\|^def _folder\b\|^def _run\b\|^def _entry\b\|^def _change\b\|^def _decided\|^def _built" -A45 tests/test_land.py | head -170; sed -n 1,80p tests/test_land.py; grep -n "def cases_note_lists" -B12 -A30 scripts/sdlc.py; grep -n "def cmd_cases" -A50 plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py; grep -n '@command("land-check\|def cmd_land_check' -A5 plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py-8578-    _note_line(folder, CASES_RE, note)
    plugins/factory/scripts/factory.py-8579-    return emit({**out, "note": note}, 1 if code else 0)
    plugins/factory/scripts/factory.py-8580-
    plugins/factory/scripts/factory.py-8581-
    plugins/factory/scripts/factory.py-8582-@command(
    plugins/factory/scripts/factory.py-8583-    "cases",
    plugins/factory/scripts/factory.py-8584-    "run a change's skills' cases through sdlc.py run-cases; paid, never allowed",
    plugins/factory/scripts/factory.py-8585-    arg("id"),
    plugins/factory/scripts/factory.py-8586-    arg("--skip", metavar="WHY", help="the person declined the paid run: write why, run nothing"),
    plugins/factory/scripts/factory.py-8587-)
    plugins/factory/scripts/factory.py-8588-def cli_cases(root: Path, args) -> int:
    plugins/factory/scripts/factory.py-8589-    return cmd_cases(root, args.id, args.skip)
    plugins/factory/scripts/factory.py-8590-
    plugins/factory/scripts/factory.py-8591-
    plugins/factory/scripts/landing.py:1021:def cmd_land_check(root: Path, idents: list[str]) -> int:
    plugins/factory/scripts/landing.py-1022-    """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
    plugins/factory/scripts/landing.py-1023-    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    plugins/factory/scripts/landing.py-1024-    whether it calls for the base branch's build (`build`, `build_due()`) and why any is left
    plugins/factory/scripts/landing.py-1025-    out, the question to ask (`land_question()`), the text the dialog shows beside it
    plugins/factory/scripts/landing.py-1026-    (`land_shown()`), and `clear`: true when no change in it has a signal, so

### Call 5

Command:
    S=$(mktemp -d /tmp/behaviour313r2.XXXXXX); echo $S
    cat > $S/scope.sh <<'EOF'
    echo '{"skills":["drafts"],"cases":[{"name":"reopen-drafts","suite":"d","allowance":1},{"name":"keep-one-draft","suite":"d","allowance":1}],"cap_usd":2}'
    EOF
    cat > $S/run.sh <<'EOF'
    echo 'Skill evals: ran, 1 of 2'
    exit 1
    EOF
    cat > $S/make.py <<'EOF'
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path.cwd() / "tests"))
    import test_land as t
    base = Path(sys.argv[1]).resolve()
    root = t._repo(base)
    t._config(root, f'[cases]\nscope = "sh {base}/scope.sh {{base}}"\nrun = "sh {base}/run.sh {{base}} {{out}}"\n')
    tree = t._ready(root, "reopen-drafts", "reopened")
    print(tree)
    EOF
    uv run --group dev python $S/make.py $S
Exit: 0
Output:
    /tmp/behaviour313r2.vn4MXz
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    /private/tmp/behaviour313r2.vn4MXz/host/.claude/worktrees/001-reopen-drafts

### Call 6

Command:
    W=<unused>; cd /tmp/behaviour313r2.vn4MXz/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
Exit: 1
Output:
    (eval):1: parse error near `;'

### Call 7

Command:
    cd /tmp/behaviour313r2.vn4MXz/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
Exit: 0
Output:
          },
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $2), committed, stacked in this order on main, not gated, since ma
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $2): reopen-drafts, keep-one-draft",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 8

Command:
    cd /tmp/behaviour313r2.vn4MXz/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
Exit: 1
Output:
    {
      "run": ".sdlc/reports/cases-2026-12-08-1",
      "scope": "change",
      "change": "001-reopen-drafts",
      "cases": [
        "reopen-drafts",
        "keep-one-draft"
      ],
      "source": "host",
      "skills": [
        "drafts"
      ],
      "cap_usd": 2,
      "failed": [],
      "environment": [],
      "passed_on_rerun": [],
      "passed": false,
      "inconclusive": true,
      "note": "Skill evals: ran, 1 of 2; run: .sdlc/reports/cases-2026-12-08-1"
    }

### Call 9

Command:
    cd /tmp/behaviour313r2.vn4MXz/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
Exit: 0
Output:
          },
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $2), its failed or skipped skills' cases approved as shown, commit
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $2): reopen-drafts, keep-one-draft\n  - inconclusive: no case failed, run in .sdlc/reports/cases-2026-12-08-1",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 10

Command:
    S=/tmp/behaviour313r2.vn4MXz; printf "echo 'Skill evals: ran, 1 of 2; run: own-results/latest'\nexit 1\n" > $S/run.sh && cd $S/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001; uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
Exit: 0
Output:
          },
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $2), committed, stacked in this order on main, not gated, since ma
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $2): reopen-drafts, keep-one-draft",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 11

Command:
    S=/tmp/behaviour313r2.vn4MXz; printf "echo boom >&2\nexit 3\n" > $S/scope.sh && cd $S/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
Exit: 0
Output:
          },
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $5), committed, stacked in this order on main, not gated, since ma
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $5): \n  - scope unread: exit 3: boom",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .................................................                        [100%]
    49 passed in 36.23s

### Call 13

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

### Call 14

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

## Run 2

Session: 0a88f6ff-6879-464f-9be1-f01143887016
Task: mend

### Call 1

Command:
    ls .sdlc/work/313-host-skill-cases .sdlc/work/313-host-skill-cases/build .sdlc/work/313-host-skill-cases/reviews .sdlc/work/313-host-skill-cases/reviews/*
Exit: 0
Output:
    round-2.md

    .sdlc/work/313-host-skill-cases/reviews:
    round-1
    round-2

    .sdlc/work/313-host-skill-cases/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

    .sdlc/work/313-host-skill-cases/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md

### Call 2

Command:
    git log --oneline -8; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    bddbcc16 Close 307-retro-figure-gaps
    9f147511 The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M skills/ship/cases.md
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_retro.py
     M tests/test_surface.py
    ?? .sdlc/work/313-host-skill-cases/
    ?? tests/test_host_cases.py

### Call 3

Command:
    S=$(mktemp -d /tmp/behaviour313r2b.XXXXXX); echo $S
    cat > $S/setup.sh <<'EOF'
    # usage: sh setup.sh <scratch dir>, from the change's worktree
    S="$1"
    cat > "$S/scope.sh" <<'IN'
    echo '{"skills":["drafts"],"cases":[{"name":"reopen-drafts","suite":"d","allowance":1},{"name":"keep-one-draft","suite":"d","allowance":1}],"cap_usd":2}'
    IN
    cat > "$S/run.sh" <<'IN'
    echo 'Skill evals: ran, 1 of 2'
    exit 1
    IN
    cat > "$S/run-own.sh" <<'IN'
    echo 'Skill evals: ran, 1 of 2; run: own-results/latest'
    exit 1
    IN
    cat > "$S/scope-bad.sh" <<'IN'
    echo boom >&2
    exit 3
    IN
    cat > "$S/make.py" <<'IN'
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path.cwd() / "tests"))
    import test_land as t
    base = Path(sys.argv[1]).resolve()
    root = t._repo(base)
    t._config(root, f'[cases]\nscope = "sh {base}/scope.sh {{base}}"\nrun = "sh {base}/run.sh {{base}} {{out}}"\n')
    tree = t._ready(root, "reopen-drafts", "reopened")
    print(tree)
    IN
    uv run --group dev python "$S/make.py" "$S"
    EOF
Exit: 0
Output:
    /tmp/behaviour313r2b.7jHVL2

### Call 4

Command:
    sh /tmp/behaviour313r2b.7jHVL2/setup.sh /tmp/behaviour313r2b.7jHVL2
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    /private/tmp/behaviour313r2b.7jHVL2/host/.claude/worktrees/001-reopen-drafts

### Call 5

Command:
    cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
Exit: 0
Output:
          },
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $2), committed, stacked in this order on main, not gated, since ma
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $2): reopen-drafts, keep-one-draft",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 6

Command:
    cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
Exit: 1
Output:
    {
      "run": ".sdlc/reports/cases-2026-12-08-1",
      "scope": "change",
      "change": "001-reopen-drafts",
      "cases": [
        "reopen-drafts",
        "keep-one-draft"
      ],
      "source": "host",
      "skills": [
        "drafts"
      ],
      "cap_usd": 2,
      "failed": [],
      "environment": [],
      "passed_on_rerun": [],
      "passed": false,
      "inconclusive": true,
      "note": "Skill evals: ran, 1 of 2; run: .sdlc/reports/cases-2026-12-08-1"
    }

### Call 7

Command:
    cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check && echo checked
Exit: 0
Output:
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $2), its failed or skipped skills' cases approved as shown, commit
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $2): reopen-drafts, keep-one-draft\n  - inconclusive: no case failed, run in .sdlc/reports/cases-2026-12-08-1",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    checked
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 8

Command:
    cp /tmp/behaviour313r2b.7jHVL2/run-own.sh /tmp/behaviour313r2b.7jHVL2/run.sh && cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
Exit: 1
Output:
    {
      "run": ".sdlc/reports/cases-2026-12-08-2",
      "scope": "change",
      "change": "001-reopen-drafts",
      "cases": [
        "reopen-drafts",
        "keep-one-draft"
      ],
      "source": "host",
      "skills": [
        "drafts"
      ],
      "cap_usd": 2,
      "failed": [],
      "environment": [],
      "passed_on_rerun": [],
      "passed": false,
      "inconclusive": true,
      "note": "Skill evals: ran, 1 of 2; run: own-results/latest"
    }

### Call 9

Command:
    cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check && echo own-run-checked
Exit: 0
Output:
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $2), committed, stacked in this order on main, not gated, since ma
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $2): reopen-drafts, keep-one-draft",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    own-run-checked
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 10

Command:
    cp /tmp/behaviour313r2b.7jHVL2/scope-bad.sh /tmp/behaviour313r2b.7jHVL2/scope.sh && cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check && echo unread-checked
Exit: 0
Output:
          "undone": [],
          "assumed": [],
          "settled": [],
          "recover": [],
          "nits": [],
          "escalations": [],
          "build": false
        }
      ],
      "excluded": [],
      "over_limit": [],
      "clear": false,
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $5), committed, stacked in this order on main, not gated, since ma
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $5): \n  - scope unread: exit 3: boom",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    unread-checked
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .................................................                        [100%]
    49 passed in 27.24s

### Call 12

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

### Call 13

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

### Call 14

Command:
    grep -n "_case_record\|def _case_failures\|def _cases_part" -A12 plugins/factory/scripts/landing.py; grep -n "run: \|inconclusive" scripts/sdlc.py docs/REFERENCE.md
Exit: 0
Output:
    scripts/sdlc.py:4458:        return unread(f"didn't run: {e}")
    scripts/sdlc.py:4552:def cmd_cases_compare(root: Path, run: str) -> int:
    scripts/sdlc.py:4600:    target: Path, run: Path, scope: str, tags: list[str], case: str | None = None,
    scripts/sdlc.py:4603:    """The `claude plugin eval` call for a run: the target first, as the CLI wants it, then, for a
    scripts/sdlc.py:4628:        return None, f"claude didn't run: {e}"
    scripts/sdlc.py:4642:    stricter, never a pass: 1 is failed, or `inconclusive` with no case failed; 2 is a reused
    scripts/sdlc.py:4681:        code, lines = None, [f"didn't run: {e}"]
    scripts/sdlc.py:4699:    inconclusive = code == 1 and not lists["failed"]
    scripts/sdlc.py:4702:        **({"inconclusive": True} if inconclusive else {}),
    scripts/sdlc.py:4703:        "note": line if note["run"] else f"{line}; run: {rel}",
    scripts/sdlc.py:7466:    """Where a release step may run: the main checkout, on the base branch, with nothing
    scripts/sdlc.py:7666:            err = f"release.after_bump didn't run: {e}"
    scripts/sdlc.py:7699:            err = f"release.prepare didn't run: {e}"
    scripts/sdlc.py:7947:            return f"release.publish didn't run: {e}"
    scripts/sdlc.py:7964:        # What the remote already has, so the skill asks about what would run: everything, main
    scripts/sdlc.py:9516:        return {name: no("a factory run: its own reviewers ran") for name in PASS_NAMES}
    docs/REFERENCE.md:93:scope = "./cases scope {base}"              # optional, with run: offline and free, the cases a change's diff calls for, as JSON
    docs/REFERENCE.md:155:  `passed on rerun: d` that has a case (an empty list is left out, never `none`), joined by `; `.
    docs/REFERENCE.md:156:  `run-cases` adds `; run: <its folder>` unless the note has a `run:` of its own. A
    docs/REFERENCE.md:158:  on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as

### Call 15

Command:
    git diff -U1 -- plugins/factory/skills/land/SKILL.md skills/ship/SKILL.md; grep -n -B3 -A8 "{out}" docs/REFERENCE.md; grep -n -A30 "def test.*half_set" tests/test_host_cases.py; grep -n -A12 "def test_an_inconclusive_host_run" tests/test_land.py
Exit: 0
Output:
    229-        "available": True, "source": "host", "skills": ["drafts"],
    230-        "scope": ["reopen-drafts", "keep-one-draft"],
    231-        "cases": {"reopen-drafts": {"suite": "drafts", "allowance": 1},
    232-                  "keep-one-draft": {"suite": "drafts", "allowance": 2}},
    233-        "cap_usd": 2,
    234-    }  # fmt: skip
    235-    assert sdlc.has_cases(h.root) is True
    5102:def test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown(tmp_path: Path) -> None:
    5103-    """313: a host's run that exited 1 with no case failed is `inconclusive` in its `scope.json`;
    5104-    the note alone (`ran, 1 of 2`) reads as a pass, so the landing reads the record: the change's
    5105-    cases show it with the run, its signals name it, and the question approves it as shown."""
    5106-    root = tmp_path / "host"
    5107-    root.mkdir()
    5108-    _git(root, "init", "-q", "-b", "main")
    5109-    rel = ".sdlc/reports/cases-2026-12-08-1"
    5110-    (root / rel).mkdir(parents=True)
    5111-    record = {"scope": "change", "source": "host", "cases": ["a", "b"], "inconclusive": True}
    5112-    (root / rel / "scope.json").write_text(json.dumps(record), encoding="utf-8")
    5113-    folder = root / ".sdlc" / "work" / "001-a"
    5114-    folder.mkdir(parents=True)

