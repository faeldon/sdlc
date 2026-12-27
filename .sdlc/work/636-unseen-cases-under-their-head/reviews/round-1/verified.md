- KEPT: docs: C1: plugins/factory/README.md:1984: "`agent`, the one place it runs `claude`" is wrong. `cmd_seed_spec()` and `cmd_autopilot_agent()` each build their own `claude` argv and call `_claude()` themselves. `agent` is not the one place, so the clause needs rewording.
- KEPT: docs: C2: plugins/factory/scripts/landing.py:18-21: same wrong claim in the module docstring. "The one place the factory runs `claude`" is false when the seed-spec and autopilot commands also call `_claude()`. Reword it to say the factory runs `claude` only through `_claude()`.

## Notes
I ran no tests. I read the code with grep and sed, and the uncommitted diff of the README.

`AGENTS.md:333` still says "`factory.py agent` is the one place it runs a `claude` session". The change already edited that file. The builder should check that line says the same thing as the new README and docstring wording.
