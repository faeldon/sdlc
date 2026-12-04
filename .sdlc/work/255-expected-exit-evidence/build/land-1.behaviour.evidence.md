# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 57a8074f-b094-4baa-b76c-0f6d358f5b41
Task: land-review

### Call 1

Command:
    cat .sdlc/work/255-expected-exit-evidence/intent.md; ls .sdlc/work/255-expected-exit-evidence .sdlc/work/255-expected-exit-evidence/build; git diff --stat 05f6478166eaa0f052bf77dd41f8aa0d5c46a205...HEAD
Exit: 0
Output:
     .sdlc/work/255-expected-exit-evidence/plan.md      |   41 +
     .../reviews/round-1/behaviour.md                   |   23 +
     .../reviews/round-1/code.md                        |   14 +
     .../reviews/round-1/docs.md                        |    8 +
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    1 +
     .../255-expected-exit-evidence/runs/costs.jsonl    |    6 +
     .../255-expected-exit-evidence/runs/land-step.md   |    6 +
     .sdlc/work/255-expected-exit-evidence/runs/mended  |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/255-expected-exit-evidence/runs/step.md |    6 +
     plugins/factory/README.md                          |    3 +
     plugins/factory/agents/builder.md                  |    8 +-
     plugins/factory/agents/resolver.md                 |    5 +-
     plugins/factory/scripts/factory.py                 |   96 +-
     tests/test_evidence_record.py                      |   58 +
     tests/test_factory_loop.py                         |   16 +
     29 files changed, 1980 insertions(+), 31 deletions(-)

### Call 2

Command:
    cat .sdlc/work/255-expected-exit-evidence/build/round-*.gate.md | tail -20; cat .sdlc/work/255-expected-exit-evidence/checks.md
Exit: 1
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    [31m[bat error][0m: '.sdlc/work/255-expected-exit-evidence/checks.md': No such file or directory (os error 2)

### Call 3

Command:
    git diff 05f6478166eaa0f052bf77dd41f8aa0d5c46a205...HEAD -- plugins tests; head -5 .sdlc/work/255-expected-exit-evidence/build/round-1.gate.md
Exit: 0
Output:
    +    spec = MOVE_SPEC.replace(
    +        "  judged by eye at 375 pixels wide.\n",
    +        "  judged by eye at 375 pixels wide, #3 of 4.\n### Later\nNot an item.\n",
    +    )
    +    items = {x["id"]: x["text"] for x in factory.requirement_items(spec)}
    +    assert items == {
    +        "R1": "Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.",
    +        "R2": "The drafts list reads well on a phone, judged by eye at 375 pixels wide, #3 of 4.",
    +        "R3": "A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.",
    +    }, items
    +
    +
     def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
         """A Tier 2 run whose builder raised a move in round 1, with the person's answer: its folder."""
         root = _change(tmp_path, 2, "build")
    GATE: PASS

    ## Attempt 1

    Verdict: PASS

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "negated" tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 26 deselected in 45.60s

### Call 5

Command:
    cat .sdlc/work/255-expected-exit-evidence/build/round-1.gate.md | head -3; git diff 05f6478166eaa0f052bf77dd41f8aa0d5c46a205...HEAD --stat -- plugins/factory/scripts | tail -2
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1
     plugins/factory/scripts/factory.py | 96 +++++++++++++++++++++++++++-----------
     1 file changed, 69 insertions(+), 27 deletions(-)

