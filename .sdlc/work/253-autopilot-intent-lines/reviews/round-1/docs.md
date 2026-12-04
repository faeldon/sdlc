VERDICT: PASS

No doc this change touched or left stale now says something false, and none needs a new line.

- `plugins/factory/README.md` (the autopilot section, around line 631) already describes the new `serves:`, `origin:` and heading-number stamping.
- `plugins/factory/agents/intent-writer.md` and `plugins/factory/prompts/autopilot.md` are updated to match.
- `AGENTS.md:353` says autopilot runs `status --json`. That is still true after the diff adds an `outcomes` key.
- `docs/REFERENCE.md:1717` mentions `opened_by: autopilot`, which is unchanged.
- I found no doc that lists the `status --json` keys, so the new `outcomes` key falsifies nothing.

## Notes
- NIT: `plugins/factory/README.md:653`: it names `status --json`'s `direction` as the goal source but not the new `outcomes`. Line 634 says the outcomes come from the goal, which is enough. {docs S low}
- Done well: the README describes the new stamping once, where the intent-opening step is described. The intent-writer's brief and prompt agree with each other and with the README.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (by grep for autopilot, `serves`, `origin`, `opened_by` and `status --json`). I also read the diffs of the factory README, the intent-writer agent, the autopilot prompt and `scripts/sdlc.py`. I did not read `autopilot.py`'s diff or the tests.
