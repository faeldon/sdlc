# Notes

- [x] AGENTS.md and the factory README say `agent` is the one place `factory.py` runs a `claude` → nit: 2026-12-27-19
  session, but `seed-spec` (`cmd_seed_spec()`) runs `claude -p` too. That predates this change,
  so the sentence is left as it was on that point.
- [x] The build skill sits at its 31,500-byte budget (`FACTORY_BUDGETS`): this change trimmed the → dropped: the budget test fails the gate on the next addition, so a later change that adds to the skill finds out itself.
  sweep paragraph to fit, and the next addition there needs a trim or a raised budget.
