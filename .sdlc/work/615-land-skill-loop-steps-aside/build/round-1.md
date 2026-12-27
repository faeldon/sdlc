The land skill's **What the loop does** section now lives in its own side file, `plugins/factory/skills/land/steps.md`. This cuts the skill's `SKILL.md` from 32,977 to 25,654 bytes (7,323 fewer). I ran each cited command again on its own, and the full gate passed on the remote. Nothing is committed.

**What changed**
- **`steps.md`**: opens with a short note saying when to read it: the loop's exit JSON or the train's reading names a step, or the person asks what a step does. The note also says the loop takes these steps itself and no command in the file is the session's to run. Below it is the section unchanged, from its opening paragraph through the twelve step bullets (`commit` … `close`).
- **`SKILL.md`**: where the section was, one paragraph now names the twelve steps, says the loop takes each one itself, and points to `steps.md` with the same reading condition. Everything the session acts on stays in `SKILL.md`: the commands it runs (`accept`, `cases`, `train --begin`, `train --run`), how it starts and reports the loop, and the WAIT. I left the skill's side-file paragraph alone: it already says each side file is "named below with the condition that reads it", and the new pointer does that.
- **The budget**: `FACTORY_BUDGETS` still gives the land skill 33,000 bytes.

**Tests changed**
- **`tests/test_skills.py`**: two tests checked for text that moved, `filed_nits` and `Nits taken in:`. They now read those from `steps.md`, and the `filed_nits` check now looks inside the `commit` bullet only. `_land_as_run()`, which rebuilds the skill as a run reads it, now puts `steps.md`'s text back where the section stood.
- **`tests/test_retro.py`**: the land skill's expected side files now include `steps.md`.
- These three were the only failures when I ran the seven test files that read the land skill right after the move (1,839 others passed).

**Proving each requirement can fail.** Every requirement is a move, so each is proved by a check in `checks.md` rather than a suite test. Before the move, `sdlc.py accept 615` failed three of the four checks:
- **The section is in `steps.md`, not `SKILL.md`**: failed before the move, passes now.
- **`SKILL.md` names `steps.md` with the condition for reading it**: failed before, passes now.
- **The skill dropped by at least 7,000 bytes**: failed before, passes now.
- **The budget is unchanged**: passed both times. It is a guard, so only editing the budget would make it fail.

**Named runs:** the four checks passed. The filtered run of `test_skills.py` and `test_retro.py` passed 74 tests, and ruff found no lint or format problems.

**Docs that restate the list:** `git grep` found nothing in `README.md`, `docs/`, the factory README, `prompts/` or `AGENTS.md` that lists the land skill's side files or names the moved section. `docs/FEATURES.md` refers only to `SKILL.md`, which is still right.

**One warning from the gate:** the gate mirror's Actions budget runs out on 2026-12-28, before the month resets. Raising it by $54 would last until then.

- SKIP REVIEW: behaviour: the diff moves skill prose verbatim into a side file and adjusts the tests that read it; no script or behaviour changes.
- UNTESTABLE: none

No `plan.md`, and nothing left in `notes.md`.

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py accept 615
$ uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_retro.py -k "nits or marker or factory_s_skills or land or side_files or budget"
$ uv run --group dev ruff check tests/test_skills.py tests/test_retro.py
$ uv run --group dev ruff format --check tests/test_skills.py tests/test_retro.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 615
```
