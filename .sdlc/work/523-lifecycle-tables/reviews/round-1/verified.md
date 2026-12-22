- KEPT: docs: C1: docs/PROCESS.md:109-111: it says only a change's stage is stored, but the deploy record stores `deploying`, `stopped` or `waiting` in `state`, and only `running` is worked out from the lock
- KEPT: docs: C2: docs/CONTRIBUTING.md:238-239: it says nothing but the stage is stored and no record has a field to hold a state, but the deploy record's `state` field does and `deploy_state()` returns it
- KEPT: docs: C3: AGENTS.md:98-99: it says the tables are the one place a guard is written and no guarded function holds its own list, but `mark-spec`, `write-spec` and `tell` still refuse by stages written inline

## Notes

I read the diffs of the three docs, `intent.md`, `spec.md`, `checks.md` and the code each change names. I ran only `git status`, `git diff`, `grep` and `sed`, no tests and no gate.

- **C1 and C2:** `closing.py` writes `"state": "deploying"` (line 1666) and `"stopped"` (line 1669), and `_stopped()` returns `"waiting"`. `deploy_state()` hands that word back, and only turns it into `running` when the lock is held.
- **C3:**
  - `sdlc.py:3308` refuses `("shipped", "dropped")`.
  - `factory.py:7121` compares with `"plan"`, and `factory.py:7393` with `"build"`.
  - The spec leaves `write-spec` out of the table, and R13 doesn't list `mark-spec` or `tell`. So the code meets the spec, and only the sentence overstates it.
  - `docs/CONTRIBUTING.md`, under *The lifecycle tables*, also says "The step reads its guard from the table and never holds a list of its own". The reworded `AGENTS.md` line should agree with it.
  - C3's proposed wording names only `write-spec` and `tell`. `mark-spec`'s two-stage list is an exception too, so the sentence should cover it, or `mark-spec` should read the table's `closes`.
- **Wording for C1 and C2:** a train member's `landed` and `ejected` are also fields in the train's state file (`member_state()`). The new sentence shouldn't suggest the deploy record is the only record holding such a fact.
