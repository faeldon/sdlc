VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:114: "nothing installed in it" could also say that Git LFS files are left as pointers (`GIT_LFS_SKIP_SMUDGE=1`), so a runner can't read LFS fixtures from the base tree {docs S low}
- NIT: docs/REFERENCE.md:123: the reflowed line "So one config means the same thing…" runs well past the width of the lines around it {docs S low}
- NIT: skills/ship/cases.md:15: the edited line is now longer than the file's wrap {docs S low}

**Done well:** The kept docs change is made as asked. The `{checkout}` bullet in `docs/REFERENCE.md` now tells a runner to read the untracked files along with the diff, and says why. The rewritten comment above `READ_ONLY` in `scripts/sdlc.py` now agrees with `AGENTS.md` and `docs/REFERENCE.md`. The rework to the timeout and interrupt handling made no doc line false.

**Read:**
- `decisions.md` and my round 1 review.
- The current diff of `AGENTS.md`, `docs/REFERENCE.md`, `skills/ship/cases.md` and `scripts/sdlc.py`.
- A grep for cases wording in `README.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `docs/PROCESS.md` and `plugins/factory/README.md`.
- The `land-check` passage in `plugins/factory/README.md`, which still holds.
- Line widths in `docs/REFERENCE.md` and `skills/ship/cases.md`.

I did not run the gate or any tests.
