I shortened the land skill's wording, so with main's copy it now comes to 32,806 bytes, 194 under the 33,000 budget. This branch's own copy is 32,793. I measured the combined size by applying this change's edits to the main checkout's file on disk (32,998 bytes), since you asked for no git commands. The gate on the real combined tree hasn't run yet.

**What was shortened**, all in `plugins/factory/skills/land/SKILL.md` and none of it in lines 519 changed:
- **Side files:** "what it says is part of this skill, as binding as what is written here" is now "it binds as this one does". The rule to read a file again after a context summary is kept, in fewer words.
- **`passed` in `land-check`'s output:** now "true when its `precheck` passed them on the build as it stands".
- **Step 3, checks already passed:** now "`passed` ones need no run here: the train runs them again as stacked".
- **Step 4, released holds:** I dropped the aside "it is what the person said about that change". The instruction to show the line's `id` and `words` before saying the change may start is still there.

Every rule and command is still stated, and the budget itself is unchanged. The existing budget test covers this, so I added no test. `plan.md` still describes the change, and there are no notes or decisions to raise.

R1 is a direction, not a `D` answer, so there is no `- BUILT:` line to write for it.

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py tests/test_nothing_local.py tests/test_modules.py::test_close_keys_are_config_keys
$ python3 -c "import os; n = os.path.getsize('<tmp>/tmp.uhZUgTP68r/SKILL.md'); print(n); assert n <= 33000 - 150"
$ uv run --group dev pytest -q tests/test_factory_loop.py tests/test_holding.py tests/test_land.py -k "the_person_line_is_documented or the_land_skill"
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_deploy.py tests/test_train.py tests/test_holding.py -k "skill or map or feature"
```
