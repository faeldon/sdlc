# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ae5ab27e-c9cb-42fa-a96f-2caf438f8483
Task: review

### Call 1

Command:
    cd .sdlc/work/412-three-guards-the-factory-lacks && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/412-three-guards-the-factory-lacks && cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -50; cat build/round-1.gate.md | head -30; git log --oneline -5
Exit: 0
Output:
          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
    cf42efcb Retire 2026-12-17-1
    97585f37 Close 406-no-build-after-the-decision-goes-unreviewed
    943341b3 A build made after the approver's decision is never handed back unreviewed
    ed6601db Close 405-landing-honours-the-base-ignore
    34fd6e1d A landing's untracked check honours the base branch's ignore rules

### Call 3

Command:
    ls; cat intent.md; cat spec.md 2>/dev/null | head -120; git status --short | head; git diff --stat HEAD~1 | tail -15
Exit: 0
Output:
    resolver session, note the newest person's-write ledger row for the change; in `session_edits()`,
    when a row was added during the session but `decisions.md` ends with that direction's line gone,
    record a stop naming it. In `verdicts` (or `gate`), when the round's tree changes the register
    relative to the change's base, add a problem naming `.sdlc/work/inbox.md` and `entries.md`. Add the
    rule to `builder.md` beside "never commit".
     M ../../../plugins/factory/README.md
     M ../../../plugins/factory/agents/builder.md
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/scripts/run_state.py
     M ../../../tests/test_factory_edits.py
     M ../../../tests/test_factory_seed.py
    ?? ./
     .sdlc/work/inbox.md                  |  11 ---
     plugins/factory/README.md            |   3 +-
     plugins/factory/agents/builder.md    |   4 +-
     plugins/factory/scripts/factory.py   | 138 ++++++++++++++++++++++++++---------
     plugins/factory/scripts/run_state.py |  29 +++++++-
     tests/test_factory_edits.py          |  85 ++++++++++++++++++++-
     tests/test_factory_seed.py           |  29 ++++++++
     7 files changed, 249 insertions(+), 50 deletions(-)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/412-three-guards-the-factory-lacks && git diff -U0 -- tests | grep -E '^\+def test_' 
Exit: 0
Output:
    +def test_a_builder_that_removes_a_direction_told_mid_session_stops(tmp_path, capsys, monkeypatch):
    +def test_a_direction_left_in_place_or_told_before_stops_nothing(tmp_path, capsys):
    +def test_a_round_that_edits_the_register_stops_before_review(tmp_path, capsys, committed):
    +def test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start(

### Call 5

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 1 tests/test_factory_edits.py tests/test_factory_seed.py -k "mid_session or in_place_or_told or edits_the_register or nit_beyond" 
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 4.03s

