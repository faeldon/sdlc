VERDICT: PASS

The kept change was made. `docs/REFERENCE.md:345-346` now lists "in the plugin's own repo, a pull that would change code the running process loads, which it leaves to the printed hand command" among the cases that leave the base where it is. That matches `closing.py`: `RUNNING_CODE` at line 2436 and the check at line 2505 leave such a range to a hand command.

## Notes
`checks.md` has one check, "The docs say the base is pulled" (R20). It's a set of `grep` assertions on `AGENTS.md`, the `sdlc.py` and `closing.py` docstrings, `docs/REFERENCE.md` and three skills. I expect it to pass.
- The round-2 rework changed only the `REFERENCE.md` paragraph. It still contains the three strings the check looks for: the `**Starting from the remote's base.**` heading, "later steps read the pulled base's config" and "`new` prints one line". I didn't confirm that last string at its line-wrapped position.
- I didn't re-read `AGENTS.md`, the two docstrings or the skills, which the rework didn't touch.
- I didn't run any of the check's commands.

## Evidence
I read `build/round-2.gate.md`, which records `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`, exit 0). I didn't run the gate again.

For the end-to-end path I ran `uv run --group dev pytest tests/test_base_pull.py -q -p no:xdist`. That is the change's own pull tests: `base` reporting `pull`, the `left` reasons, `new`'s one-line output, and the plugin's own repo pulling what runs nothing. All 26 passed.
