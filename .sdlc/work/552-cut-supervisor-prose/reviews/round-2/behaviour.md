VERDICT: PASS

The orienting prompt still reads correctly after the cut, and the build skill is under its budget. The gate record is the round's gate; I did not rerun it.

`$SDLC_BASE` was empty in this session. As a result, the first command's `git diff` ran against the index rather than the base. I reran the same diff against `git merge-base main HEAD` (`$B` in my last command). It gave the same one file: `tests/test_skills.py`. Nothing under `scripts/`, `plugins/factory/scripts/`, `skills/status` or `plugins/factory/skills/land` changed.

- **Hook:** `factory.py instruct --hook` printed nothing, so no instructions are open here. It exited cleanly.
- **Orienting prompt:** `plugins/factory/prompts/orienting.md` has four `##` sections: The goal, The reads, The update and What only this session knows. Its title and its note about the hook are intact. It still names the reads (`status`, `sweep`, `train`, `instruct --list`) and the update layout.
- **Budget change:** the only line removed from `tests/test_skills.py` is the old `FACTORY_BUDGETS = {"sdlc-factory:build": 51_000, …}`. It is now `{"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}`. The build budget was tightened, and the land budget is unchanged.
- **Removed phrase:** `one change or several` now appears 0 times in `plugins/factory/README.md` and `docs/FEATURES.md`.
- **Tests:** 149 passed and 534 were deselected, using the `-k` filter you gave over `tests/test_skills.py` and `tests/test_supervisor.py`. That includes the budget test.
- **Build skill:** `## Step 1 — Show it` is intact. It covers the change's own words, the design notes, and the spec draft in the background. `seed_preview`, `build_preview` and `build_short` are unchanged, since the script isn't in the diff.

## Notes
`checks.md` is read only; I did not run any check in it. I only checked that the prose cut left the commands, headings and budgets that the tests pin. I'd expect any check that greps for the removed phrase `one change or several` to fail, because it is gone from both docs. Any check that greps for the section headings of `orienting.md` should pass.

## Evidence
$ uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook; cat plugins/factory/prompts/orienting.md; git diff --name-only $SDLC_BASE -- tests scripts plugins/factory/scripts skills/status plugins/factory/skills/land; git diff -U0 $SDLC_BASE -- tests/test_skills.py | grep '^-'; grep -nE '^#+ ' plugins/factory/prompts/orienting.md; grep -c 'one change or several' plugins/factory/README.md docs/FEATURES.md
$ uv run --group dev pytest tests/test_skills.py tests/test_supervisor.py -q -p no:cacheprovider -k "supervisor or guards or same_commands or budgets or orienting or hook or wait" 2>&1 | tail -15; git diff main -- plugins/factory/README.md docs/FEATURES.md plugins/factory/skills/build/seed.md plugins/factory/skills/build/SKILL.md; git status --short
$ uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
$ grep -n -A22 '^## Step 1' plugins/factory/skills/build/SKILL.md; grep -n -A30 '^def seed_preview\|^def build_short\|^def build_preview' plugins/factory/scripts/factory.py; grep -n -A3 '^FACTORY_BUDGETS' tests/test_skills.py
$ B=$(git merge-base main HEAD); git diff --name-only $B -- tests scripts plugins/factory/scripts skills/status plugins/factory/skills/land; git status --short | head
