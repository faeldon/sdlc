# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a9c93c39-05b4-466b-8640-4fe8c028d27d
Task: review

### Call 1

Command:
    ls .sdlc/work/631-tunes-point-to-each-other .sdlc/work/631-tunes-point-to-each-other/build; cat .sdlc/work/631-tunes-point-to-each-other/build/round-2.gate.md | head -30; sed -n 140,200p plugins/factory/scripts/tuning.py; git diff --stat HEAD~3 2>/dev/null | tail -5
Exit: 0
Stages: 0 0
Output:
            elif top == "effort":
                out += [
                    (f"effort.{k}", cfg["effort"][k], factory.EFFORT_DEFAULTS[k])
                    for k in factory.EFFORT_KEYS
                ]
            elif top == "autopilot":
                out += [(f"autopilot.{k}", auto[k], v) for k, v in ap.CONFIG.items()]
                for table, weights in (
                    ("debt_weights", ap.DEBT_WEIGHTS),
                    ("risk_weights", ap.RISK_WEIGHTS),
                ):
                    out += [(f"autopilot.{table}.{k}", auto[table][k], v) for k, v in weights.items()]
            elif isinstance(default, dict):
                out += [(f"{top}.{k}", cfg[top][k], v) for k, v in default.items()]
            else:
     plugins/factory/skills/tune/SKILL.md               |   12 +-
     skills/retro/SKILL.md                              |   17 +-
     tests/test_factory_tune.py                         |  135 +-
     tests/test_skills.py                               |   24 +-
     118 files changed, 1015 insertions(+), 11006 deletions(-)

### Call 2

Command:
    cat .sdlc/work/631-tunes-point-to-each-other/checks.md; grep -n "FEW\|few" tests/test_factory_tune.py | head -40
Exit: 0
Stages: 0 0
Output:
    [31m[bat error][0m: '.sdlc/work/631-tunes-point-to-each-other/checks.md': No such file or directory (os error 2)
    212:        assert "few" not in row, row
    215:def test_a_figure_over_too_few_changes_says_few(tmp_path: Path, capsys) -> None:
    216:    """R4: a row over fewer than `TUNE_FEW` changes says `few`; one over that many doesn't."""
    217:    assert tuning.TUNE_FEW == 5
    223:    assert (row["n"], row.get("few")) == (4, True), row
    226:    assert row["n"] == 5 and "few" not in row, row
    516:# As `sdlc.py tune` gives them: its rows never carry `few`, only their `n`.
    517:FEW = {"figure": "round checks", "value": 1, "n": tuning.TUNE_FEW - 1, "of": "changes"}
    518:AT_FEW = {"figure": "sensitive hits", "value": 2, "n": tuning.TUNE_FEW, "of": "changes"}
    530:    it as they are, and `measured` while one of them is neither unmeasured nor taken over fewer
    531:    than `TUNE_FEW` changes, which `sdlc.py tune` doesn't mark itself; `sdlc.py tune`
    538:        "commands.check": [MEASURED, FEW],
    539:        "commands.round_check": [FEW, UNMEASURED],
    541:        "review.sensitive": [UNMEASURED, AT_FEW],

### Call 3

Command:
    sed -n 515,570p tests/test_factory_tune.py; grep -n "Approach" -A25 .sdlc/work/631-tunes-point-to-each-other/intent.md | head -60; uv run --group dev pytest tests/test_factory_tune.py -q -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    97-In `tuning.py`, a `core` part: run the `sdlc.py` that `factory.sdlc_path()` gives, `tune`, once,
    98-with `child_env()`, read its JSON, and keep the four keys' `figures` as they are (named by
    99-`CORE_TUNE_KEYS`, a tuple); on any failure, `core` is null and `core_why` says which. Report it
    100-beside `keys`. In the factory's tune skill, Step 4 (and the no-edit stop in Step 1) ends with
    101-`<keys> have figures in sdlc.py tune: run /sdlc:setup tune to see them and propose values.` when
    102-`core` lists any key with a measured row, naming those keys; Step 0 names `core` beside the other
    103-fields. In `skills/retro/SKILL.md`, Step 2's settings bullet gains the factory's keys from the
    104-counts it already holds (slot waits against `machine.slots`, base moves against `land.moves`,
    105-ejections and train sizes against `land.batch`, the share at full depth against `rounds` and
    106-`[light]`), disposition `/sdlc-factory:tune`, only when `prose.factory_skills` is present; Step 3's
    107-Tune disposition names whichever tune owns the key; Step 7's end line names the tunes the
    108-findings need. `tests/test_factory_tune.py` pins `core` (four keys, figures copied, null with a
    109-`why` when `sdlc.py` can't be found or its output won't parse, and no write to `.sdlc/config.toml`);
    110-`tests/test_skills.py` pins the factory skill's end line with its condition and the
    111-retrospective's widened bullet and end line.
    bringing up nodes...
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 6.95s

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py tune 2>&1 | head -c 1500; grep -n "TUNE_FEW" scripts/retro.py plugins/factory/scripts/tuning.py | head
Exit: 0
Stages: 0 0
Output:
    {"window": {"changes": 30, "of": 30, "factory": 30, "by_hand": 0, "first": "598-agents-room-follows-remote-gates", "last": "627-sweep-sees-live-sessions"},
    "keys": [
    {"key": "commands.check", "value": "./check.sh", "default": null, "set": true, "guards_review": true, "figures": [{"figure": "round gate, seconds", "value": {"median": 480.8, "p85": 557.4}, "n": 14, "of": "attempts"}, {"figure": "round gate
    {"key": "commands.round_check", "value": "./check.sh --round", "default": null, "set": true, "guardsplugins/factory/scripts/tuning.py:35:measured row whose `n` is below `TUNE_FEW` carries `"few": true`, a fact about `n` and the one
    plugins/factory/scripts/tuning.py:42:taken over fewer than `TUNE_FEW` changes (`sdlc.py tune` marks no row `few`): read by running
    plugins/factory/scripts/tuning.py:75:TUNE_FEW = 5
    plugins/factory/scripts/tuning.py:165:            and "unmeasured" not in f and isinstance(f.get("n"), int) and f["n"] >= TUNE_FEW
    plugins/factory/scripts/tuning.py:249:    """One figure: its value and the `n` it was taken over, `few` below `TUNE_FEW`; or, with
    plugins/factory/scripts/tuning.py:253:            {"few": True} if n < TUNE_FEW else {}

