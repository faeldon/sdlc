VERDICT: PASS

## Notes
No nits.

**Done well**
- The new `backticked` case in `tests/test_land.py` makes the change kept last round. It writes the item wrapped in one pair of backticks and asserts it reads the same as the bare one-line item. That covers what the `read_proposals()` docstring promises.
- The rework touched only the test file, so it makes nothing in AGENTS.md, README.md, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` false. No stale lines were named, and none of those docs needs a new line.

**What I read**
- **Change files:** `intent.md` (Tier 1, so there is no `spec.md` or `plan.md`; there is no `decisions.md`), my round 1 review and the first lines of `build/round-2.gate.md`, which records a PASS from `./round-check.sh` (round scope).
- **Diff:** `git status` and `git diff`, including the reworked test.
- **Docs:** AGENTS.md as given in full. I searched README.md, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for `UNDONE` and found no matches, without reading them in full.

I did not run the gate or any tests. That the new case would fail without `factory.unwrapped()` comes from reading the code: a backticked line would not match `UNDONE_START`.
