I addressed both kept changes and the code nit from round 1. The named tests pass (559) and lint and format checks are clean.

- **KEPT (ux, `skills/status/SKILL.md:77`):** the skill now says a `held by seed <lead>'s draft` line is not a command to recommend. It says to recommend the lead's line instead, because that line takes the whole draft. The same paragraph now gives the new group rule: two or more open entries, at least one an idea or a bug, leaving out what a draft or an open change already takes.
- **KEPT (docs, `skills/status/SKILL.md:78`):** this is the same paragraph as the ux change. I used the reviewer's wording for the held line, the "no command to recommend" clause and the `status --all` group sentence.
- **Nit (code, `scripts/sdlc.py:8131`):** a nit named on a change's `idea:` or `fixes:` line now counts as taken only when that change isn't dropped. This uses the same `live` set the seed check above it uses. The new test `test_a_nit_on_a_dropped_changes_line_stays_in_its_group` covers it: a nit on an open change's `fixes:` line is left out of the group, and one on a dropped change's `idea:` line stays in. I removed the filter for a moment and saw the test fail as expected (`None` instead of the group command), then put the filter back.

**Other changes**
- The skill-text edit broke `tests/test_skills.py::test_status_reads_next_up_s_two_groups`, which pinned the old "two or more ideas" wording. It now pins the new group sentence and the held-line clause.
- plan.md now lists the skill file and the dropped-change rule with its test.
- Nothing was added to `notes.md`, and I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_skills.py tests/test_factory_seed.py::test_status_names_a_seeds_draft_where_seed_refuses_it
$ uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_skills.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_skills.py
