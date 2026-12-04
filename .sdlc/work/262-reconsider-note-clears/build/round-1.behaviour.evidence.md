# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b9a01536-97f2-4173-95fd-8246b97e57a8
Task: review

### Call 1

Command:
    cd .sdlc/work/262-reconsider-note-clears && ls . build reviews 2>&1; cat intent.md; cat checks.md 2>&1; cat decisions.md 2>&1 | head -30; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    43b77a1 File 2026-12-04-40
    f4a60d2 File 2026-12-04-39
    0620d85 Close 256-land-step-placeholders
     docs/REFERENCE.md                      |  7 ++--
     plugins/factory/README.md              |  2 +-
     plugins/factory/agents/approver.md     |  3 +-
     plugins/factory/scripts/factory.py     | 24 +++++++++++--
     plugins/factory/skills/decide/SKILL.md |  4 ++-
     scripts/factory_records.py             | 37 +++++++++++++++-----
     scripts/sdlc.py                        | 15 ++++++--
     tests/test_board.py                    | 15 ++++++--
     tests/test_factory_decisions.py        | 64 ++++++++++++++++++++++++++++++++++
     tests/test_metrics.py                  |  4 ++-
     tests/test_modules.py                  |  3 ++
     11 files changed, 156 insertions(+), 22 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/262-reconsider-note-clears && git diff HEAD~0 --stat | tail -1; git diff $(git merge-base HEAD main) -- scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py
Exit: 0
Output:
         unshipped = {**rec, "shipping": None}
         return (
    @@ -11833,6 +11840,8 @@ def cli_status(root: Path, home: Path, args) -> int:
         for rec in a["open"] + a["ready"]:
             rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
         now = datetime.now(UTC).timestamp()
    +    # Read once, not per change: each read is a `git show` of the base branch.
    +    deadline = _park_deadline_at(home, a["trunk"])
         for rec in a["open"]:
             touched = last_touched(root, rec, a["trunk"])
             rec["touched_ago"] = None if touched is None else now - touched
    @@ -11846,7 +11855,7 @@ def cli_status(root: Path, home: Path, args) -> int:
             # A park the run left at `build` (222 R16), shown under its line and, past its deadline,
             # a need.
             rec["parked"] = (
    -            factory_records.park(Path(root, rec["dir"]), _park_deadline_at(home, a["trunk"]))
    +            factory_records.park(Path(root, rec["dir"]), deadline)
                 if rec["stage"] == "build"
                 else None
             )

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/262-reconsider-note-clears && uv run --group dev pytest tests/test_factory_decisions.py -q -k reconsider 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 112 deselected in 27.51s

## Run 2

Session: 8c42e006-aa20-4720-a7d1-e9cb0e0ebeba
Task: mend

### Call 1

Command:
    cat .sdlc/work/262-reconsider-note-clears/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/262-reconsider-note-clears/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/262-reconsider-note-clears/intent.md
Exit: 0
Output:
      `look` line (its text the section's first sentence), the way `escalation_reasons()` files the
      approver's other looks.
    - In `needs_of()`, read `reconsider` as satisfied when that look line is ticked; core reads it
      only through `factory_records.py`'s pinned copies.
    - `plugins/factory/skills/decide/SKILL.md` needs no new step: a look is already asked one at a
      time. Its prose may name the reconsider look beside the others.
    - Tests in `tests/test_factory_decisions.py` and the `needs_of()` tests.
    - Nits taken in: 2026-11-22-23, 2026-11-21-38, 2026-11-20-58

    ## Constraints

    - `decide` answers nothing itself and its WAIT is unchanged: the reconsider note is one more
      look, recorded `seen` or in the person's words.
    - `sdlc.py` reads factory records only through `factory_records.py` (AGENTS.md, *The factory*).
    - An ESCALATE stays a landing signal; acknowledging the note never approves the change.

    ## Open questions

    - Should a change that is restarted with the person's words also count its reconsider note as
      answered, or is the archive enough?

### Call 3

Command:
    ls .sdlc/work/262-reconsider-note-clears; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs

### Call 4

Command:
    git log --oneline -3; git diff --stat HEAD~1 HEAD; git status --short | head
Exit: 0
Output:
    43b77a1 File 2026-12-04-40
    f4a60d2 File 2026-12-04-39
    0620d85 Close 256-land-step-placeholders
     .sdlc/work/inbox.md | 9 +++++++++
     1 file changed, 9 insertions(+)
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/decide/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_metrics.py

### Call 5

Command:
    git diff -- scripts plugins/factory/scripts plugins/factory/skills
Exit: 0
Output:
         unshipped = {**rec, "shipping": None}
         return (
    @@ -11833,6 +11840,8 @@ def cli_status(root: Path, home: Path, args) -> int:
         for rec in a["open"] + a["ready"]:
             rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
         now = datetime.now(UTC).timestamp()
    +    # Read once, not per change: each read is a `git show` of the base branch.
    +    deadline = _park_deadline_at(home, a["trunk"])
         for rec in a["open"]:
             touched = last_touched(root, rec, a["trunk"])
             rec["touched_ago"] = None if touched is None else now - touched
    @@ -11846,7 +11855,7 @@ def cli_status(root: Path, home: Path, args) -> int:
             # A park the run left at `build` (222 R16), shown under its line and, past its deadline,
             # a need.
             rec["parked"] = (
    -            factory_records.park(Path(root, rec["dir"]), _park_deadline_at(home, a["trunk"]))
    +            factory_records.park(Path(root, rec["dir"]), deadline)
                 if rec["stage"] == "build"
                 else None
             )

### Call 6

Command:
    uv run --group dev pytest tests/test_factory_decisions.py tests/test_board.py tests/test_metrics.py -q -n auto -k "reconsider or Reconsider" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 2.30s

### Call 7

Command:
    uv run --group dev pytest tests/test_factory_decisions.py tests/test_board.py tests/test_metrics.py -q -n auto -k "reconsider or Reconsider"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 1.91s

