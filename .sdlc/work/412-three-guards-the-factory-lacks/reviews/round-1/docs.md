Status: I've read the diff and the docs it touches. I'm writing the review now.

VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:38: The `open-seed` description lists what the yes checks. It doesn't say that a nit taken in beyond the group is re-checked at the yes (412). The `shown` line at :894 says the same. A clause such as "refusing a nit its drafts take in that another change has since claimed" would cover it. {docs S low}
- NIT: AGENTS.md (the `verdicts` paragraph in the factory section): It lists the state `verdicts` reads and says it decides "from the rounds alone". `run_state.py` now also reads git for the register (`register_problems()`). The module docstring was updated, so this is a pointer-level gap. Add it only if you want the map exact. {docs S low}

Done well:
- The README's `runs/edited.md` entry now covers the `TOLD:` form, which is the new record shape.
- The builder's instructions now say that the register is off-limits and that `entries.md` is the place for entries. The `factory.py` and `run_state.py` docstrings were updated to match.
- The new guards add no commands, keys or paths a host sees. `docs/REFERENCE.md` and `docs/CONTRIBUTING.md` have nothing that is now false.

I read `AGENTS.md` and the factory README's `open-seed`, seed-folder and `runs/edited.md` passages. I also read the diffs of `builder.md`, `factory.py` and `run_state.py`. I ran no commands beyond reads. My first read-only command was refused because the machine's slots stayed short, and I ran it again afterwards. I did not read `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full. I judged them unaffected because the diff touches nothing a host or a contributor reads.
