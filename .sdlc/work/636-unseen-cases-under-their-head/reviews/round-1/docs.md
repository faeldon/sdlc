VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:1984: The new text reads "`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's included". That still calls `agent` the one place and then lists seed-spec as included. The intent asks the docs to say `agent` and `seed-spec` are where it runs one, both through `_claude()`. Reword it to: "(`agent`, which runs `claude` for a change's session, and `seed-spec` for a seed's spec draft, both through `_claude()`)". The reworded clause must not say "the one place". Autopilot's agent is also covered if you keep it, as in AGENTS.md.
- CHANGE: [context] plugins/factory/scripts/landing.py:18-21: The module docstring has the same contradiction: "`agent` (the landing tasks included, the one place the factory runs `claude`, a seed's spec draft … and autopilot's … among them …)". Reword it to say the factory runs `claude` only through `_claude()`, from `agent`, `seed-spec` (`cmd_seed_spec()`) and autopilot's (`cmd_autopilot_agent()`). Drop "the one place".

## Notes
- NIT: plugins/factory/README.md:1984: docs {docs S low}. The README sentence is now long and nested. Splitting it would read better, but only if you are in that line already.
- Done well: AGENTS.md's *The factory* paragraph is accurate and names every place that runs a session (`agent`, `cmd_seed_spec()` and `cmd_autopilot_agent()`, each through `_claude()`). The docstring for `unseen_cases()` matches the new behaviour.
- I read the intent, the diffs of AGENTS.md, the factory README and `landing.py`, and grepped README.md, CONTRIBUTING.md and REFERENCE.md for "one place" and session claims. None of those three needed a change. I did not run the tests.
