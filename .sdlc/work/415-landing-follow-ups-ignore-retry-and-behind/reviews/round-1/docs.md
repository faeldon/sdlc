VERDICT: PASS

The diff changes `train --begin`. A change past `[land] behind` is now brought up to date before its first stack, and one whose conflict git can't settle is left out. Four docs say so: `docs/REFERENCE.md`, `plugins/factory/README.md`, the land `SKILL.md` and `resolver.md`. None of them still describes the old behaviour. The old text, "`leave one out` rebuilds it on today's base", is gone. The remaining "leave one out" hits are the question's own answer option, and they are still true.

## Notes
- NIT: plugins/factory/README.md:~160: the `[land] behind` sentence now runs long and breaks mid-clause before "So is what your own `[land] probe` says". A short split would read better. {docs S low}
- Done well: the `train --begin` output keys `brought_up` and `left_out` appear in the land `SKILL.md`, where the skill has to say them. `REFERENCE.md` gets the one-clause change to the `[land] behind` default. Details are not repeated across `AGENTS.md`, `REFERENCE.md` and the README.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `intent.md`. I also read the diffs of `docs/REFERENCE.md`, `plugins/factory/README.md`, the land `SKILL.md` and `resolver.md`, and grepped for stale phrasings.
- I did not read `spec.md`, `plan.md`, `decisions.md` or the code diff in full. The code changes to `factory.py` and `landing.py` are covered only by the grep and the `intent.md` summary.
