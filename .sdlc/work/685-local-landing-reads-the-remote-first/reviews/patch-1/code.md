VERDICT: PASS

The round does what D4 asks. A close whose pull changed the deploy or cleanup command the question named is refused before its merge, with nothing landed.

- **Comparison:** `_commands_changed()` reads the two commands at the base before and after the pull. It uses the same `_deploy_plan()`, `_cleanup_plan()` and `_commands()` as `--check` and the run.
- **Scope:** the refusal fires only on `state == "pulled"`, so `--check`, which never pulls, is untouched.
- **Retry:** the base stays pulled after the refusal, so `--check` then names the new command and the next run lands.
- **Messages and docs:** the refusal says what changed, from what to what, and how to proceed (`/sdlc:close --check` again). The REFERENCE.md sentence and the `_landing_refusals()` docstring both name the new refusal.
- **Tests:** the new test is parametrized over deploy and cleanup. It runs `--check`, moves the remote's config, runs the close, and then asserts a refusal that names both commands, nothing in `done` and the worktree kept. It finishes with `--check` again and a landing.
- **Not run:** I ran no test myself. I relied on the builder's evidence and the green gate record.

## Notes
- NIT: scripts/closing.py:1656: `_commands_changed()` always compares the config at the pre-pull local base with the config at the pulled base. `_plans()` names the commands at `c.tip` when the remote tip is already held locally. If the remote's commands were already shown by `--check` that way, the close can refuse once with a stale "didn't name" message. The next `--check` and run then land, so the cost is one extra round trip. {robustness S low}
- Done well: the check reuses the existing plan and command helpers, so there is no second reading of the config. The test goes through the full refuse-then-recheck-then-land path.
