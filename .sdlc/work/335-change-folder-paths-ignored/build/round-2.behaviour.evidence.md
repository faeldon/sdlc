# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 21d5e1f3-5c78-4341-8b69-14bea8994afc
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
    ls .sdlc/work/335-change-folder-paths-ignored/checks.md .sdlc/work/335-change-folder-paths-ignored/decisions.md; cat .sdlc/work/335-change-folder-paths-ignored/decisions.md; git diff scripts/
Exit: 0
Output:
    +    ignored = work_ignored(home) or bool(folder_ignores(home))
         # Each seed draft's lead to the ids it holds, and the ids no theme's group may take: a draft's
         # and a nit an open change takes in (306).
         drafts = {d["seed"]: d["ids"] for d in factory_records.seed_drafts(home, time.time())}
    @@ -10748,10 +10863,12 @@ def cmd_readiness(root: Path) -> int:
         ignored = work_ignored(home)
         if ignored is None:
             item("work", "n/a", "not a git repo")
    -    elif not ignored:
    -        item("work", "ok", f"{work_rel(home)}/ is committed", required=True)
    -    else:
    +    elif ignored:
             item("work", "missing", ignored_message(home), required=True)
    +    elif hits := folder_ignores(home):
    +        item("work", "missing", ignores_message(hits), required=True)
    +    else:
    +        item("work", "ok", f"{work_rel(home)}/ is committed", required=True)
         cfg_file = root / HOST_DIR / "config.toml"
         if not cfg_file.is_file():
             item("config", "missing", f"no {HOST_DIR}/config.toml: every setting is its default")

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record
Exit: 0
Output:
    ................                                                         [100%]
    16 passed in 28.05s

### Call 4

Command:
    mktemp -d /tmp/beh335r2.XXXXXX
Exit: 0
Output:
    /tmp/beh335r2.egU65z

### Call 5

Command:
    git init -q -b main /tmp/beh335r2.egU65z/repo && printf 'runs/\n.claude/worktrees/\n' > /tmp/beh335r2.egU65z/repo/.gitignore && git -C /tmp/beh335r2.egU65z/repo add -A && git -C /tmp/beh335r2.egU65z/repo -c user.name=t -c user.email=t@t commit -qm init
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new thing --tier 1
Exit: 1
Output:
    (eval):1: no such file or directory: path-to-clone

### Call 7

Command:
    cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py new thing --tier 1
Exit: 1
Output:
    ⚠  .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file

### Call 8

Command:
    cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py config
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

### Call 9

Command:
    cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py vet --strict
Exit: 1
Output:
    ■ Problems: 1
        ⚠  .sdlc/work/: .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file

