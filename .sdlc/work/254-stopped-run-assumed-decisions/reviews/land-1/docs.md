VERDICT: PASS

No doc says something false after this diff, and nothing the diff adds is missing from the docs.

## Notes
- NIT: docs/REFERENCE.md:~960: the new `decisions` sentence runs into "`sdlc.py ship` stages the change's…" on one long line, so the paragraph is harder to scan than before. Start a new sentence on its own line or split the paragraph. {docs S low}
- Done well:
  - `assumed.md` says once what the ledger marks mean, and `factory.md` now points to it instead of repeating it.
  - The `--confirmed` and `--changed` flags are named consistently in `SKILL.md`, REFERENCE.md and AGENTS.md.
  - AGENTS.md's factory paragraph records the new write core makes to `decisions.md`, at ship's yes alone.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md (a grep only), docs/REFERENCE.md and the diff of `skills/ship/*`. I ran no command and did not read the code diff, so I haven't checked the flags and `preflight` parts against `sdlc.py`.
