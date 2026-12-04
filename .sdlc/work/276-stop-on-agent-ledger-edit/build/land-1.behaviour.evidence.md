# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 04eed809-2dbf-42fc-89d8-a45d35943b2d
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/276-stop-on-agent-ledger-edit; ls .sdlc/work/276-stop-on-agent-ledger-edit .sdlc/work/276-stop-on-agent-ledger-edit/build; cat .sdlc/work/276-stop-on-agent-ledger-edit/intent.md; cat .sdlc/work/276-stop-on-agent-ledger-edit/checks.md; git diff --stat c0df7042ea5f9c1df0e60f696df1c329d8898e38...HEAD
Exit: 0
Output:
     .../runs/arbiter.sessions                          |    1 +
     .../runs/builder.sessions                          |    1 +
     .../276-stop-on-agent-ledger-edit/runs/costs.jsonl |   16 +
     .../runs/land-step.md                              |    7 +
     .../runs/land-times.jsonl                          |    1 +
     .../work/276-stop-on-agent-ledger-edit/runs/mended |    2 +
     .../runs/reviewer-behaviour.sessions               |    3 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../276-stop-on-agent-ledger-edit/runs/step.md     |    6 +
     AGENTS.md                                          |    6 +-
     plugins/factory/README.md                          |    8 +
     plugins/factory/scripts/factory.py                 |  119 ++-
     plugins/factory/scripts/landing.py                 |    2 +
     plugins/factory/scripts/run_state.py               |    5 +-
     tests/test_factory_edits.py                        |  180 ++++
     tests/test_factory_loop.py                         |   16 +
     46 files changed, 2660 insertions(+), 6 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/276-stop-on-agent-ledger-edit; cat .sdlc/work/276-stop-on-agent-ledger-edit/build/land-1.gate.md | head -20; git diff c0df7042ea5f9c1df0e60f696df1c329d8898e38...HEAD -- plugins/factory/scripts; cat .sdlc/work/276-stop-on-agent-ledger-edit/reviews/round-2/behaviour.md
Exit: 0
Output:
         for role in [r for r in mendable if (r, built if r == "builder" else rnd) in done]:
             del mendable[role]
         every = {p for found in mendable.values() for p in found}
    +    # An agent's edit of the person's ledger or the spec: the person's to restore, never mended.
    +    problems += factory.edit_problems(root, folder)
         if moved:
             problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")
         if last and last["round"] > built:
    VERDICT: PASS

    The kept security finding is fixed. In `session_edits()` (`factory.py`), the restore copy is now written on every recorded section to `runs/<name>.<session>.before`, over whatever was there. `edit_problems()` cites a copy only when its sha2

    ## Notes
    - `checks.md` doesn't exist in this change's folder, so there are no acceptance checks to read.
    - The spec names no end-to-end command, so I ran the closest path, which is the change's own test file `tests/test_factory_edits.py`. All 7 tests pass.
    - The round-2 gate record is `GATE: PASS`.

    ## Evidence
    $ cat .sdlc/work/276-stop-on-agent-ledger-edit/build/round-2.gate.md
    $ uv run --group dev pytest tests/test_factory_edits.py -q

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/276-stop-on-agent-ledger-edit; uv run --group dev pytest tests/test_factory_edits.py -q 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 4.89s

