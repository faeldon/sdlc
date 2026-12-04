# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3c03a4b4-eabb-489e-a59f-ca9b5bd8ad63
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions; ls .sdlc/work/254-stopped-run-assumed-decisions .sdlc/work/254-stopped-run-assumed-decisions/build; cat .sdlc/work/254-stopped-run-assumed-decisions/build/land-2.md | head -60; git diff --stat 6d1ba9fda50f5cfb4ed702200f5114919c6ed999...HEAD
Exit: 0
Output:
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/spec-draft.md                             |  155 ++
     .../runs/spec-questions.md                         |    7 +
     .../runs/spec-writer.sessions                      |    1 +
     .../254-stopped-run-assumed-decisions/runs/step.md |    6 +
     .../work/254-stopped-run-assumed-decisions/spec.md |  155 ++
     AGENTS.md                                          |    4 +-
     docs/REFERENCE.md                                  |   14 +-
     scripts/factory_records.py                         |   73 +-
     scripts/sdlc.py                                    |  179 +-
     skills/ship/SKILL.md                               |   39 +-
     skills/ship/assumed.md                             |   49 +
     skills/ship/factory.md                             |   13 +-
     tests/test_archive.py                              |    8 +-
     tests/test_modules.py                              |   21 +
     tests/test_preflight.py                            |  184 +-
     tests/test_ship_ledger.py                          |  203 ++
     tests/test_skills.py                               |   43 +-
     54 files changed, 4718 insertions(+), 64 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions; cat .sdlc/work/254-stopped-run-assumed-decisions/intent.md; cat .sdlc/work/254-stopped-run-assumed-decisions/checks.md
Exit: 1
Output:
    ## Constraints

    - Ship's WAIT stays one question, worded by `preflight --question` (`ship_question()`), never
      by hand. Its preview shows what the yes confirms.
    - A change built by hand, with no `decisions.md`, ships exactly as it does today.
    - The landing's own handling of assumed decisions (`land-check`'s `assumed`) is unchanged; this
      covers only the ship by hand.
    - `sdlc.py` reads the factory's files only through `factory_records.py`'s copies (AGENTS.md,
      *The factory*).

    ## Open questions

    - ~~Should a blocking line still open (never answered) refuse ship outright, or be shown like a
      default for the person to decide in ship's question?~~ Resolved: it stops ship (spec R3, R7);
      the person answers it with `/sdlc-factory:decide` first.
    - ~~251 (autopilot's ship re-review) also edits `skills/ship/SKILL.md`. Should this wait on it,
      or go first?~~ Resolved: no `depends_on:`; whichever lands second takes the text conflict.
    - ~~Should ship also show the stopped run's last verdicts when there is no `decision.md`, or only
      the decisions?~~ Resolved: only the decisions; ship's own passes already review such a change.
    [31m[bat error][0m: '.sdlc/work/254-stopped-run-assumed-decisions/checks.md': No such file or directory (os error 2)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions; cat .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.gate.md | tail -8; grep -c '<<<<<<<' scripts/sdlc.py; uv run --group dev pytest -q -n auto tests/test_preflight.py tests/test_ship_ledger.py tests/test_modules.py tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    0
    ........................................................................ [ 75%]
    ........................................................................ [ 86%]
    ........................................................................ [ 97%]
    ..................                                                       [100%]
    666 passed in 85.43s (0:01:25)

