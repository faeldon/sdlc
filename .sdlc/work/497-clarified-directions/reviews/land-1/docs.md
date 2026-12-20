VERDICT: PASS

The docs match the diff, and the README, REFERENCE.md and FEATURES.md all describe `tell --clarified` and `instruct --clarified` correctly. I read the code to check them and ran nothing.

- `tell` takes `--clarified` and reads `runs/tell-from.md` (`factory.py:7516`, 7645).
- `instruct --clarified` reads `.sdlc/reports/instruction-from.md` (`factory.py:7681`), and the ledger row carries `clarified_from`, which an older row reads as null (7761).
- The REFERENCE.md lines on refusals match what `_tell_from` checks.
- `tell --to D<n> --clarified` is in the code too: `cmd_tell`'s docstring says the `CLARIFIED_FROM` line goes last in a finding's lines.
- REFERENCE.md's *Instructions about the queue* paragraph lists `clarified_from` among the `status --json` fields and says the text output prints it as `clarified from:`. I didn't run `status --json` to confirm.

I found no CHANGE and no PREEXISTING item. AGENTS.md's one-line mention of `tell` doesn't list how a direction is worded, so nothing in it is false.

## Notes
- NIT: plugins/factory/README.md:~874: the paragraph still wraps oddly after the added text. "…its session hasn't been" is followed by a short line, `session hasn't been`, and then "sent". Reflow it. {docs S low}
- Done well: the rule for how to tell a clarified line is stated in full in REFERENCE.md and the README, and `orienting.md` and FEATURES.md carry short pointers to it.
- Read: the full diff for `docs/`, the factory README and `prompts/orienting.md`; the round-2 docs review; and the `clarified` code in `factory.py`.
