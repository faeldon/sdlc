# 627-sweep-sees-live-sessions — entries

## [2026-12-27-19] [nit] reword "the one place `factory.py` runs a `claude` session" to include `seed-spec`

Left undone by 627-sweep-sees-live-sessions, filed as a nit when it landed: AGENTS.md and the factory README say `agent` is the one place `factory.py` runs a `claude` session, but `seed-spec` (`cmd_seed_spec()`) runs `claude -p` too. That predates this change, so the sentence is left as it was on that point.
See .sdlc/work/627-sweep-sees-live-sessions/notes.md in its commit.

Theme: docs
Paths: AGENTS.md, plugins/factory/README.md
Cost: S
Value: low
Raised by: 627-sweep-sees-live-sessions
