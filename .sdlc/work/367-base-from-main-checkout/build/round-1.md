A change's worktree can no longer choose which branch's policy it is read against. The factory now always takes the base branch's name from the main checkout's `.sdlc/config.toml`. The new tests and the probe tests pass (42 passed), and ruff is clean. Nothing is committed.

**The fix.** In `plugins/factory/scripts/factory.py`, `_base(root)` now reads `[git] base` from `main_checkout(root)`. It still falls back to `main` and still checks the branch exists. Everything that reads "from the base branch" goes through `_base()`, so the `[land]`, `[review]`, `[machine]`, `[ui]`, `[models]` and gate readers all follow. This is Tier 1 and touches two files, so there is no `plan.md`.

**Callers.** I checked all 44 calls to `_base()` in `factory.py`, `landing.py` and `autopilot.py`; `holding.py` and `parking.py` reach it through `factory.`. Every one means the branch a change lands on, so no caller's meaning changed. `run_probe()` already passed the main checkout; that is now redundant but harmless, and I left it.

**Tests added** (`tests/test_land.py`):
- `test_a_worktree_never_picks_the_base_branch_whose_policy_it_reads`: the change's branch commits its own looser `factory.toml` (`[land] auto = false`, `batch = 1`) and an empty `[review] sensitive`. Its worktree then names that branch as `[git] base`, uncommitted. `_base()`, `_base_factory()`, `load_config()` and `_review_list()` still return main's values. Before the fix it failed with `'own-base' == 'main'`.
- `test_a_worktree_naming_its_own_base_still_gets_the_base_branchs_probe`: a ready change whose worktree names its own branch as base still has `_land_readiness(..., "auto")` refuse it with the base branch's probe. Before the fix the refusal was `None`, because the change's own branch holds no probe. The test re-snapshots after the config edit (`_resnap`), so that edit is not itself the signal.

**Pinned copy.** Core has no copy of `_base()` and no test pins one, so there was no pin to keep true.

**Core's matching gap**, which existed before this change; I left it alone as the intent asks, with an unticked line in `notes.md`:
- Core's policy readers already take the base from the main checkout: `_risk_report()`, `cmd_gate()` and the cases.
- A few readers still take it from whatever checkout they are given: `cmd_context()`'s default base, `setup_uncommitted()` and `analyze()`.
- Of these, `cmd_context()` matters: run from a worktree, it diffs against the base the change's own config names. A change could use that to shrink the list of context docs ship checks.

I also ran the full gate (`factory.py check 367`) and it passed. It ran piped and in the background, though, so it isn't cited below.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py -k "never_picks_the_base_branch or naming_its_own_base_still or probe"
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_land.py
