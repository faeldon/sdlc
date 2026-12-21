VERDICT: PASS

## Notes
- NIT: skills/ship/SKILL.md:153: the edited line is far longer than the lines around it. Re-wrap it. {docs S low}
- NIT: plugins/factory/README.md:204: the reflowed lines are short and ragged. Re-wrap them. {docs S low}
- Done well:
  - `docs/REFERENCE.md` says what `SDLC_BASE` is. It also covers how the factory passes it (`accept --base`, refused unless the commit is an ancestor of `HEAD`), that the variable is unset when no base is found, and that a `merge-base` check is warned about and still runs.
  - `builder.md` gives one example, a way to try a check by hand, and the reason to keep the quotes.
  - The ship skill and the factory README both mention the warnings.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I also read `intent.md`, the round-1 docs review, and the diffs of REFERENCE.md, the factory README, `builder.md`, `approve.md` and the ship skill, from `722da0b...HEAD`.
- Commands run: `git diff --stat` and `git diff` over that range, and a grep for `SDLC_BASE` and `CHECK_BASE` in the docs.
- Not checked: I did not read the code in `sdlc.py`, `factory.py` or `landing.py`. The docs' claims about `warnings` and the `--base` refusal rest on the diffs, and I didn't confirm them against the code.
- Round 1 already passed these docs. The rebase added no new doc changes.
