I've made all seven docs match the code, and nothing but text changed. The edits are uncommitted, waiting for the landing.

**Plan.** I wrote `plan.md` after reading the code each sentence describes, at base `c7f40854`. The build didn't depart from it.

**Fixes, each checked against the code:**
1. `landing.py` docstring: `_run_check()` is now the one function for the host's check and build, beside `open-seed`'s `_run_setup()` and `shots()` (`[ui] serve`, `[ui] shoot`). The docstring was the only part of the file I touched.
2. `plugins/factory/README.md`: the host-command sentence now names `shots` beside `open-seed`.
3. `docs/REFERENCE.md`, *The machine's share*: only the check and build, agent sessions and the hand gate get `SDLC_CPUS` set. The worktree setup, `[ui] serve` and `[ui] shoot` see it only if the factory's own environment already has it. That matches `child_env()` with no `jobs` in `factory.py`.
4. `.sdlc/config.toml`: the comment now says "the scripts `function-heat.py`'s `FILES` lists" (eight today) instead of "the four scripts". I rewrapped the rest of the comment.
5. `AGENTS.md`: `verdicts`' list of state files now includes the vouched `runs/unrecorded`, read through `evidence_problems()`.
6. `templates/checks.md` and the builder's copy of its note: the landing reruns the checks, through `/sdlc:ship` or, for a factory change, `/sdlc-factory:land`'s `factory.py accept`. A test requires the two to be identical, and they are.
7. `skills/ship/factory.md`: `## Evidence` lists the commands; each one's exit and output tail is in `build/*.evidence.md`.

**The intent's open question (does the template edit need `sdlc.py record`?):** the gate doesn't need it. `drift` only compares templates a host has overridden, and this repo has none. I ran `record` anyway so `.sdlc/setup.json` holds the right hash for `checks.md`; that hash is the only line it changed.

**Tests:** I added no suite tests, since only a revert could break text. Instead `checks.md` has 7 acceptance checks, one per fix, each looking for the new wording and, where it fits, the absence of the old. I didn't run them against the base to watch them fail first. The files that pin these texts passed (1094 tests). The first run failed once: `test_agents_md_fits_100_columns` caught a line I had made too long. I fixed it, and checked every line I changed is 100 characters or fewer.

`notes.md`: nothing left.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_acceptance.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_land.py tests/test_windows.py
$ uv run --quiet --script scripts/sdlc.py accept 314 > /dev/null && uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py && uv run --quiet --script scripts/sdlc.py drift > /dev/null
