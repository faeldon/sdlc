I resolved all three files, removed every marker, and the tests I ran pass. I ran four test files: `test_skills.py`, `test_retro.py`, `test_output_checks.py` and `test_defaults.py`. That was 1251 tests, all green. I did not run the full suite.

**`tests/test_retro.py`**
- The setup `branches` assertion now expects `{"drafts.md", "pull-request.md", "tune.md"}`. 559 side (the base) added `pull-request.md`, and 561 added `tune.md`, so both stay.

**`AGENTS.md`**
- I kept the base's Setup paragraph, with its pull-request wording on `setup-commit`: "proposed where `land` is `"pr"`", the `_record_pr()` pointer, and "never pushes the base branch".
- I appended 561's `/sdlc:setup tune` sentences to it. They say `tune` reads `sdlc.py tune` (`retro.tune()`), proposes nothing, and files seeds by `inbox-commit` before the config.
- I did not take 561's shorter wording of the `setup-commit` details. It says "never pushes" without qualification, which would contradict the base's pull-request path.

**`skills/setup/SKILL.md`**
- **Description and argument-hint:** I used the base's description, including "never pushing the base branch (where git.land is pr…)". I added 561's `tune` clause, and the hint now lists `tune`.
- **Intro:** I kept the base's "base branch or through a pull request (`pull-request.md`)". I did not take 561's "It never pushes", which conflicts with it.
- **Step 0:** I kept the base's `proposal` / `pull-request.md` line. The other sentences are merged, so `uncommitted` is still described.
- **Step 4:** I kept the base's "with `land` `pr`, the JSON's `commits`…" clause and added 561's seeds clause (`and file <ids> as "File <ids>"`).
- **Step 6:** I kept the base's `pr-check` offer and the base's reasons for the refused-commit lines.

The merged file came to 156 lines, and `test_setup_s_skill_stays_under_its_budget` caps it at 150. I trimmed it to exactly 150 by rewording only. I dropped two small items:
- the "since `/sdlc:uninstall` removes only what the record says setup wrote" clause after `--gitignore-line`;
- the pointer to `update --installed` in Step 0 and the Step 6 sentence about when a refresh's commit is printed.

Neither changes behaviour. Both are prose, so check that you're happy to lose them.

I noticed that 561's `AGENTS.md` reword and the base's text were already near the length limit, so any further setup change will hit the 150-line budget again. I left that alone.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_skills.py tests/test_retro.py tests/test_output_checks.py tests/test_defaults.py
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md skills/setup/SKILL.md tests/test_retro.py
```
