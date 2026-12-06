VERDICT: PASS

I found no failures. With the factory enabled, `status --json` gives `/sdlc-factory:build <id>` as the `command` for each ready seed. The pinning test passes, so `seed_command()` and `cmd_seed()` agree. That covers a single seed, a group, a malformed `Issue:` line and an ignored work folder. A malformed `Issue:` line gets a fix message and an ignored work folder gets `/sdlc:setup`.

## Notes
- This change has no `checks.md`, so there are no acceptance checks to read.
- The gate's record, `build/round-1.gate.md`, is PASS with exit 0. I didn't rerun the suite.
- I didn't run the theme-group or nits rows in a live `status`. The test covers the group rows, and I read the diff for the nits path: it names intent, or `/sdlc:setup` when the work folder is ignored.
- I didn't read the skill and docs rewording. A separate docs reviewer covers it.

## Evidence
$ uv run --group dev pytest -q tests/test_factory_seed.py -k status_names_build
$ uv run --quiet --script scripts/sdlc.py status --json
