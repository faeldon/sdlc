VERDICT: PASS

The docs still tell the truth after this diff. I checked `AGENTS.md` and `docs/REFERENCE.md` against the code, and `README.md` and `docs/CONTRIBUTING.md` for lines the diff could make false. `AGENTS.md` and `docs/REFERENCE.md` are the two docs the diff edits, and their new claims match the code:
- **`decisions` part:** the new `decisions` part of `preflight`, the `--changed D<n>` option on `--question` and `--preview`, and the `ship --confirmed D2,D3` option all match `cli_preflight` and `cli_ship` in `scripts/sdlc.py`.
- **Cross-reference:** the `AGENTS.md` line on core ticking a run's open defaults at ship's yes matches the REFERENCE.md text.

## Notes
- NIT: docs/REFERENCE.md:~955-960: the new `decisions` sentences leave a very long line before "`sdlc.py ship` stages…"; rewrapping would help. {docs S low}
- Done well: the `AGENTS.md` and `REFERENCE.md` edits agree, and REFERENCE.md describes the `--preview` change as well as the `--question` one.
- Read: `AGENTS.md`, `docs/REFERENCE.md` diff, `scripts/sdlc.py` ship and preflight arguments. I did not read `README.md` or `docs/CONTRIBUTING.md` in full, only checked the diff for anything they say that it would change, and found nothing.
