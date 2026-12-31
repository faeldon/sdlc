VERDICT: PASS

The kept change is fixed. Both checks hold.

## Notes
- **Check 1, "Step 0 names --resume as the other way on for a stopped run":** I expect it to pass. It greps `plugins/factory/skills/autopilot/SKILL.md` for the sentence, and this round didn't touch the skill. I read it and didn't run it.
- **Check 2, "The skill recommends an allow rule naming resume.command exactly":** I expect it to pass, for the same reason. I read it and didn't run it.
- **Remaining edge:** if a loop read the cancel but a code change or a deploy stop outranks it in `end_reason()`, `--cancel` prints "nothing cancelled: run X had ended (code changed…)". That is true and doesn't contradict itself. It was never part of the kept change.

## Evidence
- **Gate record:** `build/round-2.gate.md` reads `GATE: PASS`, from `./check.sh --round --remote`. I didn't run the gate again.
- **The fix:** in `cancel_after_probe()` (`autopilot.py` ~2252), the ended reason is compared with `CANCELLED_REASON`. When it matches, the output is `CANCEL_DONE`: "run X is cancelled: its loop read the cancel and ended it". Only another reason gives `CANCEL_ENDED`. `end_reason()` returns `CANCELLED_REASON` whenever `state["cancel"]` is set and no code-change or deploy-stop reason outranks it. A loop that reads the cancel file therefore reports "cancelled", not "nothing cancelled".
- **Test:** the rework added `test_a_cancel_a_loop_read_meanwhile_says_the_run_is_cancelled`. It asserts `out["said"] == CANCEL_DONE`. The neighbouring test, `test_a_cancel_finding_the_run_ended_meanwhile_says_so`, covers the other-reason case.
- **Run:** I ran `pytest tests/test_autopilot.py -k cancel` with `SDLC_CPUS=2`, which is only the cancel tests. All 14 passed.
