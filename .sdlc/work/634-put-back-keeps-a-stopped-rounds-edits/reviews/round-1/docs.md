VERDICT: PASS

REFERENCE.md says only that "A put-back keeps the rounds' code" (line 1876). That is still true. The diff doesn't touch the other docs I was given, or anything they say.

## Notes
- NIT: plugins/factory/README.md:~363: the new put-back text uses "tree" and "`edits`" with no pointer to where the state field is defined. This is fine for a README that names the state elsewhere. {docs S low}
- Done well: the README and `skills/land/resume.md` both state the two outcomes, edits kept or nothing moved. Both name the output's `edits` field and say the refusal lists each path.
- Read: the diff stat, `intent.md`, and the README and `resume.md` diffs. I grepped AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md for put-back and eject statements. I did not read the code diff in `train.py`, so I haven't checked the `edits` output field against the code.
