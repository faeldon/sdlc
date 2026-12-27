# Decisions

- [x] D1 (builder round 1, default): Name the functions behind `agent` rather than a command called `seed-spec`? Going ahead with the functions unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: keep `agent` as the one place and name `cmd_seed_spec()` and `cmd_autopilot_agent()` beneath it, each through `_claude()` — accurate, and covers autopilot too; goes slightly past "nothing else changes"
  - OPTION: write `agent` and `seed-spec`, as the intent asks — matches the intent's words; names a command that doesn't exist and still leaves out autopilot
  - WHY: there is no `seed-spec` subcommand; both sessions are reached through `agent`
  - REASON: spec
- [x] D2 (builder round 1, finding): There is no `seed-spec` command. `factory.py agent --task spec <seed id>` reaches `cmd_seed_spec()` (in `cli_agent`), and autopilot's tasks reach `cmd_autopilot_agent()` the same way. Both call `_claude()`, so "agent is the one place" was already true as a command; what the docs left out is the two functions behind it. The intent missed the autopilot one. → decided: seen
- [x] D3 (behaviour round 1, finding): The reworded docs still call `agent` "the one place" the factory runs `claude`, then list seed-spec and autopilot as included. `AGENTS.md`, the README and `landing.py` all do this. The outcome asked for "`agent` and `seed-spec` are where it runs one". A cleaner wording would drop "the one place" or say "the places". This stops nothing. → decided: seen
- [x] D4 (approver round 1, look): `plugins/factory/README.md:1984`, `plugins/factory/scripts/landing.py:18-21`, `AGENTS.md:333` — the docs say "the one place" and then list the other places. The reviewer asked for a fix and the arbiter kept it, so the person decides whether to accept this as built, file it, or send it back. → decided: fix: drop "the one place" in AGENTS.md, the factory README and landing.py's docstring; say factory.py runs a claude session only through _claude(), reached from agent, which calls cmd_seed_spec() for a seed's spec draft and cmd_autopilot_agent() for autopilot's sessions
  - RISK: low: a misleading sentence in the docs, with no effect on behaviour.
- [x] D5 (approver round 1, blocking): reconsider the approach — R2 has no test the repo can run, and reading kept finding the same fault. → decided: keep as built
  - OPTION: restart — the decision kept, the run started again from the spec on another approach; every round is run again
  - OPTION: keep as built — the build stands as it is; the approach is never reconsidered
  - WHY: the approver's `## Reconsider the approach` section in decision.md says why
