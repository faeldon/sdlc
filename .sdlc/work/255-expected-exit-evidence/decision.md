DECISION: READY

**Why:** The change does what the intent's Outcome asks. A leading `!` on a cited command, or on a cited part of a chained one, now expects a non-zero exit. A run that exited 0 still fails, and so does a command the record never ran, `!` or not. The code, behaviour and docs reviewers all returned PASS in round 1, the gate record is green, and no finding is open.

**Open items**
- None. The only nits are low-severity docs wording: the brief could say a bare run that exits 2 also satisfies `!` (code reviewer), and README ~304 could say which run the record matches (docs reviewer).

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome names only the `!` form, and the code reviewer agreed with `!` alone. The tests pin the one form, so a second `expect: <n>` syntax isn't needed to meet the Outcome. The `expect: <n>` note can come later as a seed if anyone wants it.

**For the person at ship**
- Look first at `_expected_run()` and `_flipped()` in `plugins/factory/scripts/factory.py`, which change `evidence_problems()`. This is the check that decides whether a builder's evidence stops a run.
- Check that the exit rule is unchanged for citations without `!`, and that an unrun command still fails.
- The diff also carries three taken-in nits, which the code reviewer says it did not judge beyond the gate: the `requirement_items()` heading fix, the `agent_findings()` `nit_paths` cache and the `cmd_ask` docstring reflow.
- No published interface needing approval is touched. The builder and resolver briefs are agent prompts.

- IMPACT: patch — a builder or resolver can now cite an absence check and have the evidence check accept it, so fewer builds stop for proof that was correct. No one holding the previous release has to do anything differently.

**Undone items:** there is no `notes.md`, so there are none to carry.
