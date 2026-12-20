VERDICT: PASS

Both decisions are built as the person answered them.

- **D2:** `.sdlc/deprecations.toml` now has `remove_in = "2.1.0"` for the `older-deploy-record` shim.
- **D4:** `_step_deploy()` in `scripts/closing.py` reads the deploy entry again under `_main_lock()`, in the same block that writes `started`. If the entry is gone, is no longer `deploying`, or already has `started`, it reports `ran: false` with "another close started its deploy". It then writes nothing and runs nothing. When it does go ahead, it builds `started` from the fresh read, not the earlier one.

## Notes
- FINDING: The builder's finding holds. With `remove_in = "2.1.0"`, `/sdlc:release` will refuse the next release, 3.0.0 or 2.1.0, until `older_deploy()` and its shim entry are removed. The person has already decided 2.1.0 (D2), so I raise nothing new. They should expect the refusal.
- Done well: the new test `test_a_deploy_another_close_started_in_the_gap_is_never_run` stages the race by making another close write `started` just after this close's lock is taken and its entry read. It checks the report, that nothing ran, and that the record keeps the other close's `started`.
- I ran no tests or commands. I read the diff, the surrounding code, `decisions.md` and `build/patch-1.md`, and relied on the builder's reported gate run.
