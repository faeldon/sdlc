# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0b23d96b-129e-4466-a154-ce3293ef18ac
Task: train-resolve

### Call 1

Command:
    grep -nE '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_board.py; git show e1aa9e4b8b771b64e45b4d662d9fffa5bf31efb7 --stat && git show 381efc88f32c429191180b1c89f9840f2b52a3c0 --stat
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    2 +
     .../309-gate-slot-queue/runs/reviewer-ui.sessions  |    2 +
     .../309-gate-slot-queue/runs/reviewer-ux.sessions  |    2 +
     .sdlc/work/309-gate-slot-queue/runs/spec-draft.md  |  174 ++
     .../309-gate-slot-queue/runs/spec-questions.md     |   13 +
     .../309-gate-slot-queue/runs/spec-writer.sessions  |    1 +
     .sdlc/work/309-gate-slot-queue/runs/step.md        |    6 +
     .sdlc/work/309-gate-slot-queue/spec.md             |  174 ++
     AGENTS.md                                          |   13 +-
     docs/REFERENCE.md                                  |    6 +-
     plugins/factory/README.md                          |   24 +
     plugins/factory/scripts/factory.py                 |  304 ++-
     scripts/board.html                                 |   21 +
     scripts/board.py                                   |    5 +-
     scripts/factory_records.py                         |   64 +
     scripts/sdlc.py                                    |  214 +-
     tests/test_board.py                                |   32 +
     tests/test_gate_queue.py                           |  602 +++++
     tests/test_hand_gate.py                            |  147 ++
     60 files changed, 7656 insertions(+), 30 deletions(-)

### Call 2

Command:
    git show e1aa9e4b8b771b64e45b4d662d9fffa5bf31efb7 -- tests/test_board.py scripts/board.py && git show 381efc88f32c429191180b1c89f9840f2b52a3c0 -- tests/test_board.py scripts/board.py scripts/board.html
Exit: 0
Output:
    +    dead[1].write_text("", encoding="utf-8")
    +    tickets = [factory._take_ticket(common, "001-reopen-drafts", "normal", 1),
    +               factory._take_ticket(common, "002-draft-history", "land", 0)]  # fmt: skip
    +    try:
    +        before = sorted(p.name for p in common.glob("sdlc-factory-gate-*"))
    +        queue = board.state(repo)["gate_queue"]
    +        assert [(q["change"], q["level"], q["dependents"]) for q in queue] == [
    +            ("002-draft-history", "land", 0),
    +            ("001-reopen-drafts", "normal", 1),
    +        ], queue
    +        shown = [(q["change"], q["level"]) for q in sdlc.gate_queue(repo)]
    +        assert [(q["change"], q["level"]) for q in queue] == shown, "the list status shows"
    +        assert sorted(p.name for p in common.glob("sdlc-factory-gate-*")) == before
    +    finally:
    +        for token, fd in tickets:
    +            factory._drop_ticket(common, token, fd)
    +    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    +    strip = re.search(r"function gateQueue\(q\) \{(.*?)\n\}", page, re.S)
    +    assert strip and "h(" in strip.group(1) and "HTML" not in strip.group(1), "drawn by h()"
    +    assert "st.gate_queue" in page

### Call 3

Command:
    uv run --group dev pytest -q tests/test_board.py -k "test_an_approving_hold_names_its_run_on_status_and_the_board or test_the_board_shows_the_gate_queue or test_a_held_card_names_its_wait_then_the_build or test_status_records_only_gain_keys"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 422 deselected in 4.28s

### Call 4

Command:
    uv run --group dev ruff check tests/test_board.py && uv run --group dev ruff format --check tests/test_board.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 5

Command:
    ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' tests/test_board.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_board.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......................................................................s [ 16%]
    s.....................................s.sssssss.....................s... [ 33%]
    ...........................s...........................sssssss.......... [ 50%]
    .....sssss.........s.......s......s.....s....s.......................... [ 67%]
    ........................................................................ [ 84%]
    ..................................................................       [100%]
    397 passed, 29 skipped in 183.09s (0:03:03)

