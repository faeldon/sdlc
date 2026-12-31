VERDICT: PASS

No doc says anything false after this diff, and I found nothing the diff adds that a reader needs and can't find.

- The factory README now describes the `unmade` edit check. It covers `land-check`, the landing question, and the refusal by `land`, the train's first step and `land --patched`. It also covers the `fixes_unknown` note, kept across the proposal and the finish.
- `skills/land/SKILL.md` and `pr.md` say the final report names each `fixes_unknown` change.
- `skills/build/patch-round.md` documents `unmade` when a round opens.
- No remaining doc points at the removed `resolve` task or `prompts/resolve.md`. The mentions left (`resolver.md`, the README's `factory.py resolve --continue`) refer to the command or the `train-resolve` task, which both still work.

## Notes
- NIT: plugins/factory/README.md:~279: the new `fixes_unknown` sentence leaves the next line far past the usual wrap width, because it was added without rewrapping. {docs S low}
- Done well: the `unmade` and `fixes_unknown` behaviour is documented once in the README, and the skill files only point to it or state what to report.
- Read: `AGENTS.md`, the intent, the diffs of the factory README and the three skill files, and a grep of every `.md` for `resolve` task and prompt mentions. I did not read `README.md`, `CONTRIBUTING.md` or `REFERENCE.md` in full. The grep found no stale mention of the removed task in them.
