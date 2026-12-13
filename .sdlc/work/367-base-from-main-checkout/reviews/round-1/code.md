VERDICT: PASS

## Notes

The fix does what the intent asks. `_base()` now reads `[git] base` from `main_checkout(root)`'s `.sdlc/config.toml`, keeping the `main` fallback and the `rev-parse` check. It is the only place the factory scripts read the base's name from disk; the other `.sdlc/config.toml` reads go through `git show <base>:`. I found no caller that means the change's own branch.

- NIT: .sdlc/work/367-base-from-main-checkout/notes.md:28: the open item says a worktree's config could shrink the context docs ship checks, but ship takes `context` from `preflight`, which already passes the main checkout's trunk to `_context_report()`. Only a direct `sdlc.py context` run without `--base` is affected, so ship shouldn't file the item as worded {docs S low}
- The builder's caller list leaves out `run_state.py:513` (`_gate_state()`). That caller also means the base branch, so no code change is needed.

**Done well:** both tests reproduce the hole itself. The change's branch holds looser committed policy and its worktree names that branch as base. The second test re-snapshots after the config edit, so only the probe can cause the refusal.

**What I ran**
- `uv run --group dev pytest -q tests/test_land.py -k "never_picks_the_base_branch or naming_its_own_base_still"`: 3 passed.
- I read the gate record, `build/round-1.gate.md`: PASS, exit 0, `Scope: round`, tree unchanged. Its saved output tail shows no test count. I did not run the gate or the whole suite.
