DECISION: READY

**Why:** Both of the intent's outcomes are built and tested, and all three reviewers in round 1 passed the change with nothing to fix. The gate record shows `./check.sh` passing with exit 0, only the two test files changed, and there is no spec, plan, decision ledger or `notes.md` item left open.

**Open items:** none. The docs reviewer's one nit (AGENTS.md:498 names `subprocess.run` but not `Popen`) is recorded in `findings.md` as `minor`, not as a requested change.

**Decisions to confirm:** none.

**For the person at ship:**
- Look first at `test_gate_land_refuses_a_landing_record_it_didnt_write` in `tests/test_land.py`. It pins the refusal made before the check runs (`factory.py:5763`), which is what the intent's "runs no check" asks for.
- The intent points at "around line 5810", which is the second refusal, made after the run. The behaviour reviewer turned that one off and the new test still passed, so it remains unpinned by this test. The intent's Outcome doesn't ask for it.
- The new test calls `factory.cmd_gate(..., land=True)` in process rather than through the command line.
- No published interface changes, and no script changed.

- IMPACT: none — only tests changed, so nothing anyone using the plugin does or gets is different.
