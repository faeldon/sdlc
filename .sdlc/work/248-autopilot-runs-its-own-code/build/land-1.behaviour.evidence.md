# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c39a74f2-ae5d-4161-81f9-0f725eb79eba
Task: land-review

### Call 1

Command:
    ls .sdlc/work/248-autopilot-runs-its-own-code .sdlc/work/248-autopilot-runs-its-own-code/build; cat .sdlc/work/248-autopilot-runs-its-own-code/intent.md; git diff --stat dc06ef01821c99277a8640c2f36541a96726ce75...HEAD
Exit: 0
Output:
     .../runs/costs.jsonl                               |   18 +
     .../runs/land-step.md                              |    6 +
     .../runs/land-times.jsonl                          |    1 +
     .../248-autopilot-runs-its-own-code/runs/mended    |    3 +
     .../runs/reviewer-behaviour.sessions               |    4 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/spec-draft.md                             |  238 +++++
     .../runs/spec-questions.md                         |   32 +
     .../runs/spec-writer.sessions                      |    1 +
     .../248-autopilot-runs-its-own-code/runs/step.md   |    6 +
     .sdlc/work/248-autopilot-runs-its-own-code/spec.md |  238 +++++
     AGENTS.md                                          |    4 +-
     plugins/factory/README.md                          |   14 +-
     plugins/factory/scripts/autopilot.py               |  104 +-
     plugins/factory/skills/autopilot/SKILL.md          |    6 +-
     tests/test_autopilot.py                            |  253 ++++-
     48 files changed, 3353 insertions(+), 15 deletions(-)

### Call 2

Command:
    cat .sdlc/work/248-autopilot-runs-its-own-code/build/land-1.gate.md | head -20; sed -n 1,238p .sdlc/work/248-autopilot-runs-its-own-code/spec.md | head -150; ls .sdlc/work/248-autopilot-runs-its-own-code/checks.md; git diff dc06ef01821c99277a8640c2f36541a96726ce75...HEAD -- plugins/factory/scripts/autopilot.py
Exit: 0
Output:
             f"- change risk limit {cfg['risk']}, weights {json.dumps(cfg['risk_weights'])}",
             f"- guards: {', '.join(cfg['guards']) or 'none'}; a batch waits {cfg['wait']} minutes "
             f"for a nearly ready change; land.batch {land['batch']}",
    +        own_line(main),
             "First candidates toward the goal, in rank order:",
             *[f"- {i['id']} {i.get('title')} ({i.get('label')})" for i in found[:10]],
             *(["- none within the bounds"] if not found else []),
    @@ -1726,9 +1816,11 @@ def cmd_autopilot(
             now = _now()
             # The goal joins the bounds, fixed here once (231 R6), and the register's ids, which the
             # summary counts against its end (R11).
    +        # The running code's digests (248 R4): the loop ends the run once they differ (R5).
             state = {"id": now.strftime(ID_FORMAT), "started": _stamp(now), "bounds": bounds,
                      "config": cfg, "goal": fixed, "register": {"start": register_ids(main)},
    -                 "waves": [], "plans": [], "seeds": {}, "changes": {}, "calls": []}  # fmt: skip
    +                 "code": code_digests(), "waves": [], "plans": [], "seeds": {}, "changes": {},
    +                 "calls": []}  # fmt: skip
             write_state(main, state)
             return factory.emit({"state": "begun", "id": state["id"], "bounds": bounds,
                                  "goal": fixed})  # fmt: skip

### Call 3

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "own_paths or running_code or runs_the_code or never_lands or code_changes or without_digests or digests or preview_names or docs_hold or skill_quotes or default_guards" 2>&1 | tail -8; cat .sdlc/work/248-autopilot-runs-its-own-code/build/round-2.gate.md | head -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 78 deselected in 3.38s
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 97b924a8bb5faa6d
    Exit: 0

