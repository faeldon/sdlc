DECISION: READY

**Why:** The diff touches only `tests/` and the change's own folder. Both reviewers passed round 1, and the round gate passed on attempt 2 after two small fixes. All of R1–R26 are built, and the builder's report records mutations M1–M37 as R27 asks. R28 and R29 are in `checks.md`, and R29 diffs from `"$SDLC_BASE"` as the person's revision R1 asked.

**Open items:** None. Both reviewers' round-1 verdicts are PASS with no unresolved CHANGE.

**Decisions to confirm**
- SETTLED: D1: R28 itself requires every command to pass the factory's read-only list. The list refuses a line ending in `&&`, and `checks.md` runs under `set -e`, so one search per line fails the check the same way a joined list would. The spec and the person's R28 revision answer it; only the layout differs, and nothing about scope, policy or cost changes.

D2 is a `finding` line, not a default. It is shown below and needs no decision.

**What the person should see at the landing**
- SHOWN: D2: five of R20's absent-text searches (`("_step_shape", True)` and the others) never matched at the base, so they can never fail. — The R28 `def` searches still hold the cover, and the only loss is that a returning cross would go unnoticed.
- SHOWN: The reviewers ran no mutation and did not read the full evidence record or every diff; they read the builder's report of M1–M37. — Treat the proof that each new test fails without its rule as the builder's own record.
- SHOWN: `.sdlc/retros/2027-01-01.md:682` still names the renamed `test_the_loop_runs_a_pairs_steps_in_one_group`. — It is a committed dated record, so it was left unchanged on purpose.

**A check only the person runs**
- PERSON: After landing, rebuild the suite record on an idle machine (`uv run --group dev python tests/suite_tally.py build`) and read `uv run --quiet --script .sdlc/suite-cost.py times`. — The expected saving is about 433 worker seconds less the roughly 13 s that `moved-base` and `rebased` keep driven. Only the person can run it.

**For the person at ship:** Start with `tests/test_train_marshal.py` (R1, R3, R5) and `tests/test_train_gate.py` (R8, R12). Then read `checks.md`, whose two sections first run at the landing's `accept`. No published interface is touched. `git diff --quiet -- scripts plugins` exits 0.

- IMPACT: none — only tests changed, so nothing anyone receives is different.

`notes.md` does not exist, so there are no undone items to dispose of.
