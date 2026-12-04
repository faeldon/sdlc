# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3a1c5528-ff4a-4922-a042-a33afba258b1
Task: land-review

### Call 1

Command:
    cat .sdlc/work/256-land-step-placeholders/intent.md | head -60; ls .sdlc/work/256-land-step-placeholders .sdlc/work/256-land-step-placeholders/build; git diff 6dbcb5bcd570fa26e2d68fe0d1d6884761b552c3...HEAD --stat
Exit: 0
Output:
     .sdlc/work/256-land-step-placeholders/findings.md  |  27 ++
     .sdlc/work/256-land-step-placeholders/intent.md    |  37 +++
     .sdlc/work/256-land-step-placeholders/notes.md     |   8 +
     .../reviews/round-1/behaviour.md                   |  18 ++
     .../reviews/round-1/code.md                        |  14 +
     .../reviews/round-1/docs.md                        |   8 +
     .../runs/approver.sessions                         |   1 +
     .../256-land-step-placeholders/runs/autopilot.md   |   6 +
     .../runs/builder.sessions                          |   1 +
     .../256-land-step-placeholders/runs/costs.jsonl    |   7 +
     .../256-land-step-placeholders/runs/land-step.md   |   7 +
     .../runs/land-times.jsonl                          |   4 +
     .sdlc/work/256-land-step-placeholders/runs/mended  |   2 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/256-land-step-placeholders/runs/step.md |   6 +
     plugins/factory/scripts/factory.py                 |   5 +-
     tests/test_land.py                                 |  26 ++
     27 files changed, 938 insertions(+), 1 deletion(-)

### Call 2

Command:
    git diff 6dbcb5bcd570fa26e2d68fe0d1d6884761b552c3...HEAD -- plugins tests; cat .sdlc/work/256-land-step-placeholders/runs/land-step.md; tail -15 .sdlc/work/256-land-step-placeholders/build/land-2.gate.md
Exit: 0
Output:
    ROUND: 2
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-04T10:30:35Z
    TRAIN: 5 of 5

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/256-land-step-placeholders/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    uv run --group dev pytest tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine -q 2>&1 | tail -5; head -8 .sdlc/work/256-land-step-placeholders/build/land-2.gate.md
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 45.30s
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: ca435f85b327f9b0
    Exit: 0

## Run 2

Session: f37e2f66-3f2d-42f8-a5fc-a2a67f328c12
Task: land-mend

### Call 1

Command:
    cat .sdlc/work/256-land-step-placeholders/build/land-2.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/256-land-step-placeholders/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/256-land-step-placeholders/intent.md
Exit: 0
Output:
    # 256 — A landing's stop record copies absolute paths into the committed change folder

    ## Problem

    When a landing stops, it writes `runs/land-step.md` in the change's folder, and that folder is committed with the change. Each problem goes on its own `- PROBLEM:` line, and `land_step_text()` copies the problem text exactly as it came, wit

    The factory already has a way to keep this machine's paths out of the records it commits: `_placeholders()` in `factory.py`. The gate record, the check record and the stored replies all go through it, but `_record_land()` never calls it.

    ## Outcome

    `runs/land-step.md` never holds an absolute path from this machine. In each `- PROBLEM:` line, the main checkout, the given root, the home directory and the temp directory become the same marks (`<path-to-clone>`, `<home>`, the temp mark) t

    ## Approach

    In `plugins/factory/scripts/factory.py`, `_record_land()` passes each problem through `_placeholders(p, root)` before it hands them to `land_step_text()`. This is one place, and every caller goes through it: the stops, ejections and train s

    Add a test in the factory's tests:
    - Call `_record_land()` with a `stop` whose problem names a path under the repo root and one under `Path.home()`.
    - Assert that the written `runs/land-step.md` holds the marks and no absolute path.
    - Assert that the `forbidden()` patterns of `tests/test_nothing_local.py` find nothing in it.

### Call 3

Command:
    ls .sdlc/work/256-land-step-placeholders .sdlc/work/256-land-step-placeholders/build
Exit: 0
Output:
    .sdlc/work/256-land-step-placeholders:
    build
    decision.md
    entries.md
    findings.md
    intent.md
    notes.md
    reviews
    runs

    .sdlc/work/256-land-step-placeholders/build:
    land-1.gate.md
    land-2.behaviour.evidence.md
    land-2.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 4

Command:
    git diff 6dbcb5bcd570fa26e2d68fe0d1d6884761b552c3...HEAD --stat
Exit: 0
Output:
     .sdlc/work/256-land-step-placeholders/findings.md  |  27 ++
     .sdlc/work/256-land-step-placeholders/intent.md    |  37 +++
     .sdlc/work/256-land-step-placeholders/notes.md     |   8 +
     .../reviews/round-1/behaviour.md                   |  18 ++
     .../reviews/round-1/code.md                        |  14 +
     .../reviews/round-1/docs.md                        |   8 +
     .../runs/approver.sessions                         |   1 +
     .../256-land-step-placeholders/runs/autopilot.md   |   6 +
     .../runs/builder.sessions                          |   1 +
     .../256-land-step-placeholders/runs/costs.jsonl    |   7 +
     .../256-land-step-placeholders/runs/land-step.md   |   7 +
     .../runs/land-times.jsonl                          |   4 +
     .sdlc/work/256-land-step-placeholders/runs/mended  |   2 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/256-land-step-placeholders/runs/step.md |   6 +
     plugins/factory/scripts/factory.py                 |   5 +-
     tests/test_land.py                                 |  26 ++
     27 files changed, 938 insertions(+), 1 deletion(-)

### Call 5

Command:
    git diff 6dbcb5bcd570fa26e2d68fe0d1d6884761b552c3...HEAD -- plugins/factory/scripts/factory.py tests/test_land.py
Exit: 0
Output:
    +    problems = [
    +        f"ran the change's own code: {root.as_posix()}/scripts/sdlc.py",
    +        f"see {home}/notes/why.md",
    +    ]
    +    factory._record_land(root, folder, "stop", problems)
    +    text = (folder / factory.LAND_STEP).read_text(encoding="utf-8")
    +    assert root.as_posix() not in text and f"{home}/" not in text, text
    +    assert "- PROBLEM: ran the change's own code: <path-to-clone>/scripts/sdlc.py" in text, text
    +    assert "- PROBLEM: see <home>/notes/why.md" in text, text
    +    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    +    assert scan.forbidden(root) == []
    +    assert factory.read_land_step(text)["problems"] == [
    +        "ran the change's own code: <path-to-clone>/scripts/sdlc.py",
    +        "see <home>/notes/why.md",
    +    ]
    +
    +
     @needs_uv
     def test_nothing_rewrites_decision_md(tmp_path, capsys) -> None:
         """145 R10: on an escalated change, `decisions`, `ask`, `sdlc.py gate`, `land-check` and the

### Call 6

Command:
    cat .sdlc/work/256-land-step-placeholders/runs/land-step.md
Exit: 0
Output:
    STEP: mend
    ROUND: 2
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-04T10:31:38Z
    TRAIN: 5 of 5

### Call 7

Command:
    uv run --group dev pytest tests/test_land.py::test_a_stop_record_holds_no_path_of_this_machine -q -p no:xdist
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.68s

