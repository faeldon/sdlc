# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: edb5e016-3982-41b1-babc-4b291f740dfa
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_modules.py
Exit: 0
Output:
    788:<<<<<<< HEAD
    791:=======
    794:>>>>>>> e1aa9e4b (A held build starts on its own once what it waits on lands)

### Call 2

Command:
    git show e1aa9e4b8b771b64e45b4d662d9fffa5bf31efb7 --stat && git show e1aa9e4b8b771b64e45b4d662d9fffa5bf31efb7 -- tests/test_modules.py && git show e1aa9e4b8b771b64e45b4d662d9fffa5bf31efb7:.sdlc/work/303-held-build-continues/spec.md
Exit: 0
Output:
    Date:   Tue Dec 8 07:35:07 2026 +0800

        A held build starts on its own once what it waits on lands

        Since 291, a change can be opened and held until what it waits on lands (`factory.py hold`, `runs/held.md`, `HOLDS`, `held_question()`). See .sdlc/work/303-held-build-continues/.

        Dropped:
        - A change that edits its own `.sdlc/factory.toml` gets a hold digest from the base branch's: you decided D4 as "keep D1 as built", so this is the intended behaviour
        - `released_by()` runs `_start_out()` for each approving held change on every close. That is: not worth doing at the number of holds expected, and no reviewer found a cost
        - AGENTS.md's factory paragraph could name the approving hold beside autopilot as a second: nothing in that paragraph is false, and the map changes only when it stops being true
        - test: tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcod

        Refs #303
        Sdlc-Landed: by=person

     .../build/round-1.behaviour.evidence.md            |  420 +++
     .../build/round-1.evidence.md                      | 3285 ++++++++++++++++++++
     .../303-held-build-continues/build/round-1.files   |   15 +
    ...
    </persisted-output>

### Call 3

Command:
    git show 381efc88f32c429191180b1c89f9840f2b52a3c0 --stat && git show 381efc88f32c429191180b1c89f9840f2b52a3c0 -- tests/test_modules.py && git show 381efc88f32c429191180b1c89f9840f2b52a3c0:.sdlc/work/309-gate-slot-queue/spec.md
Exit: 0
Output:
    - **Pre-empting a running build gate for a landing.** The intent rules it out. A killed check also wastes its minutes and could leave the tree it was judging dirty.
    - **Urgent as a frontmatter key, a `runs/` file or a `[factory]` setting.** Each is a file in a tree that a builder with Edit, or a change on its own branch, could set for itself.
    - **`URGENT_AFTER` as a config key.** No host has asked for one, and a key means setup, REFERENCE and drift work. It is a constant pinned below `SLOT_WAIT`, and can become a key when someone needs it.
    - **Recounting dependents on every poll.** That walks every worktree's `intent.md` four times a second for each waiter. A dependent opened mid-wait is rare, and the next gate counts it.
    - **A hand gate that takes no ticket.** It would either keep polling the slots directly and jump the queue, which defeats the change, or wait until the queue is empty and starve behind a busy train.
    - **Ordering by dependents before level.** A landing's tip gate holds back the whole train while the base branch moves. The intent puts landings first.

    ## Verification

    Run without a person:
    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_modules.py`: all pass, and no existing test's expected stderr line had to change (R12).
    - `uv run --group dev pytest -q -m portable`: passes, the new portable tests included (CI's Windows job runs these).

    The person's check: on the next day with several builds and a train, at `gate_jobs = 1`:
    - `sdlc.py status` shows a `Gate queue` with the train's tip gate first.
    - A waiting build gate's stderr says its place.
    - `factory.py urgent <id>` moves a build ahead of other builds but not ahead of the landing.
    - The board's strip matches `status`.
    - At the next retrospective, landing gates' `Waited:` figures should be lower than the 2026-11-22 run's 28 minutes behind builds.

### Call 4

Command:
    git show e1aa9e4b8b771b64e45b4d662d9fffa5bf31efb7 -- tests/test_modules.py
Exit: 0
Output:
    +def test_held_step_names_an_approved_run() -> None:
    +    """303 R9: an approving, unreleased hold still waiting says it then builds on its approved
    +    run; once nothing waits, that `/sdlc-factory:build NNN` starts it with no question; a plain or
    +    spent hold reads as 291's."""
    +    sdlc = _load("sdlc_held_step", ROOT / "scripts" / "sdlc.py")
    +    rec = {"id": "008", "stage": "design", "held": ["288"], "waits_on": ["288"],
    +           "held_approves": "build"}  # fmt: skip
    +    assert sdlc.held_step(rec) == "waits on 288 to land, then builds on its approved run"
    +    assert sdlc.held_step({**rec, "waits_on": []}) == (
    +        "/sdlc-factory:build 008 starts its approved run, with no question"
    +    )
    +    assert sdlc.held_step({**rec, "held_approves": "spec", "stage": "plan", "waits_on": []}) == (
    +        "/sdlc-factory:build 008 starts its approved run, with no question"
    +    )
    +    plain = {**rec, "held_approves": None}
    +    assert sdlc.held_step(plain) == "waits on 288 to land, then /sdlc-factory:build 008"
    +    assert sdlc.held_step({**plain, "waits_on": []}) == "/sdlc-factory:build 008"


     def _wait_repo(tmp_path: Path):

### Call 5

Command:
    git log --oneline -8 HEAD && git diff e1aa9e4b~1 HEAD --stat -- tests/test_modules.py scripts/factory_records.py plugins/factory/scripts/factory.py scripts/sdlc.py
Exit: 0
Output:
    bddbcc16 Close 307-retro-figure-gaps
    9f147511 The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads
    f133fc8b Close 305-evidence-leftovers
    c875a188 The evidence check accepts a cd into the session's own checkout, reads a symlinked checkout path, and drops the echoed-exit reader
    2fe5cbf7 File 2026-12-08-6
    82a2237c Close 304-docs-followups
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening
     plugins/factory/scripts/factory.py |  54 ++++++++---
     scripts/factory_records.py         |  89 +++++++++++++++---
     scripts/sdlc.py                    | 182 ++++++++++++++++++++++++++++++-------
     tests/test_modules.py              |  47 ++++++----
     4 files changed, 295 insertions(+), 77 deletions(-)

### Call 6

Command:
    ! grep -n -E '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_modules.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    uv run --group dev pytest -q tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 8.22s

### Call 8

Command:
    git show e1aa9e4b8b771b64e45b4d662d9fffa5bf31efb7:.sdlc/work/303-held-build-continues/spec.md
Exit: 0
Output:
    - **Reading every existing hold as an approval.** The holds made since 291 were answered to a question saying "starts no agent". Reading them as approving would spend paid runs nobody approved. They stay plain (R4).
    - **Hashing the question text as the record of the run.** The question changes between hold and release for reasons that aren't the run: the spec clause goes once `write-spec` runs, and the waits clause goes once they land. The digest is ov
    - **Storing the approval in `intent.md`'s frontmatter.** It would be committed with the change and would add a frontmatter key a host reads (Always Tier 2 on its own). Agents run in that tree. `runs/held.md` is already the hold's record, an
    - **A skill-side loop to wait for the close.** Bash loops can't be covered by an `allowed-tools` rule. `hold --wait` follows `park --wait`'s shape.
    - **Having `sdlc.py close` report released holds.** Core would have to judge factory approvals. `status` and the board already show a released hold after any close, by hand or by train.
    - **Approving the build behind a spec drafted after the hold.** It would build on a spec no one read, which only autopilot may do.

    ## Verification

    Run from the change's worktree:

    ```bash
    ./check.sh
    uv run --group dev pytest -q tests/test_factory.py tests/test_land.py tests/test_train.py tests/test_modules.py tests/test_skills.py -n auto
    uv run --group dev pytest -q -m portable
    ```

    Healthy output: ruff and the formatter report nothing, pytest is all green (the new tests named in R1–R13 among them), and `claude plugin validate --strict` passes.

    The person's own check, a paid run: in a supervisor session, hold a small change on an open one with `yes, build once <n> land`. See `/sdlc:status` read `waits on <n> to land, then builds on its approved run`. Land the waited-on change with

