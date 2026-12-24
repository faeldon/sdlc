545 now adds no net lines to `AGENTS.md`'s `## Architecture`. With 545's passages put into main's current file, the section is exactly 400 lines and `test_agents_md_architecture_stays_a_map` passes. I ran no git command and left `spec.md` and `decisions.md` alone.

## What changed (R1)
- **`AGENTS.md`, *The register*:** the design-notes sentence is now "Design notes are never in it", with its two pointers, `FILED_NOTES` and `test_nothing_else_names_the_notes`. To fit, "never read the register" became "never read it" in the next sentence.
- **`AGENTS.md`, *Closing*:** the clause now only points to `_step_remove_notes()`, and still says the cleanup runs only behind the question's yes. "The host's" is dropped before `land_deploy`, since the sentence already calls it the host command.
- **`scripts/run_records.py`:** the comment on `FILED_NOTES` now holds the detail: the notes are never in the register, they move with the change that takes the seed, and they are removed with the entry. It also says only the functions the test lists touch them.
- **`scripts/closing.py`:** `_step_remove_notes()`'s comment is now a docstring. It adds that the notes and `close_cleanup` are all close deletes beyond the change's own folder, worktree and branch.

545's other two passages in the section were already net zero, so I left them. No behaviour changed.

## The check against main
- **How I merged it:** a small script, `/tmp/545-merged-map.py`, replaces 545's four passages in the main checkout's `AGENTS.md`. It then runs main's own copy of the test on the result, along with the 100-column test.
- **Proof it can fail:** with the wording from before this round, the merged section was 404 lines and the test failed on its assertion. With the new wording it is 400 and passes.
- **No room left:** 400 is the limit, so if another change adds a line to the section before 545 lands, the test will fail again.

## Results
- **Named tests:** 239 passed.
- **Acceptance checks:** all 9 passed.
- **Ruff:** the lint and format checks are clean.
- **Full suite:** not rerun this round.

This round sent only R1 and no `D<n>` answer to build, so there is no `- BUILT:` line. D1 and D2 were accepted as built. `plan.md` is unchanged, and I raised no decisions.

## Evidence

```
$ uv run --group dev python /tmp/545-merged-map.py <path-to-clone> <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_nothing_local.py tests/test_register_lands.py tests/test_factory_seed.py -k "feature_map or modules or nothing_local or notes"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 545
```
