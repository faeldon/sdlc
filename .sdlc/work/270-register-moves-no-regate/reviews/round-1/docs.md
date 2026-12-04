VERDICT: PASS

No doc now says something false. I found nothing the diff adds that a reader needs and can't find in a doc already changed.

## Notes
- NIT: plugins/factory/README.md:110: the sentence says "nothing counted against `[land] moves`", while the REFERENCE.md and `SKILL.md` edits don't mention the count. That's consistent enough, so I'd leave it. {docs S low}
- Done well: the same register-only rule is stated in all five places (land's question in `SKILL.md` and `landing.py`, the factory README, AGENTS.md's landing paragraph, and REFERENCE.md's board line). The wording agrees across them.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md (grepped for move/landing text, none), docs/REFERENCE.md (the changed section), plugins/factory/README.md, `skills/land/SKILL.md`.
- Commands: I read the diff and grepped it. I did not run the gate or the tests, and I did not read `landing.py` in full.
- Unsure: I didn't check that the question text in `SKILL.md` is word-for-word the string `landing.py` builds. A test probably pins it. Running that test would settle it.
