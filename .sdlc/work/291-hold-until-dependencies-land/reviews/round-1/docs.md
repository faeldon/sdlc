VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:45: the new paragraph says the hold-first question appears "on a change no builder has started". For a seed it appears whenever anything is waited on, because a seed has no builder yet. This is correct as written, but it would be clearer to add "(a seed always)" {docs S low}.
- Done well:
  - The new `hold` command is in every place a reader looks for the command list: `HELP_ORDER`, the build skill's `allowed-tools`, the Step 2 and Step 3 rules, PROCESS.md's `calls:` list, and the README's `runs/` file table.
  - `runs/held.md` is documented once, in the README's file table, with its writer and its readers named.
  - REFERENCE.md's status and board paragraph states both the waiting text and the ready-to-build text. The code in `held_step()` produces exactly those two strings.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I also read the diffs of docs/PROCESS.md, the factory README and the build SKILL.md.
- Checks run: I searched REFERENCE.md and the factory README for other places that describe `depends_on:` or the command list. I found none that the diff makes false.
- I didn't verify the AGENTS.md rule that no core file other than `factory_records.py` names a record. `HELD` is added to `factory_records.py` alone. `sdlc.py` and `board.py` reach it through `factory_records`, and the spec says `tests/test_modules.py` pins it. I did not run that test.
