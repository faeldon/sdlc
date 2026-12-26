VERDICT: PASS

No CHANGE lines. The diff corrects the places that said ship removes a seed, and the docs I read hold no other such claim.

## Notes
- NIT: docs/REFERENCE.md:1199: "its change's close retires" is correct. The sentence it ends is long, so splitting it would read better. {docs S low}
- What is done well:
  - The `docs/REFERENCE.md` edit matches the new `inbox-commit` refusal wording.
  - The `guide/process.md` and `templates/inbox.md` edits agree with `AGENTS.md`'s *The register* paragraph, which says close files or retires the entries a change holds.
  - The `reviewer-docs.md` clause now separates a `Scope: bisect` attempt from the landing's gate.
- What I read:
  - Docs: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`.
  - Files and diffs: the `intent.md`, and the diffs of `REFERENCE.md`, `guide/process.md`, `templates/inbox.md`, `reviewer-docs.md` and `scripts/sdlc.py`.
  - Commands: a grep of the docs for other "at ship" or ship-deletes-entry claims, which found none.
- Not checked: the other reviewer prompts, the arbiter, `skills/idea/SKILL.md` and `.sdlc/setup.json`. I only read the diffs I listed above. The other prompts have the same line count as `reviewer-docs.md`, so I'd expect the same edit.
