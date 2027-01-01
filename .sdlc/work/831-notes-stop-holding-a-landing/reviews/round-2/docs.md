VERDICT: PASS

The rework took the notes from the landing commit's message (`commit_notes()`). That didn't change any doc claim. `docs/REFERENCE.md` and `land/SKILL.md` still describe what the code now does: the two kinds of note, only an unchecked one makes a change ask, and the report lists each landed change's `notes`. I found no false line and no missing doc.

## Notes
- NIT: plugins/factory/README.md:183: the `- PERSON:` sentence still runs past the wrapped width, because `The approver files no look for a published interface…` is joined onto the same line. Re-wrap it. {docs S low}
- NIT: plugins/factory/README.md:2116-2117: the `- UNCHECKED:` line still wraps raggedly, and `refused to any process…` is also overlong. {docs S low}
- Done well: `docs/REFERENCE.md` says that a decision written before the unchecked kind holds plain notes alone. The `land` skill's report step now says how to list the loop's `notes`.
- Read: the `docs/REFERENCE.md` and `land/SKILL.md` diffs, the two README passages, and the `train.py` diff's notes functions. I didn't re-read `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` against the diff, because nothing in the rework touches a command, key or path they name.
