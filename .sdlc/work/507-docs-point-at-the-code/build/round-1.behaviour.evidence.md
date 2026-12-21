# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e989ae9a-8946-4579-95b0-bbff99233843
Task: review

### Call 1

Command:
    cd .sdlc/work/507-docs-point-at-the-code && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
     AGENTS.md                       | 234 ++++++++--------------------------------
     docs/CONTRIBUTING.md            |   6 ++
     docs/REFERENCE.md               |  10 +-
     plugins/factory/README.md       |  95 ++++++++++++++++
     tests/test_board.py             |  13 +--
     tests/test_factory_decisions.py |   4 +-
     tests/test_factory_docs.py      |  27 +++++
     tests/test_factory_gate.py      |   2 +-
     tests/test_feature_map.py       |  64 +++++++++++
     tests/test_land.py              |   5 +-
     tests/test_machine.py           |   2 +-
     tests/test_metrics.py           |  45 ++++++++
     tests/test_modules.py           |  61 ++++++++---
     tests/test_records_ledger.py    |   8 +-
     tests/test_skills.py            |   8 +-
     15 files changed, 358 insertions(+), 226 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/507-docs-point-at-the-code && uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_agents_md_names_every_state_write tests/test_factory_docs.py::test_the_readme_names_cores_reads_of_the_factory tests/test_factory_docs.py::test_the_readme_names_every_run_record tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.31s

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests -k "architecture_stays_a_map or spell_each_constant or name_every_factory_module or names_every_state_write or names_cores_reads or names_every_run_record or every_wait_and_idle_cause or use_steps_gate_kinds" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 29.89s

### Call 4

Command:
    wc -l AGENTS.md; grep -n "^## \|^\*\*The factory\|^\*\*Autopilot" AGENTS.md | head -40; git diff main -- .claude/CLAUDE.md | wc -l; grep -rnE "core's copy|core's copies|the board's copy|board's pinned copy" tests/*.py | head; head -5 tests/test_board.py
Exit: 0
Output:
         480 AGENTS.md
    8:## What this is
    17:## Nothing public names the agent
    26:## Commands
    46:## Architecture
    351:**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    381:**Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    400:## Invariants the tests enforce
           0
    """The dashboard: `sdlc.py board`, its state, its three routes and the page (075).

    The board reads every open change as `status` does, and a factory run's files through
    `run_records.py`, the one reader both scripts load. It writes nothing, and serves only a
    change's own files.

### Call 5

Command:
    git diff main -U0 -- AGENTS.md | grep '^@@'; git diff main --stat -- '*.py' | grep -v tests/
Exit: 0
Output:
    @@ -355,190 +355,44 @@ settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for int
     plugins/factory/scripts/factory.py | 13 ++------
     scripts/sdlc.py                    |  4 +--
     20 files changed, 222 insertions(+), 232 deletions(-)

### Call 6

Command:
    b=$(git merge-base HEAD main); git diff $b --stat -- '*.py' | grep -v tests/; git diff $b -U0 -- AGENTS.md | grep '^@@'; git diff $b -- plugins/factory/scripts/factory.py scripts/sdlc.py | head -60
Exit: 0
Output:
     11 files changed, 207 insertions(+), 32 deletions(-)
    @@ -355,190 +355,44 @@ settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for int

## Run 2

Session: 3b8c4688-e7c4-4514-bd8a-92bdf5aaec6b
Task: mend
Replaced: 58c57619446636bd

### Call 1

Command:
    uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_agents_md_names_every_state_write tests/test_factory_docs.py::test_the_readme_names_cores_reads_of_the_factory tests/test_factory_docs.py::test_the_readme_names_every_run_record tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts
Exit: 5
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.30s

### Call 2

Command:
    ls .sdlc/work/507-docs-point-at-the-code .sdlc/work/507-docs-point-at-the-code/checks.md 2>&1; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD | tail -20
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 3

Command:
    grep -n "def test_agents_md_architecture_stays_a_map\|def test_docs_spell_each_constant_as_the_code_does\|def test_the_docs_name_every_factory_module\|def test_agents_md_names_every_state_write\|def test_the_readme_names_cores_reads_of_the_factory\|def test_the_readme_names_every_run_record\|def test_reference_names_every_wait_and_idle_cause\|def test_reference_lists_the_use_steps_gate_kinds_and_lead_parts" tests/*.py
Exit: 0
Output:
    tests/test_factory_docs.py:330:def test_the_readme_names_every_run_record() -> None:
    tests/test_feature_map.py:370:def test_agents_md_architecture_stays_a_map() -> None:
    tests/test_feature_map.py:408:def test_docs_spell_each_constant_as_the_code_does() -> None:
    tests/test_metrics.py:2805:def test_reference_names_every_wait_and_idle_cause() -> None:
    tests/test_metrics.py:2822:def test_reference_lists_the_use_steps_gate_kinds_and_lead_parts() -> None:
    tests/test_modules.py:1085:def test_the_docs_name_every_factory_module() -> None:
    tests/test_modules.py:2710:def test_agents_md_names_every_state_write() -> None:
    tests/test_modules.py:2726:def test_the_readme_names_cores_reads_of_the_factory() -> None:

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_agents_md_names_every_state_write tests/test_modules.py::test_the_readme_names_cores_reads_of_the_factory tests/test_factory_docs.py::test_the_readme_names_every_run_record tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 1.70s

### Call 5

Command:
    ls .sdlc/work/507-docs-point-at-the-code; git diff --stat main...HEAD | tail -15
Exit: 0
Output:
    build
    checks.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 6

Command:
    awk '/^## Architecture/{s=NR} /^## Invariants the tests enforce/{print NR-s}' AGENTS.md; grep -rhoE "def (test_seed_commands_are_documented|test_no_doc_says_any_default_escalates|test_land_runs_the_train_unattended|test_the_docs_name_the_landing_probe|test_the_docs_point_to_the_(evidence|parking|holding|machine_pool)_module|test_agents_md_names_every_state_write|test_the_readme_names_cores_reads_of_the_factory)\(" tests | sort | uniq | wc -l; grep -rnE "core's copy|core's copies|the board's copy|board's pinned copy" tests/*.py | wc -l
Exit: 0
Output:
    354
          10
           0

