# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dadbcebe-0b23-40c3-ae0f-150675a163dd
Task: land-review

### Call 1

Command:
    ls .sdlc/work/589-register-moves-to-issues .sdlc/work/589-register-moves-to-issues/build; cat .sdlc/work/589-register-moves-to-issues/intent.md; git diff 2e04c5ee49ef3b863564d499365d3da877b4d281...HEAD --stat
Exit: 0
Output:
     .../work/589-register-moves-to-issues/runs/step.md |    6 +
     .sdlc/work/589-register-moves-to-issues/spec.md    |  177 +
     AGENTS.md                                          |   14 +-
     docs/FEATURES.md                                   |    2 +-
     docs/PROCESS.md                                    |   28 +-
     docs/REFERENCE.md                                  |   26 +-
     scripts/closing.py                                 |   84 +-
     scripts/register_github.py                         |   99 +-
     scripts/run_records.py                             |   28 +-
     scripts/sdlc.py                                    |  395 +-
     skills/setup/SKILL.md                              |   16 +-
     skills/setup/register.md                           |   51 +
     tests/test_factory_seed.py                         |    3 +
     tests/test_modules.py                              |   11 +-
     tests/test_record_lifecycle.py                     |   18 +-
     tests/test_register_github.py                      |    4 +-
     tests/test_register_move.py                        |  561 +++
     tests/test_retro.py                                |    2 +-
     tests/test_skills.py                               |    4 +-
     58 files changed, 7239 insertions(+), 61 deletions(-)

### Call 2

Command:
    D=.sdlc/work/589-register-moves-to-issues; cat $D/checks.md; head -40 $D/build/round-1.gate.md; cat $D/reviews/round-1/behaviour.md; grep -n "register" scripts/sdlc.py | grep -n "add_parser\|def cmd_register" 
Exit: 0
Stages: 0 0
Output:
    ## Notes

    Both checks in `checks.md` should pass. I read them and did not run them. I ran each grep phrase on its own, as a read-only look at the text, and every phrase is present.

    - **Setup asks the move's question:** I expect exit 0.
      - `skills/setup/register.md` holds the `--check` command and `--approved <approves>`.
      - `skills/setup/SKILL.md` holds the `register *)` rule, the `register.md` reference and the "argument `tune` or `register`" wording.
      - `"register"` is not in `READ_ONLY` (0 matches).
    - **The docs name the move:** I expect exit 0.
      - `docs/REFERENCE.md` holds all four phrases: the `/sdlc:setup register` heading line, the `Move the register to GitHub issues` subject, the `sdlc-register-<hex7>` branch through a pull request, and "stay local: the move posts none".
      - `AGENTS.md` holds both the push-contract wording and the register paragraph's wording.

    I did not run the whole suite. The gate record `build/round-1.gate.md` has two passing attempts (`./check.sh --round --remote`). I did not run a real move against GitHub. The tests exercise filing and the commit through the fake `gh` and a

    ## Evidence

    - **Named tests.** `uv run --group dev pytest tests/test_register_move.py -q -n 2` gave 34 passed in 43s, exit 0. That file covers the spec's R1–R14. These are the checks, the refusals, the key, the local move and the stopped-then-rerun mov
    - **End-to-end path.** I ran `sdlc.py register --to github --check` from the change's worktree. It printed the spec's JSON shape: `subject` "Move the register to GitHub issues", `land`, `entries`, `already`, `notes`, `config`, `refusals`, `
    - **Setup skill.** `skills/setup/register.md` runs the check, then the `--approved <approves>` call only after a yes. It holds no WAIT of its own. The refusals and the "question null means a yes already covers it" case are both described.
    168:11858:def cmd_register_move(

### Call 3

Command:
    uv run --group dev pytest tests/test_register_move.py -q -n 2 2>&1 | tail -3; uv run --quiet --script scripts/sdlc.py register --to github --check 2>&1 | head -c 600; echo; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'stay local: the move posts none'; tr -s '[:space:]' ' ' < skills/setup/register.md | grep -cF 'sdlc.py register --to github --approved <approves>'; sed -n '/^READ_ONLY = (/,/^)/p' scripts/sdlc.py | grep -cF '"register"'
Exit: 0
Output:
    34 passed in 15.73s
    {
      "subject": "Move the register to GitHub issues",
      "land": "local",
      "entries": [],
      "already": [],
      "notes": [],
      "config": "",
      "refusals": [
        "run it from the main checkout (<path-to-clone>), not a change's worktree"
      ],
      "question": null,
      "preview": null,
      "approves": null,
      "sha": null
    }

    1
    1
    0

