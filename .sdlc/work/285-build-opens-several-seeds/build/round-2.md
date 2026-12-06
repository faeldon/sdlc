All three kept changes from round 1 are fixed, and the tests they touch pass. I ran each cited command again, alone and unpiped. I didn't rerun the full gate this round; the script runs it next.

- **behaviour (the `seed` command crashed through the CLI):** confirmed and fixed. Every real `factory.py seed …` call crashed with `AttributeError` whenever any checkout was on an open change's branch, which a real host usually has. My first CLI test passed only because its scratch host had no such worktree. I added `test_seed_runs_through_the_cli_for_one_id_or_several`, which gives the host an open change's worktree first and runs the script as the skill does: a two-id group, a `--discard` of the lead, then a single id. It failed with the reviewer's error, then passed once `main()` only looks up a change's checkout for a single text id. A list of register ids keeps the current checkout, which is what a single seed id ended up with before anyway.
- **docs (factory README):** the passage saying `_run_check()` is the only place the factory runs a host command now names the `open-seed` exception. I put it after "host's command" rather than straight after `(_run_check())` so the sentence still reads, and the next clause now says "each gate holding one of `gate_jobs` slots".
- **docs (`docs/REFERENCE.md`):** after "name or null" it now says `nits` also gives each entry a `taken_by` key, the reviewer's sentence.

Tests run by name: `tests/test_factory_seed.py`, `tests/test_nits.py` and `tests/test_feature_map.py` (75 passed). Because `main()` changed, I also ran `tests/test_factory_agent.py` and `tests/test_factory_gate.py`, which drive `factory.py` through its CLI (214 passed). `ruff check` and `ruff format --check` are clean.

`plan.md` is unchanged and nothing was added to `notes.md`.

The decision from round 1 still stands (reading `worktree_setup` from the base branch's committed config), and I raised none this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py tests/test_feature_map.py
$ uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_gate.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
