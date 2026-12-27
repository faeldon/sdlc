I built 626 and left it uncommitted. The final full gate run through `factory.py check 626` ended with `✔ Validation passed`; `build/round-1.gate.md` records its result. On your note, I reran the three commands the script refused, each bare: `accept 626` passed all four checks, and `groom` and `status` ran as below.

## Slices

1. **The groom may theme and rank a bug (R1, R12).** `_groom_refusals()` now lets a bug through when its only changed lines are `retro.RERANK_KEYS` (`Theme:` and `Priority:`). It still refuses a nit, a bug whose words or other lines change, a changed tag, and an entry an open change takes. This works the same on the file register and on GitHub issues.
2. **New facts from `groom` (R2, R3, R4).** Each seed row now carries `theme` and `priority`. The report adds four parts:
   - `themeless`: open ideas and bugs with no theme, that no change takes and that aren't `[building]`, whether or not their code moved;
   - `themes`: each theme word with how many entries hold it, nits' included;
   - `unranked`: seeds in status's *Needs a decision* group with no `Priority:` line, read from the same `next_up()` call status and the board use, each with the milestones that name it;
   - `open_milestones`.

   `groom` still writes nothing.
3. **The status nudge is gone (R10).** I removed `THEMELESS_NUDGE`, its status line and `next_up()`'s `themeless` key. `Themes:` still counts `(no theme)`.
4. **The skill (R5–R9).**
   - `--themes` is gone from the idea skill, along with the `status *` tool rule it alone used. Any other argument starting with `--` is now refused, naming `--retire` and `--groom`.
   - `groom.md` adds a theme column to the table, a `keep` row for an unmoved seed that gets a theme, and a *Needs a decision* table whose priority cell is always left empty.
   - Step 5 writes `Retire` lines first, then `Set … Theme:` / `Set … Priority:`, then `Update` entries.
   - The question that records no edit now offers `edit a row` on both backends, and its preview shows the unranked seeds.
5. **Docs (R11).** REFERENCE.md, the status and bug skills, README, PROCESS.md (the groom node, and `status` dropped from the idea skill's calls) and FEATURES.md now describe the groom's themes and ranking.

**Word count (O7):** `SKILL.md` + `groom.md` went from 3411 + 829 = 4240 words to 3200 + 1025 = 4225, 15 fewer.

## Tests, and how I proved each can fail

- **R1:** I made the bug's pass branch never fire (`and False`). `test_a_groom_sets_a_bugs_theme_and_rank_alone` went red on `assert code == 0`. Separately, I dropped `e["text"]` from `kept()`, and the same test went red on its "bug's words" case.
- **R2:** I dropped `not is_building(e)` from the `themeless` filter. `test_groom_lists_every_themeless_seed` went red on the list.
- **R3:** I dropped the priority filter in `_groom_unranked()`. `test_groom_lists_the_unranked_as_status_does` went red on the listed ids.
- **R4:** I added a `write_groom_record()` call inside `_groom_unranked()`. `test_groom_writes_nothing`, now also asserting the new parts are non-empty, went red on its state comparison.
- **R5:** Proved by the checks.md section `The groom proposes themes`; no broken run needed.
- **R6:** Proved by the checks.md section `The groom never proposes a priority`. I also broke its sentence in `groom.md` and that check failed; that is the exit-1 `accept` run the script saw last.
- **R7:** `test_a_groom_takes_set_and_update_lines_together` passed before I wrote any code, because the script already takes `Set` and `Update` lines together; what this change adds for R7 is Step 5's prose, which checks.md pins. My first break (counting updates only from `plan["update"]`) left the test green, so it proved nothing. Taking `Priority` out of `SETTABLE` turned it red on `assert code == 0`.
- **R8:** I reverted the issues backend's no-edit question to `(yes / no)`. `test_idea_groom_asks_one_question` went red.
- **R9:** I put the `status *` rule back. `test_idea_grants_explore_alone` and `test_every_rule_is_for_a_command_the_skill_runs[sdlc:idea]` went red. I also put `--themes` back in the argument hint, and the check `The themes pass is gone` failed.
- **R10:** I put the `themeless` key back in `next_up()`. `test_status_counts_the_themeless_under_themes` and `test_next_up_is_empty_without_registers` went red.
- **R11:** Proved by the checks.md section `The docs name the groom for themes`; no broken run needed.
- **R12:** The R1 break also turned `test_a_groom_on_issues_sets_a_theme` red on `assert code == 0`.

Every break was put back with Edit and its test went green again.

Other test changes: I deleted `test_idea_themes_leave_out_what_status_lists_as_being_built`, since R2's test now covers it. The anchor in `test_idea_retires_a_nit` moved to `**The seeds against the code**`. I reworked the status test into `test_status_counts_the_themeless_under_themes`. `PREVIEW_NAMES["sdlc:idea"]` now names "the groom's table" instead of `--themes`.

**Named runs:**
- `test_groom.py`, `test_next_up.py`, `test_skills.py`, `test_feature_map.py`, `test_output_checks.py`, `test_status.py`, `test_board.py` and `test_register_github.py` together: 1573 passed, 87 skipped.
- `sdlc.py accept 626` (rerun): all four checks pass, with no warnings.
- `sdlc.py groom` on this repo prints the four new parts: `themeless` holds 2026-12-27-18 and leaves out the seeds open changes take. `themes` holds `register: 1, retro: 1`. `unranked` holds 2026-12-27-17 and 2026-12-27-18, the two seeds status lists under *Needs a decision*. `open_milestones` holds M36 and M34.
- `sdlc.py status` shows `(no theme)  1 (1 idea)` under `Themes:` and no line naming `--themes`.

**`plan.md`:** left as the unfilled scaffold; I wrote no plan. **`notes.md`:** nothing left in it.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_groom.py tests/test_next_up.py tests/test_skills.py tests/test_feature_map.py tests/test_output_checks.py tests/test_status.py tests/test_board.py tests/test_register_github.py
$ uv run --quiet --script scripts/sdlc.py accept 626
$ uv run --group dev ruff check scripts/ tests/
$ uv run --group dev ruff format --check scripts/ tests/
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 626
$ uv run --quiet --script scripts/sdlc.py groom
$ uv run --quiet --script scripts/sdlc.py status
! git grep -n -e "entries, status, next-entry" -e "shared\`: each path two or more" -e "idea --themes" -e "themes pass" -- docs README.md AGENTS.md skills plugins scripts
```
