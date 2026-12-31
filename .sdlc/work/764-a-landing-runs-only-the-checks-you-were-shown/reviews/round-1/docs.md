VERDICT: PASS

The README and the land skill cover the diff's user-visible changes. I found nothing in the docs that the change makes false.

- **Landing:** the changed-checks rule is covered. A change whose `checks.md` differs from what the question showed is left out, with `/sdlc-factory:land <NNN>` as its way on. A batch that approves itself leaves out the same way a change whose checks haven't passed as they stand. The vouched `build/land-<n>.checks.md` reply is covered too.
- **Patch rounds:** the README covers the refusal of a file name holding a line break. It also covers the stop naming a record that won't read, in the `build/patch-<k>.ask.md` entry.
- **Report:** `released_problem` is covered in the landing's final-report paragraph.
- **Land skill:** `SKILL.md`'s `left_out` line now names a change whose acceptance checks differ from what it showed.

## Notes
- NIT: plugins/factory/README.md:44: the `sdlc-factory-land-shown.json` description ("each change's terms as last shown") could also say each entry now holds the `checks_sha()` it showed. {docs S low}
- NIT: plugins/factory/README.md: the read-only list's joined `grep`/`ugrep` `-f` handling is described in no doc. The `read_only_command()` docstring covers it, which is enough. {docs S low}
- **Done well:** the README edits sit where each behaviour is already described, and `SKILL.md` gets one clause. Nothing is repeated across docs.
- **Read:** AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md (by grep for the touched terms), plugins/factory/README.md, `skills/land/SKILL.md`, `intent.md` and the diff. I ran no commands beyond `git`, `grep` and `sed`.
- **Unsure:** I did not read the CONTRIBUTING and REFERENCE sections that describe the read-only list in full. The grep found no mention of the `-f` handling there. If either doc lists the refused `grep` forms, check it.
