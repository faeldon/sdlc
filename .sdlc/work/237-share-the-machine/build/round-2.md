I fixed the acceptance check the behaviour reviewer flagged. It now exits 0 under `sh`, under the session shell's `grep`, and with `/usr/bin/grep`; I didn't run it through `sdlc.py accept`. No code or tests changed this round.

- KEPT (behaviour, `checks.md:12`): the reviewer was right. The old `grep -q 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md` exits 1 under this session's shell, even though the line is in the file. Every literal match in the block now uses `grep -qF`. The only regex left is the anchored heading match, which contains neither `$` nor `{`.
- I also added a `-F` check that `"${SDLC_CPUS:-auto}"` appears in `plugins/factory/README.md`, which the old block didn't check. And a line under the section heading now says why `-F` is used.

The default decisions from the last round are still open:
- the spec snippet's formatting;
- the macOS threshold staying at level 2.

`plan.md` is unchanged, and `notes.md` has nothing in it.

- UNTESTABLE: none

## Evidence

$ grep -q 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md   (the old check, reproduced)
exit: 1

$ sed -n 8,26p .sdlc/work/237-share-the-machine/checks.md
## The docs name the share and the memory wait (R14)
…
grep -qF 'SDLC_CPUS' docs/CONTRIBUTING.md
```
exit: 0

$ sh -c "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/237-share-the-machine/checks.md)"
exit: 0

$ eval "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/237-share-the-machine/checks.md)"
exit: 0

$ /usr/bin/grep -qF 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md
exit: 0
