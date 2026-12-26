VERDICT: PASS

I found no Critical or Required findings. I did not run the gate or any `checks.md` section.

- **Wording:** The guide, the `templates/inbox.md` note and `skills/idea/SKILL.md` now say close takes the seed out of the register, in its `Close` commit. The two refusals in `scripts/sdlc.py` say the same, and the strings pinned in `tests/test_bugs.py` match them.
- **Gate clause:** The arbiter and all seven reviewer prompts carry the same extended clause, naming a `Scope: bisect` attempt as the bisect's, which lands nothing. The other agent prompts don't hold the clause, which is right.
- **Landing resolution:** The rebase conflict was only the `docs.process.guide` hash in `.sdlc/setup.json`. Neither side's value fit the merged guide. The recomputed `sha256:ff32fb8356905236` is the right fix, and `land-1.md` explains it.
- **Stale wording:** A grep of `guide`, `templates`, `skills/idea` and `scripts/sdlc.py` finds no remaining "at ship" wording about the register. The "at ship" hits left in `guide/process.md` and `scripts/sdlc.py` are about `impact:`, review and findings, not the register.

## Notes
- Done well: the one-sentence-per-site edits stay in the files' existing wording. The `checks.md` checks collapse whitespace before matching, so a line break can't hide an old phrase.
- The `docs/REFERENCE.md` edit wasn't named in the intent. It fixes the same stale claim, and `plan.md` records it.
- Ran `git diff`, `grep` and `cat` on the change's own files. No tests.
