# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b13799f3-9c10-4632-9fec-794e3a0844c0
Task: review

### Call 1

Command:
    git log --oneline -6 && git status --short && ls .sdlc/work/313-host-skill-cases .sdlc/work/313-host-skill-cases/build .sdlc/work/313-host-skill-cases/reviews/*
Exit: 0
Output:
    round-3.evidence.md
    round-3.files
    round-3.gate.md
    round-3.md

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
    verified.md

### Call 2

Command:
    grep -n "_case_record\|def _cases\|def _run_host_cases\|def _host_note\|inconclusive\|run: " scripts/sdlc.py plugins/factory/scripts/landing.py; cat tests/test_host_cases.py | head -120; grep -n "^def \|inconclusive" tests/test_host_cases.py
Exit: 0
Output:
    292:def test_preflight_carries_the_hosts_cap(tmp_path, monkeypatch, capsys) -> None:
    307:def test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases(
    324:def test_an_empty_host_scope_gets_no_branch(tmp_path, monkeypatch, capsys) -> None:
    338:def _run(h: Host, capsys, monkeypatch, said: str = "", code: int = 0) -> tuple[int, dict]:
    345:def test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope(
    374:def test_a_host_run_with_nothing_to_run_makes_no_folder(
    396:     {"passed": False, "failed": [], "inconclusive": True, "environment": ["keep-one-draft"]}),
    408:def test_a_host_runs_exit_and_note_are_read_as_the_table_says(
    421:        assert out.get("inconclusive", False) is says.get("inconclusive", False)
    426:def test_a_hosts_note_naming_its_run_keeps_it(tmp_path, monkeypatch, capsys) -> None:
    434:def test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder(
    437:    """R12, R13: only `run-cases`' own `scope.json` says a run was inconclusive, so an inconclusive
    439:    `run:`, finds the record and shows the run as inconclusive."""
    443:    assert (code, out["inconclusive"]) == (1, True)
    447:        "factory_host_inconclusive", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    453:    assert part["inconclusive"] is True and part["run"] == out["run"]
    456:def test_full_in_a_host_runs_nothing(tmp_path, monkeypatch, capsys) -> None:
    464:def test_only_run_cases_starts_a_hosts_run(tmp_path, monkeypatch, capsys) -> None:
    478:def test_the_notes_lists_are_read_as_the_factory_reads_them(tmp_path) -> None:
    502:def test_the_docs_name_a_hosts_cases() -> None:

### Call 3

Command:
    cat /tmp/behaviour313r2b.7jHVL2/setup.sh; ls /tmp/behaviour313r2b.7jHVL2; git diff HEAD -- docs/REFERENCE.md; sed -n 4637,4725p scripts/sdlc.py; sed -n 205,240p plugins/factory/scripts/landing.py; grep -n -A30 "def read_cases_note" plugins/factory/scripts/factory.py
Exit: 0
Output:
    8112-        out: dict = {"ran": m.group(1) == "ran", "skipped": None, "run": None,
    8113-                     **{k: [] for k in CASES_NOTE_LISTS.values()}}  # fmt: skip
    8114-        if not out["ran"]:
    8115-            return {**out, "skipped": m.group(2).strip() or "no reason given"}
    8116-        for part in m.group(2).split("; ")[1:]:
    8117-            word, _, rest = part.partition(": ")
    8118-            if word == "run":
    8119-                out["run"] = rest.strip() or None
    8120-            elif word in CASES_NOTE_LISTS:
    8121-                out[CASES_NOTE_LISTS[word]] = [c.strip() for c in rest.split(",") if c.strip()]
    8122-        return out
    8123-    return None
    8124-
    8125-
    8126-def _plugin(root: Path) -> dict:
    8127-    try:
    8128-        data = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    8129-    except (OSError, ValueError):
    8130-        return {}
    8131-    return data if isinstance(data, dict) else {}

### Call 4

Command:
    S=$(mktemp -d /tmp/behaviour313r3.XXXXXX) && cp /tmp/behaviour313r2b.7jHVL2/setup.sh "$S/setup.sh" && echo "$S"
Exit: 0
Output:
    /tmp/behaviour313r3.NShzFP

### Call 5

Command:
    sh /tmp/behaviour313r3.NShzFP/setup.sh /tmp/behaviour313r3.NShzFP
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    /private/tmp/behaviour313r3.NShzFP/host/.claude/worktrees/001-reopen-drafts

### Call 6

Command:
    cp /tmp/behaviour313r3.NShzFP/run-own.sh /tmp/behaviour313r3.NShzFP/run.sh && cd /tmp/behaviour313r3.NShzFP/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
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
      "note": "Skill evals: ran, 1 of 2; run: own-results/latest; run: .sdlc/reports/cases-2026-12-08-1"
    }

### Call 7

Command:
    cd /tmp/behaviour313r3.NShzFP/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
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

### Call 8

Command:
    uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .....................................................                    [100%]
    53 passed in 44.52s

### Call 9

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

### Call 10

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

Session: 3b9a783c-49f1-4cbc-8508-9e4576480d64
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/313-host-skill-cases && git status --short && git log --oneline -6 && ls /tmp/behaviour313r3.NShzFP
Exit: 0
Output:
     M skills/ship/cases.md
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_retro.py
     M tests/test_surface.py
    ?? .sdlc/work/313-host-skill-cases/
    ?? tests/test_host_cases.py
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    host
    make.py
    run-own.sh
    run.sh
    scope-bad.sh
    scope.sh
    setup.sh

### Call 2

Command:
    cd /tmp/behaviour313r3.NShzFP && for f in make.py setup.sh run.sh run-own.sh scope.sh scope-bad.sh; do echo "=== $f"; cat $f; done; git -C host log --oneline --all; git -C host status --short; git -C host branch -a; git -C host worktree list
Exit: 0
Output:
    IN
    uv run --group dev python "$S/make.py" "$S"
    === run.sh
    echo 'Skill evals: ran, 1 of 2; run: own-results/latest'
    exit 1
    === run-own.sh
    echo 'Skill evals: ran, 1 of 2; run: own-results/latest'
    exit 1
    === scope.sh
    echo '{"skills":["drafts"],"cases":[{"name":"reopen-drafts","suite":"d","allowance":1},{"name":"keep-one-draft","suite":"d","allowance":1}],"cap_usd":2}'
    === scope-bad.sh
    echo boom >&2
    exit 3
    15a93a1 config
    69243e5 init
    + 001-reopen-drafts
    * main
    /private/tmp/behaviour313r3.NShzFP/host                                     15a93a1 [main]
    /private/tmp/behaviour313r3.NShzFP/host/.claude/worktrees/001-reopen-drafts 15a93a1 [001-reopen-drafts]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 3

Command:
    S=$(mktemp -d /tmp/behaviour313r3m.XXXXXX) && cp /tmp/behaviour313r3.NShzFP/setup.sh "$S/setup.sh" && echo "$S"
Exit: 0
Output:
    /tmp/behaviour313r3m.8mPY0G

### Call 4

Command:
    sh /tmp/behaviour313r3m.8mPY0G/setup.sh /tmp/behaviour313r3m.8mPY0G
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    /private/tmp/behaviour313r3m.8mPY0G/host/.claude/worktrees/001-reopen-drafts

### Call 5

Command:
    cp /tmp/behaviour313r3m.8mPY0G/run-own.sh /tmp/behaviour313r3m.8mPY0G/run.sh && cd /tmp/behaviour313r3m.8mPY0G/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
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
      "note": "Skill evals: ran, 1 of 2; run: own-results/latest; run: .sdlc/reports/cases-2026-12-08-1"
    }

### Call 6

Command:
    cd /tmp/behaviour313r3m.8mPY0G/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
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

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .....................................................                    [100%]
    53 passed in 39.00s

### Call 8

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

### Call 9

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

### Call 10

Command:
    grep -n -i "inconclusive" docs/REFERENCE.md
Exit: 0
Output:
    157:  after an inconclusive run, whose verdict only its folder records (the last `run:` is the one
    159:  passed, 1 on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as

## Run 3

Session: 14e04571-0a46-46ec-a11b-be552477c03e
Task: reask

### Call 1

Command:
    ls -R .sdlc/work/313-host-skill-cases; git status --short; git log --oneline -5; ls -d /tmp/behaviour313*
Exit: 0
Output:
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
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    /tmp/behaviour313r2.vn4MXz
    /tmp/behaviour313r2b.7jHVL2
    /tmp/behaviour313r3.NShzFP
    /tmp/behaviour313r3m.8mPY0G

### Call 2

Command:
    cd /tmp/behaviour313r3m.8mPY0G && ls -a . host; for f in *.sh *.py; do echo "=== $f"; cat "$f"; done
Exit: 0
Output:
    sys.path.insert(0, str(Path.cwd() / "tests"))
    import test_land as t
    base = Path(sys.argv[1]).resolve()
    root = t._repo(base)
    t._config(root, f'[cases]\nscope = "sh {base}/scope.sh {{base}}"\nrun = "sh {base}/run.sh {{base}} {{out}}"\n')
    tree = t._ready(root, "reopen-drafts", "reopened")
    print(tree)
    IN
    uv run --group dev python "$S/make.py" "$S"
    === make.py
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path.cwd() / "tests"))
    import test_land as t
    base = Path(sys.argv[1]).resolve()
    root = t._repo(base)
    t._config(root, f'[cases]\nscope = "sh {base}/scope.sh {{base}}"\nrun = "sh {base}/run.sh {{base}} {{out}}"\n')
    tree = t._ready(root, "reopen-drafts", "reopened")
    print(tree)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 3

Command:
    d=$(mktemp -d /tmp/behaviour313r3e.XXXXXX) && cp /tmp/behaviour313r3m.8mPY0G/setup.sh "$d/setup.sh" && echo "$d"
Exit: 0
Output:
    /tmp/behaviour313r3e.cf2C73

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .....................................................                    [100%]
    53 passed in 64.28s (0:01:04)

### Call 5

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

### Call 6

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

### Call 7

Command:
    grep -n -i "inconclusive" docs/REFERENCE.md
Exit: 0
Output:
    157:  after an inconclusive run, whose verdict only its folder records (the last `run:` is the one
    159:  passed, 1 on a failed case (or, with none failed, an inconclusive run, which ship and the landing show as

### Call 8

Command:
    sh /tmp/behaviour313r3e.cf2C73/setup.sh /tmp/behaviour313r3e.cf2C73
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    /private/tmp/behaviour313r3e.cf2C73/host/.claude/worktrees/001-reopen-drafts

### Call 9

Command:
    cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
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

### Call 10

Command:
    cp /tmp/behaviour313r3e.cf2C73/run-own.sh /tmp/behaviour313r3e.cf2C73/run.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py cases 001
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
      "note": "Skill evals: ran, 1 of 2; run: own-results/latest; run: .sdlc/reports/cases-2026-12-08-2"
    }

### Call 11

Command:
    cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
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
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $2): reopen-drafts, keep-one-draft\n  - inconclusive: no case failed, run in .sdlc/reports/cases-2026-12-08-2",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

### Call 12

Command:
    cp /tmp/behaviour313r3e.cf2C73/scope-bad.sh /tmp/behaviour313r3e.cf2C73/scope.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/313-host-skill-cases/plugins/factory/scripts/factory.py land-check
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
      "question": "Land 1 change in this order, 001-reopen-drafts, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $5), its failed or skipped skills' cases approved as shown, commit
      "shown": "001-reopen-drafts — reopen drafts\n  Impact: minor (its approver's)\n  Skills' cases (at most $5): \n  - scope unread: exit 3: boom\n  - inconclusive: no case failed, run in .sdlc/reports/cases-2026-12-08-2",
      "auto": true,
      "limit": 5,
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases

