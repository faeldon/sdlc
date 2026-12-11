# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0e98b6ad-79be-44b5-83ca-69967aa0754b
Task: review

### Call 1

Command:
    ls -R .sdlc/work/335-change-folder-paths-ignored && git status --short && git log --oneline -8
Exit: 0
Output:
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M skills/setup/drafts.md
     M skills/status/SKILL.md
     M tests/test_adoption.py
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_sdlc.py
     M tests/test_skills.py
    ?? .sdlc/work/335-change-folder-paths-ignored/
    ?? tests/test_folder_ignores.py
    0646c0dc File 2026-12-11-4
    fe3548bb Release 1.14.1
    d6a9a742 Close 333-git-hooks-without-plugin-env
    15121a8f A host's git hooks run in the person's environment, not the plugin's own
    77c8a0fd Close 332-host-commands-without-plugin-env
    6de548d6 A host's commands run in the person's environment, not the plugin's own
    82e18623 File 2026-12-11-1
    53731549 Release 1.14.0

### Call 2

Command:
    git diff -- scripts docs skills && cat tests/test_folder_ignores.py
Exit: 0
Output:
        assert sdlc.cmd_ship(tree, "001") == 1
        err = capsys.readouterr().err
        assert "fatal: bad excludes file" in err and "Not stamping." in err, err
        assert "stage: plan" in (folder / "intent.md").read_text(encoding="utf-8")
        # The reports say nothing on None, as they do for `work_ignored()`.
        assert not [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "ignored"]


    # R13.


    def test_a_clean_repo_sees_nothing_new(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path)
        assert sdlc.analyze(root)["problems"] == []
        assert _config(root, capsys)["work"]["ignores"] == []
        tree, _ = _opened(root)
        assert sdlc.cmd_ship(tree, "001") == 0
        said = capsys.readouterr()
        assert FIX not in said.out + said.err and "check-ignore" not in said.out + said.err
        assert not [p for p in sdlc.analyze(tree)["problems"] if p["kind"] == "ignored"]

### Call 3

Command:
    mktemp -d /tmp/beh335.XXXXXX
Exit: 0
Output:
    /tmp/beh335.2iwcnQ

### Call 4

Command:
    git init -q -b main /tmp/beh335.2iwcnQ/repo && printf 'runs/\n.claude/worktrees/\n' > /tmp/beh335.2iwcnQ/repo/.gitignore && git -C /tmp/beh335.2iwcnQ/repo add -A && git -C /tmp/beh335.2iwcnQ/repo -c user.name=t -c user.email=t@t commit -qm init
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new thing --tier 1
Exit: 1
Output:
    (eval):1: no such file or directory: path-to-clone

### Call 6

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py new thing --tier 1
Exit: 1
Output:
    ⚠  .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file

### Call 7

Command:
    git -C /tmp/beh335.2iwcnQ/repo branch --all
Exit: 0
Output:
    * main

### Call 8

Command:
    ls -a /tmp/beh335.2iwcnQ/repo
Exit: 0
Output:
    .
    ..
    .git
    .gitignore

### Call 9

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py config
Exit: 0
Output:
        "findings.md": {
          "path": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/templates/findings.md",
          "source": "plugin"
        },
        "retro.md": {
          "path": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/templates/retro.md",
          "source": "plugin"
        },
        "changelog.md": {
          "path": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/templates/changelog.md",
          "source": "plugin"
        }
      },
      "warnings": [
        "docs.process: .sdlc/SDLC.md doesn't exist",
        "docs.policy: CLAUDE.md doesn't exist",
        ".gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file"
      ]
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 10

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 1
        ⚠  .sdlc/work/: .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 11

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py vet --strict
Exit: 1
Output:
    ■ Problems: 1
        ⚠  .sdlc/work/: .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file

### Call 12

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py status
Exit: 0
Output:
    /private/tmp/beh335.2iwcnQ/repo/.sdlc/work — 0 open, 0 total   today: 2026-12-11

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Problems: 1
        ⚠  .sdlc/work/: .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file

    ■ Needs you: 0
        nothing
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 13

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py readiness
Exit: 0
Output:
          "Bash(uv run --quiet --script */scripts/sdlc.py preflight *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py nits *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py findings *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py groups *)"
        ]
      },
      "attribution": {
        "value": null,
        "merge": null
      },
      "defaults": {
        "process": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/defaults/SDLC.md",
        "review": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/defaults/REVIEW.md",
        "project": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/defaults/PROJECT.md",
        "product": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/defaults/PRODUCT.md",
        "health": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/defaults/HEALTH.md"
      },
      "issue_forms": {}
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 14

Command:
    printf '/runs/\n.claude/worktrees/\n' > /tmp/beh335.2iwcnQ/repo/.gitignore && git -C /tmp/beh335.2iwcnQ/repo -c user.name=t -c user.email=t@t commit -qam narrow
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py new thing --tier 1
Exit: 0
Output:
      created  /private/tmp/beh335.2iwcnQ/repo/.sdlc/work/001-thing/intent.md  (plugin template)

    ■ 001-thing — tier 1, stage: plan
        next: fill in /private/tmp/beh335.2iwcnQ/repo/.sdlc/work/001-thing/intent.md (Problem → Outcome → Approach)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 16

Command:
    cd /tmp/beh335.2iwcnQ/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py new other --tier 1 --worktree
Exit: 0
Output:
      created  worktree /private/tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other  (branch 002-other, from main, main checkout /private/tmp/beh335.2iwcnQ/repo)
      created  /private/tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other/.sdlc/work/002-other/intent.md  (plugin template)

    ■ 002-other — tier 1, stage: plan
        next: fill in /private/tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other/.sdlc/work/002-other/intent.md (Problem → Outcome → Approach)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 17

Command:
    cd /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other && sed -i '' 's/^impact:.*/impact: none/' .sdlc/work/002-other/intent.md && printf 'runs/\n.claude/worktrees/\n' > .gitignore && mkdir -p .sdlc/work/002-other/runs && echo s1 > .sdlc/work/002-other/runs/builder.sessions && echo x > .sdlc/work/002-other/runs/.DS_Store
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 18

Command:
    cd /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship 002
Exit: 1
Output:
    ⚠  .gitignore:1 `runs/` ignores .sdlc/work/002-other/runs/builder.sessions, .sdlc/work/002-other/runs/costs.jsonl, .sdlc/work/002-other/runs/step.md: remove or narrow that line. A change's records are committed on its branch, and `git add`

### Call 19

Command:
    git -C /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other diff --cached --name-only
Exit: 0
Output:
    (Bash completed with no output)

### Call 20

Command:
    grep -n '^stage:' /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other/.sdlc/work/002-other/intent.md
Exit: 0
Output:
    6:stage: plan

### Call 21

Command:
    printf '/runs/\n.claude/worktrees/\n.DS_Store\n' > /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other/.gitignore
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    cd /tmp/beh335.2iwcnQ/repo/.claude/worktrees/002-other && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship 002
Exit: 0
Output:
    ■ shipped 002-other  (stage: shipped, 2026-12-11): commit .sdlc/work/002-other/ with the change
      staged .gitignore
      staged .sdlc/last-id
      staged .sdlc/work/002-other/intent.md
      staged .sdlc/work/002-other/runs/builder.sessions
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 23

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 19.45s

### Call 24

Command:
    grep -rnE "\.(log|tmp|bak|out|patch|diff|lock|orig)[\"']" plugins/factory/scripts scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2001:SED_BACKUPS = ("-E", "-e", ".bak")
    plugins/factory/scripts/landing.py:3323:TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
    plugins/factory/scripts/factory.py:4659:RECORDS_LOCK = "sdlc-factory-records.lock"
    plugins/factory/scripts/factory.py:5189:SLOT_NAME = "sdlc-factory-gate-{}.lock"
    plugins/factory/scripts/factory.py:5251:TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
    plugins/factory/scripts/factory.py:5430:AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
    plugins/factory/scripts/factory.py:10372:    log = where / "serve.log"
    plugins/factory/scripts/autopilot.py:262:    tmp = path.with_name(path.name + ".tmp")
    scripts/factory_records.py:1446:RECORDS_LOCK = "sdlc-factory-records.lock"
    scripts/factory_records.py:1647:TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
    scripts/factory_records.py:1710:AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"

### Call 25

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 26

Command:
    uv run --quiet --script scripts/sdlc.py config
Exit: 0
Output:
        },
        "checks.md": {
          "path": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/templates/checks.md",
          "source": "plugin"
        },
        "findings.md": {
          "path": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/templates/findings.md",
          "source": "plugin"
        },
        "retro.md": {
          "path": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/templates/retro.md",
          "source": "plugin"
        },
        "changelog.md": {
          "path": "<path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/templates/changelog.md",
          "source": "plugin"
        }
      },
      "warnings": []
    }

