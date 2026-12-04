# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2ebb2fae-73d4-4313-bd55-5de8d23c4770
Task: land-review

### Call 1

Command:
    cat .sdlc/work/269-landing-ship-args-agree/intent.md; ls .sdlc/work/269-landing-ship-args-agree .sdlc/work/269-landing-ship-args-agree/build; git diff 5e3349cb0ba047e565467729fff56157ee5b7314...HEAD --stat
Exit: 0
Output:
     .../269-landing-ship-args-agree/runs/land-step.md  |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .sdlc/work/269-landing-ship-args-agree/runs/mended |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../269-landing-ship-args-agree/runs/spec-draft.md | 199 +++++++
     .../runs/spec-questions.md                         |  23 +
     .../runs/spec-writer.sessions                      |   1 +
     .../work/269-landing-ship-args-agree/runs/step.md  |   6 +
     .sdlc/work/269-landing-ship-args-agree/spec.md     | 199 +++++++
     docs/CONTRIBUTING.md                               |   4 +-
     plugins/factory/README.md                          |   5 +-
     plugins/factory/scripts/factory.py                 |  18 +-
     plugins/factory/scripts/landing.py                 |   6 +-
     tests/test_factory_decisions.py                    |   2 +-
     tests/test_land.py                                 | 126 ++++-
     37 files changed, 1989 insertions(+), 16 deletions(-)

### Call 2

Command:
    cat .sdlc/work/269-landing-ship-args-agree/spec.md | sed -n 1,120p; git diff 5e3349cb0ba047e565467729fff56157ee5b7314...HEAD -- plugins docs/CONTRIBUTING.md tests/test_factory_decisions.py; cat .sdlc/work/269-landing-ship-args-agree/build/round-1.gate.md | head -20; ls .sdlc/work/269-landing-ship-args-agree/checks.md
Exit: 1
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: af6ecc00af18458d
    Exit: 0
    Seconds: 305.2
    Waited: 2035.7
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ls: .sdlc/work/269-landing-ship-args-agree/checks.md: No such file or directory

### Call 3

Command:
    git diff 5e3349cb0ba047e565467729fff56157ee5b7314...HEAD --name-only -- tests | head; uv run --group dev pytest tests/test_land.py -q -k "pinned or own_script or ship_args or new_required or env" 2>&1 | tail -15
Exit: 0
Output:
    tests/test_factory_decisions.py
    tests/test_land.py
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 120 deselected in 0.28s

### Call 4

Command:
    grep -n "_sdlc(\[" plugins/factory/scripts/*.py | grep -E '"(ship|preflight)"'
Exit: 0
Output:
    plugins/factory/scripts/landing.py:309:    _, pre, out = factory._sdlc(["preflight", folder.name], worktree, pinned=True)
    plugins/factory/scripts/landing.py:1536:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
    plugins/factory/scripts/landing.py:1556:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)

### Call 5

Command:
    git diff 5e3349cb0ba047e565467729fff56157ee5b7314...HEAD -- tests/test_land.py | grep -E "^\+def |needs_uv"; uv run --group dev pytest tests/test_land.py -q 2>&1 | tail -4
Exit: 0
Output:
    +def test_the_factory_names_the_own_script_variable_as_sdlc_does() -> None:
    +def test_a_pinned_sdlc_call_stops_the_own_script_handoff(tmp_path, monkeypatch) -> None:
    +@needs_uv
    +def test_the_landing_pins_every_ship_and_preflight_and_never_close(
    +@needs_uv
    +def test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory(tmp_path, capsys) -> None:
    +def test_every_landing_call_to_an_own_script_command_is_pinned() -> None:
    Command did not complete within its 120s timeout and was moved to the background (ID: b1gwkzz2u). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-269-landing-ship-args-agree/2ebb

### Call 6

Command:
    uv run --group dev pytest tests/test_land.py -q -k "own_script_variable or pinned_sdlc or pins_every or new_flag or every_landing_call" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed, 118 deselected in 5.01s

