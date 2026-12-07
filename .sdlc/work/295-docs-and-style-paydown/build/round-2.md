## Rework report: 295-docs-and-style-paydown, round 2

All three kept changes and the nit are fixed, and every check passes. In my last reply the command I cited had run with other commands joined in front of it, so the record didn't match it. I've rerun it exactly as cited below.

**Kept changes**
- **code, `scripts/sdlc.py:10746`:** the comment now says `/sdlc:update` handles the restart-only case through `update`'s `restart_first`, not `update --installed`'s. I confirmed in the code that `update_report()` is what sets that field.
- **code, the build skill's `open-seed` step:** after its command block, the skill now says the setup command it may run can take minutes, so run it with `run_in_background` and read its JSON when it exits, before carrying on. This step runs the repo's `worktree_setup`, which the factory allows up to 15 minutes.
- **behaviour, the same `open-seed` step:** covered by the fix above.

**Nit**
- **The land skill's two long lines** (about 120 columns, at 108 and 178): the paragraphs holding the new background sentences are rewrapped to 100 columns, with the words checked unchanged. The inline `factory.py cases <NNN> --skip ...` command now starts its own line, which leaves one short line before it.

**Other updates**
- `plan.md` now lists `open-seed` alongside `gate`.
- The background check in `checks.md` now also looks for the `open-seed` sentence.

**Run, as one command**
- `ruff check` and `ruff format --check` on `scripts/sdlc.py`: clean.
- Skills, factory docs, feature map, playbook, evals and update tests: 668 passed.
- `sdlc.py accept 295`: all 5 acceptance checks pass.

No new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_playbook.py tests/test_evals.py tests/test_update.py && uv run --quiet --script scripts/sdlc.py accept 295
