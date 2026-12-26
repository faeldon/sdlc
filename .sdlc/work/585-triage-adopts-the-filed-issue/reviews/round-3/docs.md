VERDICT: PASS

No doc says anything false after this diff. The `filed` paragraph I asked you to fix last round is now correct.

- The entry decides, and the body's `<!-- sdlc:filed -->` line only adds to it.
- `preflight` reports `filed_unread` with its reason when the register can't be read, or when the change's own issue isn't open in it.
- The ledger sentence covers `open-seed`, autopilot, and a change opened by hand at `start` or its first agent run. Its claim that the filer closing the issue later "lifts nothing" matches the code. `record_own_issue()` is called from `autopilot.py:1367` and `factory.py:13846`, and there is a `filed_unread` path in `landing.py:1683`.

## Notes
- NIT: docs/REFERENCE.md:1390: the `mark-triaged` sentence ("issue), and its parent … It reads only what is committed … so a run") is 144 characters, past the wrap around it. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:1272: the register-table row now says the held-on-itself behaviour that the paragraph below (~1284) says again. Keep the row short and let the paragraph carry it. {docs S low}
- NIT: skills/triage/SKILL.md:231: the "…never labelled `triaged`: its kind's label already keeps it out of `intake`. What it couldn't do it lists under `failed`: rerunning it" line is 122 characters, past the wrap. {docs S low}
- NIT: plugins/factory/README.md:456 and :461, and skills/intent/SKILL.md:358: the reworded `closes:` lines run long (127, 131 and 107 characters). {docs S low}

**Done well:**
- The `filed` and `filed_unread` rules are now stated once in *Issues people file* and pointed to from the factory README.
- The CONTRIBUTING tracker interface (`issue()`, `mark(label=)`, `keep_from`, `seed_body`) matches what the diff adds.
- I raised no new points in docs an earlier round already passed.

I did not re-raise the earlier-settled security points or the `_closes_report` change. Both are code, not docs.

**Read:** the diff of `docs/REFERENCE.md`, `plugins/factory/README.md`, `docs/CONTRIBUTING.md`, `skills/intent/SKILL.md` and `skills/triage/SKILL.md`, plus `decisions.md`. I grepped `sdlc.py`, `factory.py`, `autopilot.py` and `landing.py` for `record_own_issue` and `filed_unread`, and measured line widths. I did not open `AGENTS.md`, `README.md` or the rest of `CONTRIBUTING.md` beyond the diff.
