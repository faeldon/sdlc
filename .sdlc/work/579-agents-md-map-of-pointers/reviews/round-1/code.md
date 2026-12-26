VERDICT: PASS

This is a Tier 1 change (intent only, no spec). I checked it against the intent's Outcome and Constraints.

- **Size:** `## Architecture` is now 296 lines, down from 400. No block runs past 20 lines. The 400-line cap in `test_agents_md_architecture_stays_a_map` is unchanged.
- **Detail moved, not dropped:** I read the docstring additions in `cmd_cases()`, `cmd_seed()`, `cmd_start()`, `_step_deploy()`, `_close_commit()`, `adopt_proposal()`, `cmd_setup_commit()`, `cmd_drop()`, `_passes_report()`, `factory_enabled()` and the `machine_pool.py`, `retro.py` and `board.py` docstrings. Each holds a rule the map no longer states. The one change in `_step_deploy()` swaps a comment for a docstring and has no code change.
- **Code behaviour:** the `scripts/` and `plugins/factory/scripts/` diffs are docstring and comment text only.
- **Pinned phrases:** the Writes-before-a-WAIT, Updates and factory blocks keep the names the tests pin: `UPDATE_CACHE`, `SHIP_MARKER`, `LAND_SHOWN`, `hash-object -w`, `child_env()`, `git_env()`, `SDLC-PROBE:` and each module file. The round-1 gate record shows `./check.sh --round --remote` passing.
- **Out of scope:** `## Invariants the tests enforce` is untouched.
- **Proof of the size target:** the builder's report says a `checks.md` check proves the line and block limits, and that it fails (`lines=400 longest=30`) on the base's AGENTS.md. I didn't run it, since the landing runs it through `accept`.

## Notes
- The intent's open question is still the person's call: retire seed 2026-12-23-15 (the warning about the section nearing its cap) now that there is about 100 lines of headroom?
- **Done well:** the cuts were checked against what the pointers lead to, and each missing detail went into the docstring the map points at. Docstring edits are the only code touched.
- **Ran:** I ran no tests and no gate. I read the diff, the line and block counts, and the gate record.
