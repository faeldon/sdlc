VERDICT: PASS

## Notes
- NIT: plugins/factory/scripts/factory.py:~12664: the diff adds a stray blank line before `FRESH_SKIPPED`. It isn't a doc issue. {code cost-S value-low}
- Done well:
  - `docs/REFERENCE.md` (Landing, around line 998), `skills/status/SKILL.md` (both the Landing line and the next-step list) and `plugins/factory/README.md` (the `agent` note) were all updated to match the new behaviour.
  - The once-a-version rule is explained, with the `told` key named.
  - The in-place hook behaviour is already in REFERENCE.md line 628 and AGENTS.md line 290. Those lines say a copy read in place is never checked or told, so they stay true.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, plugins/factory/README.md, skills/status/SKILL.md, intent.md and the diff.
- Not checked: the hook change doesn't appear in the `sdlc.py` diff. It may predate this change, or it may sit in `updates.py`, which isn't in the diff. Either way, the docs already describe the behaviour correctly.
