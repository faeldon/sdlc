Both kept changes are in, and all seven `checks.md` sections pass. This round only touched prose and checks. The work is still uncommitted, with `HEAD` at `856d6961`.

- **C1 (code), fixed:** a landing under pick 2 now gets its step however recently the change was touched. That covers a factory change under Ready, so the report says land now or wait. I exempted every pick 2 landing, as the arbiter's note suggested, so a change shipped moments ago also gets its `/sdlc:close` step, with or without the factory. The new wording doesn't name the factory.
  - The exemption is in Step 1 and Step 3 of `SKILL.md`, and in `factory.md`'s landing section. *The order of picks* in `checks.md` now requires all three.
  - `docs/REFERENCE.md` described the same rule without landings, so I corrected it too.
- **C2 (test), fixed:** *The docs* now joins `AGENTS.md`'s lines before searching for `■ Factory: enabled`, so a rewrap can't fail it.

**What I broke to prove the checks**
- **C1 (R11, R12, R15):** I took the exemption out of Step 3, and *The order of picks* failed. I didn't break the Step 1 and `factory.md` wording separately.
- **C2 (R18):** I split the phrase across two lines in `AGENTS.md`, and *The docs* still passed.

I put both files back before the final runs.

`plan.md` is unchanged and I left no `notes.md`. I raised no decisions, and the three steps for the maintainer from round 1 still stand. I didn't rerun the whole suite; the round's gate covers that.

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py accept 524
$ uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_prompt_paths.py
```
