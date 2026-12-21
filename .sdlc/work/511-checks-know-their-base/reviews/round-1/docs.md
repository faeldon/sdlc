VERDICT: PASS

## Notes
- NIT: skills/ship/SKILL.md:153: the edited line is now far past the wrapping width of the lines around it. Re-wrap it. {docs S low}
- NIT: plugins/factory/README.md:204: the reflowed lines are short and ragged. Re-wrap them. {docs S low}
- Done well:
  - REFERENCE.md says what `SDLC_BASE` is, how the factory passes it (`accept --base`, refused unless it is an ancestor of `HEAD`), what happens when no base is found, and that a `merge-base` check is warned about and still runs.
  - The builder guidance gives one example, a way to try a check by hand, and a reason to keep the quotes.
  - The ship skill and the factory README both mention the warnings.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I also read `intent.md` and the diffs of REFERENCE.md, the factory README, `builder.md` and the ship skill.
- Commands run: grep for `merge-base` and `SDLC_BASE` across the docs, scripts and guides. No other doc names `merge-base` or describes how a check is run.
- I did not read the code changes in `sdlc.py`, `factory.py` or `landing.py`. The docs' claims about the `warnings` key and the `--base` refusal rest on the diffs and the `SDLC_BASE` docstrings in `sdlc.py`.
