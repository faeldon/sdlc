Patch round 1 is done: the land skill is back under its 33,000-byte budget, and `test_retro` now expects `pr.md` as a side file. The full gate passed on GitHub, with nothing edited since.

**The budget.** This worktree's `SKILL.md` was 32,968 bytes, under budget on its own. Stacked on the base the landing gate used, it measured 33,014, so the base's copy adds 46 bytes. It is now 32,926 bytes, about 32,972 when stacked: under the budget by roughly 30 bytes, not much room if the base grows again. I cut words in three places and dropped no rule:
- the `pr.md` pointer in Step 0 now reads `say each; with [git] land = "pr", read pr.md too`;
- in the Step 3 bullet on vouched records, "in the git common dir" is now in brackets and "never read as a verdict" is now "never a verdict";
- the bullet's last sentence now reads "It guards against an agent's Edit and Write tools, not a shell command reaching the git common dir."

**The side-file count.** `test_prose_counts_the_factory_s_skills_where_it_is_in_play` in `tests/test_retro.py` now expects `cases.md`, `pr.md` and `resume.md` for the land skill. It failed before the edit, on `pr.md` as an extra side file, and passes now.

**Tests:** `tests/test_skills.py` (budget test included) and the `test_retro` prose test passed, 641 in all; ruff check and format check are clean.

I changed nothing else and ran no git command; the decision, `spec.md` and `decisions.md` are as they were.

- BUILT: R1: trimmed `plugins/factory/skills/land/SKILL.md` to 32,926 bytes, under its 33,000-byte budget with the base's 46 extra bytes stacked on it, and added `pr.md` to the land skill's side files that `test_prose_counts_the_factory_s_skills_where_it_is_in_play` expects

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_skills.py tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 555
```
