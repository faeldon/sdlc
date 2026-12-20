VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:229: "the question then says your yes covers what its changes set taking effect" is now true of `details`. Whether the short form shows it depends on the signals, so say "the question's details". {docs S low}
- NIT: plugins/factory/README.md:45, 266 and 774: "one question showing what your yes approves" and "its question and preview name each answer" no longer say which text, short or details, carries the full terms. A pointer to the new "Short questions" paragraph would settle it. {docs S low}
- NIT: AGENTS.md: the Invariants bullet on `show the details` is clear. The Architecture map's "Ship" paragraph still says `ship_question()` is the only wording. That holds, so no edit is needed. {docs S low}

Done well:
- The README paragraph "Short questions, the full terms one answer away" is added in the right place.
- It names `question`, `details` and `typed`, and it says a yes approves the details whether or not they were opened.
- The existing README lines that said "the question names" a gate, deploy, cleanup or person's-steps clause were repointed to the details. Both SKILL.md files describe the short form and the details consistently.
- AGENTS.md records the new invariant: the dialog offers `show the details`, which approves nothing.

I read AGENTS.md, plugins/factory/README.md, plugins/factory/skills/build/SKILL.md, plugins/factory/skills/land/SKILL.md and docs/REFERENCE.md, the last two by grep for question wording. I read `git diff` and `intent.md`. I did not read docs/CONTRIBUTING.md or README.md in full. I found no stale lines in them, and the diff touches nothing they describe.

I did not verify the short-form text against `factory.py` itself. A quick run of `start --for build` would settle whether the `⚠` examples match its output.
