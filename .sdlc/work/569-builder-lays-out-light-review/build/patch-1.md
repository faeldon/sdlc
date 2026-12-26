# Patch round 1 report: 569-builder-lays-out-light-review

Both answers are built, D8 and D9. The full `check` ran green after the last edit, and I ran no git command myself.

## D8: the review panel comes from the base branch

**The change.** A new `_base_panel()` in `factory.py` sets `reviewers` and `[light]` to the base branch's `factory.toml`, the way `[models]` is read.
- `_load_config()` calls it on all three paths: no file in the checkout, a file that won't parse, and a file that reads.
- It warns when the checkout's values differ: `reviewers is read from the base branch's .sdlc/factory.toml: this checkout's reviewers applies once it lands`, and the same for `[light]`.
- Bad values in the checkout's file are still warned of.
- The top-level `rounds` is still read from the checkout. D8 named only `reviewers` and `[light]`.

**The test.** `test_a_change_s_own_factory_toml_never_narrows_its_review_panel` sets a change's own `reviewers = ["code"]` and `[light] reviewers = ["code"]`.
- At light depth, the run still expects `behaviour`.
- At full depth, it still expects every default reviewer.
- `config` warns for both keys.
- With no checkout file, or one that won't parse, the base branch's list still applies.

**Broken run.** I dropped the line that hands the base branch's panel to `cfg`. The test went red on its assertion (`['code', 'docs']`, with no `behaviour`). I put the line back and it passed.

**Other tests.** Eight existing tests set `reviewers` or `[light]` only in the change's checkout, and now commit it on the base branch as well. I moved `_on_base()` into `tests/factory_helpers.py` for this, and it now works when the checkout already holds a copy of the file. The tests:
- `test_factory_depth`: two tests.
- `test_factory_docs`: two tests.
- `test_factory_loop`: three tests. Of these, `test_config_defaults_and_its_warnings` now expects the base branch's reviewers plus the warning, as its `[models]` check does.
- `test_factory_ui`: one test, which now expects the base branch's reviewers.

**Round 2's floor test.** A change's own config can no longer produce a panel without the floor. So the test now checks the D8 case first (`code` stays), then hands `panel_reading()` such a config directly, so the guard stays tested. I proved it again: I broke `lacking`, the test went red on `skipped`, and I restored it.

**Docs.**
- The factory README's list of keys read from the base branch now starts with `reviewers` and `[light]`, and says a change can't narrow its own review panel.
- I removed round 2's README clause about a change's own `factory.toml`, which no longer applies.
- The build `SKILL.md` line about changing reviewers now says the reviewers are the base branch's and the rounds the checkout's. The file is 31,497 bytes, within its 31,500 budget.

`notes.md`'s pre-existing line for this is ticked as built.

## D9: a test for the board's hover text

**The test.** `test_the_review_cell_s_hover_leads_with_what_the_builder_skipped` is marked `@needs_node`, and node ran it rather than skipping it.
- It renders `roundRows` for a build round under way.
- With a skip, the review cell's hover text reads `builder skipped behaviour: only README prose changed · code: CHANGES 2, test: PASS`.
- With no skip, it reads what the reviewers said alone.

**Broken run.** I removed the `builder skipped` prefix in `board.html`. The test went red on its assertion, and passed again once the prefix was restored.

**The person's step.** This round raises no `- PERSON:` line, so the board check is dropped from the person's steps. `decision.md` still holds the old line, since it stays as it is.

## Tests run

- 13 named tests, the ones this patch added or changed plus the budget and label tests: 13 passed.
- `ruff check .` passed, and `ruff format --check .` reports 510 files formatted. Ruff reformatted the new board test once.
- `sdlc.py accept 569`: all six checks passed.
- The full `check`: the remote gate passed, and `claude plugin validate --strict` passed on both plugins.

## plan.md and notes.md

- **plan.md:** a new *Patch round 1* section covers D8 and D9.
- **notes.md:**
  - The D8 line is ticked.
  - Two lines are still open: retro reading `pipeline_counts()` twice, and real `- SKIP REVIEW:` replies for the parser's tests.

- BUILT: D8: `reviewers` and `[light]` are read from the base branch's `.sdlc/factory.toml` (`_base_panel()`), with a warning when the checkout's differ. A test pins that a change's own `factory.toml` can't narrow its review panel at either depth.
- BUILT: D9: a `@needs_node` test in `tests/test_board.py` renders the review cell and pins its hover text, led by `builder skipped <role>: <why>` with skips and unchanged without. The board check is dropped from the person's steps.

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer tests/test_factory_depth.py::test_a_set_light_list_is_kept_at_either_tier tests/test_factory_depth.py::test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name tests/test_factory_docs.py::test_docs_is_never_chosen_in_a_reviewers_list tests/test_factory_docs.py::test_the_round_expects_docs_whatever_the_lists_say tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_factory_loop.py::test_light_is_a_table_checked_like_the_top_level tests/test_factory_loop.py::test_an_answer_no_reviewer_is_called_for_reviews_in_full tests/test_factory_ui.py::test_ui_reviewers_are_never_chosen_and_the_table_is_the_base_branch_s tests/test_board.py::test_the_review_cell_s_hover_leads_with_what_the_builder_skipped tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
$ uv run --group dev pytest -q -p no:xdist tests/test_board.py::test_the_review_cell_s_hover_leads_with_what_the_builder_skipped
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 569
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569
$ grep -rn "are read from the base branch's copy\|change's own .sdlc/factory.toml\|Reviewers are the base branch's" plugins/factory/README.md plugins/factory/skills docs README.md
```
