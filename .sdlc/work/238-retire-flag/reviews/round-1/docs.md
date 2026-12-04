VERDICT: PASS

The docs still tell the truth after this diff. `README.md`, `docs/FEATURES.md` and `docs/REFERENCE.md` already name `--retire`, and no line says something it makes false.

## Notes
- NIT: docs/REFERENCE.md:565: the new sentence sits mid-paragraph, between the retire rules and the `sdlc.py bugs` listing. A short paragraph of its own would be easier to find. {docs S low}
- Done well: the README, FEATURES and REFERENCE edits are worded the same way as the skills' own text, and both skills' argument hints and descriptions name `--retire`.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, along with `intent.md`, the diff of both skills, and the edits to `docs/FEATURES.md`. I grepped `CONTRIBUTING.md` and `AGENTS.md` for "retire" and found nothing the diff makes stale. I did not open the test diff or the gate record.
