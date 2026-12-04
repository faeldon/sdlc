# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0b498fa1-3391-4c79-8f2e-24c98477c55e
Task: land-review

### Call 1

Command:
    cat .sdlc/work/270-register-moves-no-regate/intent.md; ls .sdlc/work/270-register-moves-no-regate .sdlc/work/270-register-moves-no-regate/build; git diff cdb2dc324ffea0fb54dd3320fec9462f01f3fbac...HEAD --stat
Exit: 0
Output:
     .../runs/land-times.jsonl                          |    1 +
     .../work/270-register-moves-no-regate/runs/mended  |    2 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/spec-draft.md                             |  119 +++
     .../runs/spec-questions.md                         |    7 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/270-register-moves-no-regate/runs/step.md |    6 +
     .sdlc/work/270-register-moves-no-regate/spec.md    |  119 +++
     AGENTS.md                                          |    5 +-
     docs/REFERENCE.md                                  |    3 +-
     plugins/factory/README.md                          |    4 +-
     plugins/factory/scripts/landing.py                 |   73 +-
     plugins/factory/skills/land/SKILL.md               |    5 +-
     tests/test_land.py                                 |   92 +-
     tests/test_train.py                                |  127 ++-
     39 files changed, 2366 insertions(+), 28 deletions(-)

### Call 2

Command:
    cat .sdlc/work/270-register-moves-no-regate/spec.md | sed -n 1,119p; cat .sdlc/work/270-register-moves-no-regate/checks.md; cat .sdlc/work/270-register-moves-no-regate/build/round-1.gate.md | head -20; git diff cdb2dc324ffea0fb54dd3320fec9462f01f3fbac...HEAD -- plugins/factory/scripts/landing.py plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -134,7 +134,7 @@ Only when the batch isn't clear. Ask `land-check`'s `question` literally, as pri
     your own. Its fullest form, each clause there only when some change in the batch has what it
     names:

    -> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as shown
    +> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as shown

     `<moves>` is `config`'s `land.moves`.

    @@ -269,7 +269,8 @@ commands, and only one loop runs at a time (the run lock). The steps:
       past the `Close` commits before it, its `runs/land-train.md` and the landing's record amended
       in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
       `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
    -  not landed re-stacks and is gated again, up to `land.moves` times.
    +  not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
    +  only the register it rebases each change as it closes, with no new gate or review.

     **It stops at the first of these**, exits, and changes nothing more: an ejection with any other
     `cause` (`review`: a landing review that kept a change, a reply still unreadable after its one

### Call 3

Command:
    cat .sdlc/work/270-register-moves-no-regate/build/round-1.gate.md | sed -n 1,12p; uv run --group dev pytest tests/test_train.py tests/test_land.py -q -n auto -k "register or moves or question" 2>&1 | tail -5; rg -F "never gated or reviewed again" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/landing.py | cut -c1-60; rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md; echo rg=$?
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: a9fe52a4a42b39aa
    Exit: 0
    Seconds: 301.9
    Waited: 3234.6
    Tree: unchanged

    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 79.77s (0:01:19)
    plugins/factory/scripts/landing.py:        "change closes, n
    plugins/factory/skills/land/SKILL.md:> `Land <n> changes in
    rg=0

## Run 2

Session: 881b93f1-7393-41b1-acc3-961cb9185f3c
Task: land-mend

### Call 1

Command:
    cat .sdlc/work/270-register-moves-no-regate/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/270-register-moves-no-regate/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    uv run --group dev pytest tests/test_train.py tests/test_land.py -q -n auto -k "register or moves or question"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 53.99s

### Call 3

Command:
    rg -F "never gated or reviewed again" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as s
    plugins/factory/scripts/landing.py:        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "

### Call 4

Command:
    rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md; echo rg=$?
Exit: 0
Output:
    rg=0

### Call 5

Command:
    cat .sdlc/work/270-register-moves-no-regate/spec.md; cat .sdlc/work/270-register-moves-no-regate/checks.md
Exit: 0
Output:
    # healthy: ruff, format, the full suite and `claude plugin validate --strict` all green.
    ```

    The person's check: on this repo's next real train of two or more, file an idea with `/sdlc:idea` from another session while the train is between its first and second close. Healthy output: `train --run`'s steps print no second `gate` or `s

    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The land skill quotes the register-move clause in its question

    The skill's Step 2 quotes the script's question as text no test reads, so only an edit taking the
    clause out could fail this (R7).

    ```sh
    rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md
    ```

### Call 6

Command:
    git diff cdb2dc324ffea0fb54dd3320fec9462f01f3fbac...HEAD --stat
Exit: 0
Output:
     .../runs/land-times.jsonl                          |    1 +
     .../work/270-register-moves-no-regate/runs/mended  |    2 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/spec-draft.md                             |  119 +++
     .../runs/spec-questions.md                         |    7 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/270-register-moves-no-regate/runs/step.md |    6 +
     .sdlc/work/270-register-moves-no-regate/spec.md    |  119 +++
     AGENTS.md                                          |    5 +-
     docs/REFERENCE.md                                  |    3 +-
     plugins/factory/README.md                          |    4 +-
     plugins/factory/scripts/landing.py                 |   73 +-
     plugins/factory/skills/land/SKILL.md               |    5 +-
     tests/test_land.py                                 |   92 +-
     tests/test_train.py                                |  127 ++-
     39 files changed, 2366 insertions(+), 28 deletions(-)

