Docs look consistent. One nit: drafts.md line wrap is long.

VERDICT: PASS

## Notes
- NIT: skills/setup/drafts.md:97: the edited line runs well past the file's wrap width (`<repo>` its `auto_merge.repo`, when `auto_merge.offer` isn't null, …) and should be re-wrapped {docs S low}
- Done well: REFERENCE.md, CONTRIBUTING.md (tracker interface and `repo` in `proposal`'s allows shape) and FEATURES.md all carry the same `--repo <owner/name>` contract. The same-repo refusal and the no-commit case are stated once each in the docs. `drafts.md` settles the no-commit case in one place, and Step 6 matches it.
- Read: the diff for docs, scripts and skills, `intent.md`, and a grep of every `allow-auto-merge` mention. I did not read all of `drafts.md` or `SKILL.md`, and ran no commands. docs/PROCESS.md only lists the command name, so it stays true.
