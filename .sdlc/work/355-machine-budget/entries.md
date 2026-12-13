# 355-machine-budget — entries

## [2026-12-13-13] [idea] Update the stale `gate_jobs` share comment in tests/test_modules.py

Left undone by 355-machine-budget, carried forward when it landed: `tests/test_modules.py`'s comment above `SHARED_CHILDREN` still says the check, the build and `claude` take "the share of `gate_jobs`"; it is now a step's share of `[machine] slots`. A comment only: the test it describes is unchanged and passes.
See .sdlc/work/355-machine-budget/notes.md in its commit.
Raised 2026-12-13.

## [2026-12-13-14] [idea] Measure whether agents' whole-session slots leave the machine pool idle

Left undone by 355-machine-budget, carried forward when it landed: Agent sessions hold their slot for the whole session, so the default agents' room is small (4 on a 10-core machine): a landing round's five reviewers no longer all start at once there. Worth measuring after a few runs whether sessions mostly waiting on the model leave the pool idle (the spec's open question).
See .sdlc/work/355-machine-budget/notes.md in its commit.
Raised 2026-12-13.

## [2026-12-13-15] [bug] Factory README's config block puts `mode` (and the commented `gate_jobs`) under `[light]`, so a copied block's setting is ignored

Found by the review of 355-machine-budget.
pre-existing: [context] plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode` above `[light]`.

Severity: low
Paths: plugins/factory/README.md
