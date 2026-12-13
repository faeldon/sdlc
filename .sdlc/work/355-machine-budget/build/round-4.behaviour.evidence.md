# Evidence: reviews/round-4/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 53cd293e-c312-43e0-8080-46cb10819b1b
Task: review

### Call 1

Command:
    ls .sdlc/work/355-machine-budget .sdlc/work/355-machine-budget/build .sdlc/work/355-machine-budget/reviews/* && cat .sdlc/work/355-machine-budget/build/round-4.gate.md; git log --oneline | head -15; git status --short
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/355-machine-budget/
    ?? tests/test_machine.py

### Call 2

Command:
    git diff .sdlc/deprecations.toml .sdlc/factory.toml; grep -n '"version"' .claude-plugin/plugin.json plugins/factory/.claude-plugin/plugin.json; grep -n 'def cmd_release\b\|def _release_refusals\|def shims_due\|def _deprecations\|deprecations.toml\|remove_in' scripts/sdlc.py | head -40; grep -n 'def test_gate_jobs_has' -A40 tests/test_machine.py; grep -rn 'D4\|2\.0\.0' docs/REFERENCE.md plugins/factory/README.md .sdlc/work/355-machine-budget/spec.md plugins/factory/scripts/factory.py | head -20; cat plugins/factory/skills/build/SKILL.md | grep -c .
Exit: 0
Output:
    122-    (10, 1, 7, 1, 2),
    123-    (10, 2, 3, 1, 2),
    124-    (64, 1, 48, 1, 2),
    125-    (64, 2, 24, 1, 2),
    126-]
    127-
    128-
    129-@pytest.mark.portable
    130-@pytest.mark.parametrize(("slots", "jobs", "gate", "agent", "ui"), WEIGHTS)
    131-def test_step_weights_are_the_plugins(slots, jobs, gate, agent, ui) -> None:
    132-    """R3: a pure function of the pool and `gate_jobs`, each weight between 1 and the pool."""
    133-    w = factory.step_weight
    134-    assert w("gate", slots, jobs) == w("accept", slots, jobs) == gate
    135-    assert w("agent", slots, jobs) == agent and w("ui-agent", slots, jobs) == ui
    136-    with pytest.raises(ValueError):
    137-        w("build", slots, jobs)
    138-
    docs/REFERENCE.md:1373:remove_in = "2.0.0"                                # quoted X.Y.Z
    plugins/factory/README.md:550:  by D4`: no longer assumed, shown beside the default that replaced it. A decided line can't be
    781

### Call 3

Command:
    sed -n 1364,1385p docs/REFERENCE.md; sed -n 7480,7510p scripts/sdlc.py; sed -n 7880,7990p scripts/sdlc.py; sed -n 12165,12195p scripts/sdlc.py; grep -rn 'gate-jobs\|2\.0\.0' docs plugins/factory/README.md plugins/factory/scripts .sdlc/work/355-machine-budget/plan.md .sdlc/work/355-machine-budget/notes.md | head
Exit: 0
Output:
                print(f"    nothing to release since {rel['since']}")
            else:
                due = rel.get("due") or {}
                line = f"    since {rel['since']} → {rel['next']} ({rel['bump']})"
                print(f"{line}  /sdlc:release" if due.get("due") else f"{line}  {_not_due(due, a)}")
            # Warned about, never a problem: an overdue shim mustn't fail every change's gate.
            for kind, state in SHIM_STATES.items():
                for s in shims.get(kind, []):
                    print(f"    ⚠  shim {s['name']}{state}: remove in {s['remove_in']} ({s['where']})")
            for c in rel["changes"]:
                landed = "" if c["closed"] else "  (landed, not closed)"
                print(f"    {c['id']}  {c['slug']:<28} {c['impact'] or '?'}{landed}")

        # Left out with no bug open, as Unreleased is with nothing landed.
        bugs = a.get("bugs")
        if bugs and bugs["open"]:
            counts = ", ".join(f"{k} {n}" for k, n in bugs["by_severity"].items())
    docs/REFERENCE.md:1373:remove_in = "2.0.0"                                # quoted X.Y.Z
    plugins/factory/scripts/factory.py:275:    # favour of `[machine] slots` (`.sdlc/deprecations.toml`'s `gate-jobs`), still read.
    .sdlc/work/355-machine-budget/plan.md:37:  `gate-jobs` shim, `remove_in = "1.16.0"` (round 4, D4's answer "a later minor": this change

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py unreleased
Exit: 0
Output:
      "problems": [],
      "missing": null,
      "configure": null,
      "bump": "minor",
      "next": "1.15.0",
      "nothing": false,
      "due": {
        "due": true,
        "why": [
          "5 changes of minor impact or higher"
        ],
        "minor": 5,
        "oldest": 2
      },
      "deprecations": {
        "overdue": [],
        "due": [],
        "unversioned": []
      }
    }

### Call 5

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_deprecations.py -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 50%]
    ........................................................................ [100%]
    144 passed in 33.90s

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 7

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "fixture": "tests/fixtures/board/changes"
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": [
        "gate_jobs is deprecated: [machine] slots sets the machine's budget, and a gate's weight in it is the plugin's; gate_jobs still bounds the gates at once"
      ]
    }

