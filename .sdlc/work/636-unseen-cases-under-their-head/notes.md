# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] docs: [context] plugins/factory/README.md:1984: The new text reads "`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's included". That still calls `agent` the one place and then lists seed-spec as included. The intent asks the docs to say `agent` and `seed-spec` are where it runs one, both through `_claude()`. Reword it to: "(`agent`, which runs `claude` for a change's session, and `seed-spec` for a seed's spec draft, both through `_claude()`)". The reworded clause must not say "the one place". Autopilot's agent is also covered if you keep it, as in AGENTS.md. → nit: 2026-12-27-27
- [x] docs: [context] plugins/factory/scripts/landing.py:18-21: The module docstring has the same contradiction: "`agent` (the landing tasks included, the one place the factory runs `claude`, a seed's spec draft … and autopilot's … among them …)". Reword it to say the factory runs `claude` only through `_claude()`, from `agent`, `seed-spec` (`cmd_seed_spec()`) and autopilot's (`cmd_autopilot_agent()`). Drop "the one place". → nit: 2026-12-27-28
