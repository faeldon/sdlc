VERDICT: PASS

## Notes

The round changes only prose: two passages of `AGENTS.md`, one comment in `scripts/run_records.py`, and a comment turned into a docstring on `_step_remove_notes()`. No behaviour changed, so no new test is needed.

**R1 is covered by `tests/test_feature_map.py::test_agents_md_architecture_stays_a_map`.**
- The `## Architecture` section is 395 lines at the merge base (`eef6f3ad`) and 395 in the worktree, so 545 adds no net lines.
- On `main` (`5b5d1b36`) the section is 400 lines, so it stays at the limit with 545 added.
- I got the merged figure by that arithmetic. My own three-way merge through shell pipes gave a meaningless result, and I discarded it.
- The builder reports a merged run at 400 that passed, and 404 with the old wording, which failed. I did not rerun that script.

**Gate record (`build/patch-1.gate.md`):** `./check.sh --round`, `Scope: round`, `Verdict: PASS`, `Exit: 0`, 418.2 s, tree unchanged. The part of the output it keeps shows no pytest count, so I have none to quote.

**Checks in `checks.md`:** none greps the text this round moved. The one that reads `AGENTS.md` (Docs) greps the `` `seed` starts it from the ones kept when the seeds were filed `` sentence, which the round didn't touch, so I expect no change in any result. I ran none of them.

**Tests I ran, all passing:**
- `uv run --group dev pytest -q -n 1` on these five tests in `tests/test_feature_map.py`: 5 passed.
  - `test_agents_md_architecture_stays_a_map`
  - `test_agents_md_fits_100_columns`
  - `test_docs_spell_each_constant_as_the_code_does`
  - `test_no_file_names_a_retired_name`
  - `test_no_doc_uses_a_retired_phrasing`
- `uv run --group dev pytest -q -n 1 tests/test_factory_seed.py::test_nothing_else_names_the_notes tests/test_register_lands.py -k "nothing_else or notes"`: 5 passed.

Two earlier search commands exited 75 because the machine's slots stayed short. Later commands ran, and nothing the verdict rests on was left unrun.
