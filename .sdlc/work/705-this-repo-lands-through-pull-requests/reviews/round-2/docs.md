VERDICT: PASS

Both kept changes were made. `docs/CONTRIBUTING.md:43` and `.sdlc/SDLC.md:110` now say a change reaches `main` in the clone through close's direct landing or through the pull after the pull request merges.

## Notes
- NIT: README.md:123: the host-facing line "fast-forwards `main`" is generic, since a host's `land` varies. It may still be worth a pointer to REFERENCE.md's *Landing through a pull request*. {docs S low}
- Done well: the rework matches the wording I proposed, and the two docs now agree with each other.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `.sdlc/SDLC.md`, and the changed lines (via grep and sed). I didn't re-read `docs/REFERENCE.md` this round, because the rework didn't touch it. I ran no commands beyond grep and sed.
