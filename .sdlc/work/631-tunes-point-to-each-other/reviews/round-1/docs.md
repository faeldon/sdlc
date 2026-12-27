VERDICT: PASS

No doc says something false after this diff. The changed docs match the code and the skills.

## Notes
- NIT: docs/FEATURES.md:126: the tune entry is long, and the new clause could be a separate sentence. {docs S low}
- Done well: the pointer text appears once in each doc that needs it. `core` and `core_why` in `plugins/factory/README.md` match the `tuning.py` output keys. REFERENCE.md's *Fitting the settings to your history* section now points both ways. The retro skill's tune bullet, its disposition list and its end line all agree.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, intent.md, and the diffs of FEATURES.md, REFERENCE.md, the factory README and both skills. I grepped for other mentions of `factory.py tune` and `/sdlc:setup tune`. None are made false.
- I didn't read the full `tuning.py` or the tests. I only checked that the output key names in the docs match the code.
