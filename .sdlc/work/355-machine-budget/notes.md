# Notes

- [x] `tests/test_modules.py`'s comment above `SHARED_CHILDREN` still says the check, the build and `claude` take "the share of `gate_jobs`"; it is now a step's share of `[machine] slots`. A comment only: the test it describes is unchanged and passes. → seed: 2026-12-13-13
- [x] Agent sessions hold their slot for the whole session, so the default agents' room is small (4 on a 10-core machine): a landing round's five reviewers no longer all start at once there. Worth measuring after a few runs whether sessions mostly waiting on the model leave the pool idle (the spec's open question). → seed: 2026-12-13-14

- [x] pre-existing: [context] plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode` above `[light]`. → bug: 2026-12-13-15
