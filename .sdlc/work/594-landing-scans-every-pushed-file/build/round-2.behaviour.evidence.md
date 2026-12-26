# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eca9e896-5df2-4255-83ea-18e544475ea6
Task: review

### Call 1

Command:
    ls .sdlc/work/594-landing-scans-every-pushed-file .sdlc/work/594-landing-scans-every-pushed-file/build; cat .sdlc/work/594-landing-scans-every-pushed-file/build/round-2.gate.md | head -30; cat .sdlc/work/594-landing-scans-every-pushed-file/intent.md; cat .sdlc/work/594-landing-scans-every-pushed-file/checks.md; sed -n 805,825p docs/REFERENCE.md; git diff --stat $(git merge-base HEAD main) | tail -20
Exit: 0
Output:
    bisect: when the tip's `check` is red, each prefix below it that the reuse rules don't settle runs
    it in `check`'s place, told the absolute path of the tip's red gate record
    in `SDLC_RED_GATE` and the red attempt's number in `SDLC_RED_ATTEMPT`, its attempt marked
    `Scope: bisect`. It is your contract to run what failed there, or all of `check` when it can't
    tell. Read from the base branch alone, a bisect's pass settles only which change is at fault and
    never lands one: the tip, and the new tip after an ejection, is gated by `check` (or the reuse
    above). `commands.land_remote` and `commands.bisect_remote` are `check` and `bisect_check` run
    somewhere else, as `round_remote` is `round_check`: where a landing's gate would run `check` in
    full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
    would run `bisect_check`, `bisect_remote` runs first, told the same red record; neither runs
     docs/REFERENCE.md                    | 10 +++---
     plugins/factory/README.md            |  8 +++--
     plugins/factory/scripts/factory.py   | 39 ++++++++++++++--------
     plugins/factory/scripts/train.py     | 65 +++++++++++++++++++++++++++++++-----
     plugins/factory/skills/land/SKILL.md |  4 +--
     tests/test_factory_gate.py           |  2 +-
     tests/test_modules.py                |  3 ++
     tests/test_train.py                  | 46 +++++++++++++++++++++++++
     tests/test_train_lifecycle.py        |  4 +--
     9 files changed, 147 insertions(+), 34 deletions(-)

### Call 2

Command:
    grep -n "leak" tests/test_train.py | head -20; uv run --group dev pytest tests/test_train.py -q -k "leak or term" -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Output:
    5401:# A line the repo's leak scan refuses, split so this file holds none.
    5405:def _leaked(tree: Path) -> None:
    5414:def test_a_leak_in_the_folder_is_a_red_landing_gate(tmp_path, capsys, ran) -> None:
    5415:    """484 D6: a line the leak scan refuses, written in the change's folder after its round gate,
    5417:    `check`), with nothing run: the record says `Exit: leak` and names the file and line, never
    5428:    _leaked(tree)
    5432:    assert eject["change"] == tree.name and "(exit leak)" in eject["reason"], eject
    5434:    assert not [r for r in readings if r.get("gate_reused")], "a leak reuses nothing"
    5436:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    5443:def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(tmp_path, capsys) -> None:
    5445:    so a leak in the first change's folder reddens the tip's gate, the bisection finds the first
    5450:    _leaked(aa)
    5485:    assert "(exit leak)" in ejects[0]["reason"], ejects
    5488:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    5496:    read as clean: `pushed_leaks()` gives `UNLISTED`, which reddens the gate."""
    5499:    assert factory.train.pushed_leaks(root) == []
    5501:    assert factory.train.pushed_leaks(root) == [factory.train.UNLISTED]
    ......                                                                   [100%]
    6 passed, 381 deselected in 72.42s (0:01:12)

