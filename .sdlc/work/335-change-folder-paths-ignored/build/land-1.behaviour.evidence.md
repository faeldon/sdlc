# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 006f5743-78ad-46c5-ad8c-5813ff32e672
Task: land-review

### Call 1

Command:
    ls .sdlc/work/335-change-folder-paths-ignored .sdlc/work/335-change-folder-paths-ignored/build; git log --oneline 3fde96c967ea8577f52d317d2beae5637c69b232..HEAD; git diff --stat 3fde96c967ea8577f52d317d2beae5637c69b232...HEAD; git status --short
Exit: 0
Output:
     .../runs/spec-writer.sessions                      |    1 +
     .../335-change-folder-paths-ignored/runs/step.md   |    6 +
     .sdlc/work/335-change-folder-paths-ignored/spec.md |  137 +++
     docs/REFERENCE.md                                  |   10 +-
     scripts/factory_records.py                         |   14 +
     scripts/sdlc.py                                    |  127 +-
     skills/intent/SKILL.md                             |    7 +-
     skills/setup/drafts.md                             |    4 +-
     skills/status/SKILL.md                             |    3 +-
     tests/test_adoption.py                             |    1 +
     tests/test_config_resolution.py                    |    1 +
     tests/test_folder_ignores.py                       |  291 +++++
     tests/test_land.py                                 |   21 +
     tests/test_sdlc.py                                 |    4 +-
     tests/test_skills.py                               |    1 +
     51 files changed, 3532 insertions(+), 13 deletions(-)
     M .sdlc/work/335-change-folder-paths-ignored/runs/land-step.md
     M .sdlc/work/335-change-folder-paths-ignored/runs/land-times.jsonl
     M .sdlc/work/335-change-folder-paths-ignored/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/335-change-folder-paths-ignored/build/land-1.gate.md

### Call 2

Command:
    cd .sdlc/work/335-change-folder-paths-ignored && cat decisions.md decision.md; ls; cat reviews/round-2/behaviour.md
Exit: 0
Output:
    - `vet --strict` exited 1 with the one `ignored` problem.

    I didn't repeat round 1's `ship`, `status` and `readiness` runs by hand, because the rework changed no code.

    **Gate:** `build/round-2.gate.md` records a pass, with round scope.

    **checks.md:** the change has none, so there were no acceptance checks to read.

    **D1** (ship skips the check outside a git checkout) is already an open default in `decisions.md`, so I haven't raised it again.

    **Not run:** the person's check on the Windows host in the spec's Verification.

    ## Evidence

    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record
    $ mktemp -d /tmp/beh335r2.XXXXXX
    $ git init -q -b main /tmp/beh335r2.egU65z/repo && printf 'runs/\n.claude/worktrees/\n' > /tmp/beh335r2.egU65z/repo/.gitignore && git -C /tmp/beh335r2.egU65z/repo add -A && git -C /tmp/beh335r2.egU65z/repo -c user.name=t -c user.email=t@t c
    $ cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py new thing --tier 1
    $ cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py config
    $ cd /tmp/beh335r2.egU65z/repo && uv run --quiet --script <path-to-clone>/scripts/sdlc.py vet --strict

### Call 3

Command:
    git diff 3fde96c967ea8577f52d317d2beae5637c69b232...HEAD -- scripts skills docs
Exit: 0
Output:
    +  a change's artifacts are committed with it, and `readiness` reports an ignored `.sdlc/work/`. A
    +  rule `readiness` names for ignoring part of a change's folder (a bare `runs/` or `build/`) is
    +  the host's to narrow, to the folder it was meant for: propose that edit, never a `!` line.
     - **`.sdlc/config.toml`**: only the keys that differ from their defaults, each with a comment
       saying why. Include `[archive] target`, either way. Include `[git] base` when the base branch
       isn't `main`: the branch Step 2 was given, or the one `config` detected (`git.base_source` is
    diff --git a/skills/status/SKILL.md b/skills/status/SKILL.md
    index acaf75e5..0a4ed759 100644
    --- a/skills/status/SKILL.md
    +++ b/skills/status/SKILL.md
    @@ -102,7 +102,8 @@ The open-questions count keys on this repo's convention for closing one: strike
     how it went (`- ~~Question?~~ Resolved: ...`), as the intent template prompts. A question closed in
     prose without the strikethrough still counts, so read the number as a ceiling.

    -If `check` reports `.sdlc/work/ is gitignored`, the repo isn't set up for the plugin: recommend
    +If `check` reports `.sdlc/work/ is gitignored`, or an `ignored` problem naming a rule that ignores
    +part of a change's folder, the repo isn't set up for the plugin: recommend
     `/sdlc:setup`, which says what else is missing, and stop. `/sdlc:intent` would be refused.

     If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and pick

### Call 4

Command:
    mktemp -d /tmp/beh335land.XXXXXX
Exit: 0
Output:
    /tmp/beh335land.F5JsfS

### Call 5

Command:
    git init -q -b main /tmp/beh335land.F5JsfS/repo && printf '.claude/worktrees/\n' > /tmp/beh335land.F5JsfS/repo/.gitignore && git -C /tmp/beh335land.F5JsfS/repo config user.name t && git -C /tmp/beh335land.F5JsfS/repo config user.email t@t && git -C /tmp/beh335land.F5JsfS/repo add -A && git -C /tmp/beh335land.F5JsfS/repo commit -qm init && printf 'runs/\n.claude/worktrees/\n' > /tmp/beh335land.F5JsfS/repo/.gitignore && git -C /tmp/beh335land.F5JsfS/repo commit -qam ignore
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py new thing --tier 1
Exit: 1
Output:
    ⚠  .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file

### Call 7

Command:
    cd /tmp/beh335land.F5JsfS/repo && git branch --list && git status --short && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py config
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

### Call 8

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py vet --strict
Exit: 1
Output:
    ■ Problems: 1
        ⚠  .sdlc/work/: .gitignore:1 `runs/` ignores .sdlc/work/000-probe/runs/builder.sessions and 2 more: remove or narrow that line. A change's records are committed on its branch, and `git add` skips an ignored file

### Call 9

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py readiness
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

### Call 10

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py status
Exit: 0
Output:
    /private/tmp/beh335land.F5JsfS/repo/.sdlc/work — 0 open, 0 total   today: 2026-12-11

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

### Call 11

Command:
    printf '.claude/worktrees/\n' > /tmp/beh335land.F5JsfS/repo/.gitignore && git -C /tmp/beh335land.F5JsfS/repo commit -qam narrow && cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py new thing --tier 1
Exit: 0
Output:
      created  /private/tmp/beh335land.F5JsfS/repo/.sdlc/work/001-thing/intent.md  (plugin template)

    ■ 001-thing — tier 1, stage: plan
        next: fill in /private/tmp/beh335land.F5JsfS/repo/.sdlc/work/001-thing/intent.md (Problem → Outcome → Approach)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 12

Command:
    git -C /tmp/beh335land.F5JsfS/repo worktree list; git -C /tmp/beh335land.F5JsfS/repo status --short; git -C /tmp/beh335land.F5JsfS/repo branch --list
Exit: 0
Output:
    /private/tmp/beh335land.F5JsfS/repo 9adb70e [main]
    ?? .sdlc/
    * main

### Call 13

Command:
    cd /tmp/beh335land.F5JsfS/repo && git switch -qc 001-thing && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: test\ncreated: 2026-12-11\n---\n\n# 001 — Thing\n\n## Problem\n\nP.\n\n## Outcome\n\nO.\n\n## Approach\n\nA.\n' > .sdlc/work/001-thing/intent.md && git add -A && git commit -qm open && printf 'runs/\n.claude/worktrees/\n' > .gitignore && git commit -qam rule && mkdir -p .sdlc/work/001-thing/runs && echo s > .sdlc/work/001-thing/runs/builder.sessions
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 14

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship .sdlc/work/001-thing
Exit: 1
Output:
    ⚠  no change matching '.sdlc/work/001-thing'

### Call 15

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship 001-thing
Exit: 1
Output:
    ⚠  001-thing/intent.md: impact must be one of major|minor|patch|none, got ''. Say what this change does to someone holding the previous release (the process doc, Releases) and re-run. Not stamping.

### Call 16

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship --help
Exit: 0
Output:
    usage: sdlc.py ship [-h] [--leave PATH] [--add PATH] [--fixed IDS]
                        [--through ID] [--confirmed IDS]
                        id

    positional arguments:
      id               the 3-digit id, e.g. 001

    options:
      -h, --help       show this help message and exit
      --leave PATH     a path not to stage, to commit apart; repeatable
      --add PATH       an untracked file outside the change's folder to stage with
                       it; repeatable
      --fixed IDS      the findings a yes approved fixing, `F2,F4`: each must read
                       fixed
      --through ID     the highest finding id the question was asked over
      --confirmed IDS  a factory run's open defaults the yes confirmed as shown,
                       `D2,D3`: ticked
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 17

Command:
    cd /tmp/beh335land.F5JsfS/repo && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: test\ncreated: 2026-12-11\nimpact: patch\n---\n\n# 001 — Thing\n\n## Problem\n\nP.\n\n## Outcome\n\nO.\n\n## Approach\n\nA.\n' > .sdlc/work/001-thing/intent.md && git commit -qm impact .sdlc/work/001-thing/intent.md
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 18

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship 001
Exit: 1
Output:
    ⚠  .gitignore:1 `runs/` ignores .sdlc/work/001-thing/runs/builder.sessions, .sdlc/work/001-thing/runs/costs.jsonl, .sdlc/work/001-thing/runs/step.md: remove or narrow that line. A change's records are committed on its branch, and `git add`

### Call 19

Command:
    cd /tmp/beh335land.F5JsfS/repo && git diff --cached --name-only && grep '^stage:' .sdlc/work/001-thing/intent.md && printf '.DS_Store\n.claude/worktrees/\n' > .gitignore && git commit -qm narrow .gitignore && touch .sdlc/work/001-thing/.DS_Store .sdlc/work/001-thing/runs/.DS_Store
Exit: 0
Output:
    stage: test
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 20

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship 001
Exit: 1
Output:
    ⚠  001-thing/intent.md: couldn't find updated, shipped — not stamping. Fix the frontmatter and re-run.

### Call 21

Command:
    cd /tmp/beh335land.F5JsfS/repo && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: test\ncreated: 2026-12-11\nupdated: 2026-12-11\nshipped:\nimpact: patch\n---\n\n# 001 — Thing\n\n## Problem\n\nP.\n\n## Outcome\n\nO.\n\n## Approach\n\nA.\n' > .sdlc/work/001-thing/intent.md && git commit -qm fields .sdlc/work/001-thing/intent.md
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 22

Command:
    cd /tmp/beh335land.F5JsfS/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored/scripts/sdlc.py ship 001
Exit: 0
Output:
    ■ shipped 001-thing  (stage: shipped, 2026-12-11): commit .sdlc/work/001-thing/ with the change
      staged .sdlc/work/001-thing/intent.md
      staged .sdlc/work/001-thing/runs/builder.sessions
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/335-change-folder-paths-ignored

### Call 23

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_folder_ignores.py tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record
Exit: 0
Output:
    ................                                                         [100%]
    16 passed in 24.42s

### Call 24

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 0
        none ✅

