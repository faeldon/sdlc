VERDICT: PASS

No doc now says something false, and the diff adds nothing a reader needs that the docs leave out.

## Notes
- The `REFERENCE.md` records section was rewritten. It now covers the `rebuilt` field, the digest the file is reused by, and the rebuild-when-unsure rule. It also documents the four new tables (`stage`, `review`, `finding`, `fixed_bug`) and what a host's rows hold (counts and fixed words only). It says the file is never refreshed at close, and that retro rebuilds it when stale while survey reads it only while current.
- The `Tests` section text is consistent with this.
- The `CONTRIBUTING.md` Layout row and the `FEATURES.md` entry match the new behaviour.
- I grepped for leftover claims that the file rebuilds on every query or that retro and survey keep their own copy. I found none in `README.md`, `AGENTS.md`, the skills or the agents. The `AGENTS.md` map doesn't mention `sdlc.py records`, so it needs no edit.
- I read `docs/REFERENCE.md` (the records and Tests sections), `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `README.md`, `AGENTS.md`, and `intent.md`.
- I only read the docs diff, not the code. I didn't check the claims about the digest's contents (for example "the plugin's scripts") against `change_records.py`.
- NIT: docs/REFERENCE.md:3723 area: the records section is now long, and the digest inputs and the host-privacy rules could each have their own subheading. {docs S low}
