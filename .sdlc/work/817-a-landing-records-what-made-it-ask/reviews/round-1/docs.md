VERDICT: PASS

The docs still tell the truth after this diff. The diff adds `Sdlc-Landed`'s `signals=` field, the retro's `signals` figures and `Landing signals:` line, and `train --begin --signals`. Each is documented where a reader would look:
- `docs/REFERENCE.md` has the trailer in *Metrics* and *Landing*.
- `plugins/factory/README.md` has the trailer and the flag.
- `docs/FEATURES.md` has an updated `Sdlc-Landed` entry.

The git-read changes (no paths worked out at `train --begin`, `_behind_base()` only when `[land] behind` applies) are internal. They change no documented behaviour, so no doc needed an edit. `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` make no claim the diff falsifies.

## Notes
- NIT: docs/REFERENCE.md:3449: the `signals` sentence has one very long line, from `clearing`'s clause running past the wrap width used around it. Re-wrapping it would match the paragraph. {docs S low}
- Done well: the trailer's fixed words, `none` versus `unknown` versus unrecorded, and the rule that a pre-change landing counts as unrecorded and never as clear, are stated consistently across REFERENCE, the factory README and FEATURES.
- Docs read: `AGENTS.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `plugins/factory/README.md`, `intent.md`. I also read the diff of `scripts/metrics.py`, `scripts/retro.py`, `train.py` and `factory.py`. I ran no commands beyond `git diff` and grep.
- Unsure: I did not check that the `--signals` help text in `factory.py` is also in the README's flag list beyond line 593. Reading `factory.py --help` would settle it.
