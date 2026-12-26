VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:815: the edit left the `commands.bisect_check` sentence on one very long line (about 150 characters). The rest of the paragraph wraps at about 100. Re-wrap it so `` `commands.bisect_check`, when you set it beside `check`, narrows a factory landing train's bisect: when the tip's `check` is red, each prefix below it that the reuse `` is split across lines like its neighbours.

## Notes
- NIT: docs/REFERENCE.md:812: "every tracked file the landing adds or changes outside them for a term" is hard to read. Something like "and for a term in each tracked file the landing adds or changes outside them" is clearer. {docs S low}
- Done well: the three docs that describe the scan (REFERENCE.md, the factory README and `land/SKILL.md`) agree with the code. The code reads only the terms in `terms.local`, never untracked files, and `defuse` rewrites only change-folder records. The README and SKILL say the builder fixes a hit in the code or docs, which matches the new `_leak_output` text.
- I read the diffs of REFERENCE.md, the factory README, `land/SKILL.md`, `train.py` and `factory.py`, and `intent.md`. I grepped AGENTS.md, README.md and CONTRIBUTING.md for leak-scan and `terms.local` mentions and found nothing else that goes stale. I ran no commands beyond `git diff` and grep.
