VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1036-1038: the edit reflowed the paragraph unevenly. The line "reuses its own earlier green build when a patch round's paths, amended in, are all that changed since and touch no" runs long. {docs S low}
- Done well:
  - The new pointer from the slow gate to `[cases]` names a heading that exists, *Your own skills' cases* at REFERENCE.md:242.
  - The new `skills' cases` entry in FEATURES.md matches what the diff and the AGENTS.md `evals/` paragraph say: free `scope`, an ask before each run, `run-cases` as the only runner.
  - `.sdlc/REVIEW.md` now matches the narrowed real-reply rule.
- I found no doc that the diff makes false. Nothing outside `docs/REFERENCE.md` and `docs/FEATURES.md` lists `readiness`'s `candidates` keys, so the new `cases` hint needs no other doc edit. README.md, CONTRIBUTING.md and AGENTS.md say nothing the change contradicts.
- I read the diff, `intent.md`, FEATURES.md and the REFERENCE.md sections above, and searched README.md and CONTRIBUTING.md for `cases` and `candidates`. I did not read `spec.md`, because the change is Tier 1 and has none. I ran no commands beyond reads and greps.
- I didn't check `skills/setup/drafts.md` against REFERENCE.md's `candidates` wording, because REFERENCE.md has no such wording to check it against.
