I rewrapped the Step 2 paragraph in `plugins/factory/skills/land/SKILL.md` at 100 columns, which was the one kept change. The wording is the same. Its first line, which was one column over, is fixed too.

None of the lines this change adds to the skill now runs past 100 columns. A few quoted lines stay long, the ones starting `> ` that the question is printed from, and none of those was changed. `tests/test_skills.py` checks Step 2's wording, and all 574 of its tests pass. Nothing else changed this round, and nothing is committed.

No new decisions. `- UNTESTABLE: none`

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_skills.py
```
