DECISION: ESCALATE

**Why:** The code change is sound. `unseen_cases()` now counts a result as seen only under the `Skills' cases` head, and the new test fails against the old code. The docs reviewer's two CHANGE items are still open, though: the README and the `landing.py` docstring say "the one place" and then list the other places. D1 is a default about scope that only the person can settle: it goes past the intent's "nothing else changes" by naming `cmd_autopilot_agent()`, and `seed-spec` is not a command. A kept docs requirement (R2) with no test also stops this run. I read the files and ran no tests.

## Reconsider the approach

R2 has no test the repo can run, and reading kept finding the same fault. The three docs still call `agent` "the one place" the factory runs `claude`, then list the other places inside that sentence. The intent's wording (`agent` and `seed-spec`) is itself inexact, since `seed-spec` is not a command.

The next step I'd take is to rewrite R2. It should say the three docs name each function that calls `_claude()` (`agent`, `cmd_seed_spec()`, `cmd_autopilot_agent()`) and never say "the one place". Then fix the README and the `landing.py` docstring to match, and re-run the docs review once. No model change is needed, and the approach is otherwise fine.

## Open items
- docs: `plugins/factory/README.md:1984` still says `agent` is "the one place it runs `claude`" and lists seed-spec as included. This is a CHANGE, kept by the arbiter (C1).
- docs: the `plugins/factory/scripts/landing.py:18-21` docstring has the same contradiction (C2).
- `AGENTS.md:333` has the same "the one place" wording.

## Decisions to confirm
- ESCALATED: D1: the default names functions (`cmd_seed_spec()`, `cmd_autopilot_agent()`) rather than a `seed-spec` command and adds autopilot. That goes past the intent's scope ("nothing else changes"), so only the person can decide it. The diff also touches the sensitive `landing.py`.
  - OPTION: keep `agent` as the entry point and name `cmd_seed_spec()` and `cmd_autopilot_agent()` beneath it, each through `_claude()`, with "the one place" dropped — accurate and covers autopilot, but wider than the intent.
  - OPTION: write exactly `agent` and `seed-spec` as the intent says — matches its words, but names a command that doesn't exist and leaves out autopilot.
  - WHY: the default was chosen because no `seed-spec` subcommand exists and both sessions are reached through `agent`.

## Every other reason
- ESCALATED: look: `plugins/factory/README.md:1984`, `plugins/factory/scripts/landing.py:18-21`, `AGENTS.md:333` — the docs say "the one place" and then list the other places. The reviewer asked for a fix and the arbiter kept it, so the person decides whether to accept this as built, file it, or send it back.
  - RISK: low: a misleading sentence in the docs, with no effect on behaviour.

## SHOWN
- SHOWN: There is no `seed-spec` command. `factory.py agent --task spec` reaches `cmd_seed_spec()`, and autopilot reaches `cmd_autopilot_agent()`. The intent missed autopilot.
- SHOWN: The full gate passed on the remote mirror, which warned that its Actions budget runs out today.

## For the person at ship
Start with `unseen_cases()` in `plugins/factory/scripts/landing.py` and `test_a_cases_result_is_seen_only_under_its_own_head` in `tests/test_land.py`. Then read the three doc wordings. The change touches no published interface.

- IMPACT: none — an internal filter on the landing's record and doc wording; nothing anyone holding the previous release receives changes.

## Undone items
- UNDONE: docs: [context] plugins/factory/README.md:1984: The new text reads "`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's included". That still calls `agent` the one place and then lists seed-spec as included. The intent asks the docs to say `agent` and `seed-spec` are where it runs one, both through `_claude()`. Reword it to: "(`agent`, which runs `claude` for a change's session, and `seed-spec` for a seed's spec draft, both through `_claude()`)". The reworded clause must not say "the one place". Autopilot's agent is also covered if you keep it, as in AGENTS.md. → nit: plugins/factory/README.md, AGENTS.md: drop "the one place" from the `claude` sentence {docs S low}
- UNDONE: docs: [context] plugins/factory/scripts/landing.py:18-21: The module docstring has the same contradiction: "`agent` (the landing tasks included, the one place the factory runs `claude`, a seed's spec draft … and autopilot's … among them …)". Reword it to say the factory runs `claude` only through `_claude()`, from `agent`, `seed-spec` (`cmd_seed_spec()`) and autopilot's (`cmd_autopilot_agent()`). Drop "the one place". → nit: plugins/factory/scripts/landing.py: drop "the one place" from the module docstring {docs S low}
