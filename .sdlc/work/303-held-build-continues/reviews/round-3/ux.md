VERDICT: PASS

## Notes

**What was kept and reworked**
- The one change kept last round, the test reviewer's `_run_fields()` test, is made. `test_the_run_fields_are_the_run_start_names` now checks every `RUN_KEYS` value, that `hold` accepts `start`'s digest, and that it refuses it once the sensitive list changes.
- My two settled points are still in the build skill.
- The new user-facing behaviour is D5: when an approving hold doesn't start, `start` uses up the earlier yes before asking. The skill tells the person to show why, say the yes is used up, and say that a no leaves nothing approved. Nothing starts unapproved, and nobody is left stuck.

**Read**
- Both screenshots, at 1280×800 and 390×844.
- `intent.md`, `spec.md`, `decisions.md`, my round 2 review, `build/round-3.md` and `build/round-3.gate.md`.
- In `factory.py`: the release rule, `start`, `hold`, `--release` and `--wait`.
- The build skill, the land skill's report, `held_step()`, the README's hold text and the new test.
- The gate passed on its first attempt. The tail it recorded shows no test count.

**States the screenshots don't show**
- Neither screenshot has a held card, so I judged the waiting, released and plain-hold wording from `held_step()`.
- I judged the dialog, refusals, wait and landing report from the script and skill text. I ran nothing.

**Smaller findings**
1. Running `/sdlc-factory:build NNN` just to check on a hold that is still waiting also uses up the yes, and dismissing the dialog leaves nothing approved. This fits D5's wording and the person is told, but they learn it only after the yes is gone. They can approve again with `yes, build once … land`. The builder has flagged this for ship.
2. `plugins/factory/README.md:65-68` describes the yes being used up only for a released hold that stops. It doesn't mention the still-waiting case above.
3. `landing.py:2020` sets `released_problem` when the released holds can't be read. The train's exit carries only `released`, and the land skill's Step 4 never names the problem, so a failed read can look like "nothing released".
4. `land/SKILL.md:365-366` says the run starts "in the supervisor session waiting on it, or with `/sdlc-factory:build NNN`". It could say to run the command only if that session has ended.

**Done well**
When a held run can't start on its own, the person gets the reason first, then a fresh question whose answer is the only one that counts. An old yes can't start a build after they have since said no.
