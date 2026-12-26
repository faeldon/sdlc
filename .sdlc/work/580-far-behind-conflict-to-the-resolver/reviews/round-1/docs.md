VERDICT: PASS

I found no doc that is now false. The stale-lines list was empty.

- `plugins/factory/README.md:194-198` was updated. It now says a far-behind change whose conflict git can't settle stays in the train, and that the landing agent resolves it at its first stack and every reviewer at the run's depth reviews it again.
- `plugins/factory/skills/land/SKILL.md` was updated in two places. The signal line matches the README. Its `train --begin` output description now names `to_resolve` beside `brought_up` and `left_out`.
- `plugins/factory/README.md:303-304` only says a far-behind change is a risk signal, which still holds.
- `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't describe the left-out-for-hand-resolution path.
- `docs/REFERENCE.md:458` and `docs/FEATURES.md:224` say a proposed change's `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`. The new check in `closed_on_base` reads exactly that, so the docs stay true.
- No doc says what `fresh` prints on a conflict, and the message the person sees is unchanged. The new `FRESH_FOR_THE_PERSON` text keeps it.

## Notes
- NIT: plugins/factory/README.md:193-199: docs: the sentence is long and runs "so what git can settle is settled once; one whose conflict… stays… So is what your own `[land] probe` says". "So is" now has no clear antecedent, since the left-out clause it used to attach to is gone. {docs S low}
- Done well: the README, the land skill and the `BEHIND_SAID` string all moved together, and the skill's output description names the new `to_resolve` key.
- Read: AGENTS.md, `plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md`, the diffs of `train.py`, `landing.py` and `factory.py`, and `intent.md`. I grepped `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, the root `README.md` and `docs/FEATURES.md`. I ran no gate or check.
