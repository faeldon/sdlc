# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 87f107f4-118e-49a7-a45f-dd44e02bf438
Task: review

### Call 1

Command:
    cd .sdlc/work/268-train-retries-index-lock && ls && cat intent.md && cat build/round-1.gate.md | head -30; ls checks.md spec.md 2>&1; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    ls: checks.md: No such file or directory
    ls: spec.md: No such file or directory

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/268-train-retries-index-lock && git status --short; git diff HEAD --stat; git log --oneline -3; grep -n "index.lock\|LOCK_RETR\|lock_wait\|_lock_" plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/268-train-retries-index-lock/
     plugins/factory/README.md          |  4 ++-
     plugins/factory/scripts/landing.py | 62 +++++++++++++++++++++++++++++++--
     tests/test_land.py                 | 26 ++++++++++++++
     tests/test_train.py                | 71 ++++++++++++++++++++++++++++++++++++++
     4 files changed, 159 insertions(+), 4 deletions(-)
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands
    113:# Git's words when another git process holds a lock it needs, `index.lock` most often (268): no
    127:LOCK_PLAIN = "another git process held git's lock (index.lock): rerun the landing once it is done"
    3086:                            "reason": f"another git process held git's lock (index.lock) through "

### Call 3

Command:
    git diff HEAD -- plugins/factory/scripts/landing.py plugins/factory/README.md
Exit: 0
Output:
             for group in groups:
    -            for result in _run_group(main, group):
    +            for result in _run_retried(main, group):
                     out = result["out"] or {}
                     if result["argv"][-1] == "--close" and out.get("push_failed"):
                         return _run_end(main, reading, undos, {
    @@ -3031,6 +3080,13 @@ def _run_loop(main: Path) -> int:
                     if failed or out.get("problem") or out.get("refusals"):
                         why = out.get("problem") or "; ".join(out.get("refusals") or [])
                         why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
    +                    if _met_lock(result):
    +                        return _run_end(main, reading, undos, {
    +                            "next": nxt, "change": name, "cause": None,
    +                            "reason": f"another git process held git's lock (index.lock) through "
    +                                      f"{LOCK_TRIES} tries: {why}",
    +                            "way_on": f"{RERUN} once the other git process is done",
    +                        })  # fmt: skip
                         return _run_end(main, reading, undos, {
                             "next": nxt, "change": name, "cause": None, "reason": why,
                             "way_on": f"fix what it says in {name}'s worktree, then {RERUN}; or "

### Call 4

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_land.py -k "lock" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 297 deselected in 45.15s

## Run 2

Session: eb237c8f-30c6-4b13-903b-5191f7a2a80e
Task: mend

### Call 1

Command:
    cat .sdlc/work/268-train-retries-index-lock/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/268-train-retries-index-lock/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/268-train-retries-index-lock; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD
Exit: 0
Output:
    build
    decisions.md
    intent.md
    reviews
    runs
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands

### Call 3

Command:
    git status --short; git diff HEAD --stat
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/268-train-retries-index-lock/
     plugins/factory/README.md          |  4 ++-
     plugins/factory/scripts/landing.py | 62 +++++++++++++++++++++++++++++++--
     tests/test_land.py                 | 26 ++++++++++++++
     tests/test_train.py                | 71 ++++++++++++++++++++++++++++++++++++++
     4 files changed, 159 insertions(+), 4 deletions(-)

### Call 4

Command:
    git diff HEAD -- plugins/factory/scripts/landing.py plugins/factory/README.md
Exit: 0
Output:
             for group in groups:
    -            for result in _run_group(main, group):
    +            for result in _run_retried(main, group):
                     out = result["out"] or {}
                     if result["argv"][-1] == "--close" and out.get("push_failed"):
                         return _run_end(main, reading, undos, {
    @@ -3031,6 +3080,13 @@ def _run_loop(main: Path) -> int:
                     if failed or out.get("problem") or out.get("refusals"):
                         why = out.get("problem") or "; ".join(out.get("refusals") or [])
                         why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
    +                    if _met_lock(result):
    +                        return _run_end(main, reading, undos, {
    +                            "next": nxt, "change": name, "cause": None,
    +                            "reason": f"another git process held git's lock (index.lock) through "
    +                                      f"{LOCK_TRIES} tries: {why}",
    +                            "way_on": f"{RERUN} once the other git process is done",
    +                        })  # fmt: skip
                         return _run_end(main, reading, undos, {
                             "next": nxt, "change": name, "cause": None, "reason": why,
                             "way_on": f"fix what it says in {name}'s worktree, then {RERUN}; or "

### Call 5

Command:
    uv run --group dev pytest tests/test_land.py tests/test_train.py -q -k "lock" -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 297 deselected in 10.59s

