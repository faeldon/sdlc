# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ec0cf433-e6af-44c0-bfcf-a9e3620faf14
Task: review

### Call 1

Command:
    cat .sdlc/work/261-build-from-a-seed/build/round-2.gate.md | head -20; git diff main --stat | tail -15; grep -n "no longer an open seed\|another session\|no_longer\|taken" tests/test_factory_seed.py | head -20; grep -n "sdlc-factory:build" docs/FEATURES.md
Exit: 0
Output:
     skills/ship/SKILL.md                  |   8 +-
     skills/ship/fresh.md                  |  17 +-
     tests/prompts/approve-person.txt      |   1 -
     tests/test_autopilot.py               |  30 +-
     tests/test_evidence_record.py         |  58 ---
     tests/test_factory_loop.py            |  99 -----
     tests/test_land.py                    | 159 -------
     tests/test_modules.py                 |   5 +-
     tests/test_prompts.py                 |   6 +-
     tests/test_ship_marker.py             |   5 +-
     tests/test_ship_rounds.py             | 451 -------------------
     tests/test_skills.py                  |  17 -
     29 files changed, 992 insertions(+), 1452 deletions(-)
    134:    if case == "taken":
    166:        ("taken", "", "isn't among"),
    578:def test_open_seed_refuses_a_seed_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    582:    _refusal_case(root, "taken")
    592:    assert code == 1 and "no longer an open seed" in out["refusals"][0], out
    95:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers check
    98:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's se

### Call 2

Command:
    uv run --group dev pytest tests/test_factory_seed.py::test_open_seed_refuses_a_seed_taken_since_shown -q -p no:xdist 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 52.89s

