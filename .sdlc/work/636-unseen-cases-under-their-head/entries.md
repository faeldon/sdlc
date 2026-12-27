# 636-unseen-cases-under-their-head — entries

Retire 2026-12-27-19: taken in by 636-unseen-cases-under-their-head
Retire 2026-12-27-25: taken in by 636-unseen-cases-under-their-head

## [2026-12-27-27] [nit] drop "the one place" from the `claude` sentence

Left undone by 636-unseen-cases-under-their-head, filed as a nit when it landed: docs: [context] plugins/factory/README.md:1984: The new text reads "`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's included". That still calls `agent` the one place and then lists seed-spec as included. The intent asks the docs to say `agent` and `seed-spec` are where it runs one, both through `_claude()`. Reword it to: "(`agent`, which runs `claude` for a change's session, and `seed-spec` for a seed's spec draft, both through `_claude()`)". The reworded clause must not say "the one place". Autopilot's agent is also covered if you keep it, as in AGENTS.md.
See .sdlc/work/636-unseen-cases-under-their-head/notes.md in its commit.

Theme: docs
Paths: plugins/factory/README.md, AGENTS.md
Cost: S
Value: low
Raised by: 636-unseen-cases-under-their-head

## [2026-12-27-28] [nit] drop "the one place" from the module docstring

Left undone by 636-unseen-cases-under-their-head, filed as a nit when it landed: docs: [context] plugins/factory/scripts/landing.py:18-21: The module docstring has the same contradiction: "`agent` (the landing tasks included, the one place the factory runs `claude`, a seed's spec draft … and autopilot's … among them …)". Reword it to say the factory runs `claude` only through `_claude()`, from `agent`, `seed-spec` (`cmd_seed_spec()`) and autopilot's (`cmd_autopilot_agent()`). Drop "the one place".
See .sdlc/work/636-unseen-cases-under-their-head/notes.md in its commit.

Theme: docs
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 636-unseen-cases-under-their-head
