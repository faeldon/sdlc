VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/factory.py:1746: the section comment still says that with any wait, the question puts the hold first. That is now true only when a wait's `hold` is true (`depends_on`, the same code, or an unread path). {docs S med}
- NIT: plugins/factory/skills/build/SKILL.md:161 and :397: both give the hold rule as `depends_on` or the same code, but a path git couldn't read (`unread`) also holds. The `waits_on()` docstring that line 161 points to does say so. {docs S low}
- NIT: plugins/factory/README.md:49: the measure is listed as same code, layout only or only mentioned. It leaves out "names a symbol the open change leaves untouched", which the skill does list. {docs S low}

**Done well:** the factory README and both paragraphs of the build skill were rewritten in the same change as the rule. They explain `hold.first` for both forms, and the README points to the `waits_on()` docstring for the full rule. The statement at SKILL.md:323 that a waiting Tier 2 seed is offered the hold first still holds, because a `depends_on:` wait always holds.

**Read:**
- `intent.md`, `spec.md`, `plan.md` and `decisions.md`.
- The diff of `factory.py`, the factory README and the build skill.
- `AGENTS.md` in full, as loaded context.
- `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, searched for hold and wait wording rather than read end to end. REFERENCE.md's passage on held changes (around line 866) is still true.
- Greps across the tracked docs and skills for `hold until`, `waits_on` and "hold first".

I found no `CLAUDE.md` or `AGENTS.md` under `plugins/factory/`. I ran no gate or tests.
