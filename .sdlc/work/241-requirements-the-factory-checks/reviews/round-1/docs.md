VERDICT: PASS

No doc I was given states something the diff makes false, and no doc needs a new line.

## Notes

- NIT: plugins/factory/README.md:464: the change-folder tree lists `- STUCK:` and `- UNTESTABLE:` lines but not that `decisions.md` can now carry a `move` answer. `decisions.md` is already described elsewhere, so this is optional. {docs S low}
- Done well: AGENTS.md was updated in the same change, adding `move` and `move_spec()` and noting that autopilot never moves a requirement. The factory README states both the new round-1 decision and its limits (`keep R<n>`, later rounds, Tier 1). The README's step table and decisions section both gained the `move` entry. The new `guide/process.md` slot has its matching prompt in `defaults/SDLC.md`.
- Docs read:
  - AGENTS.md, as diffed.
  - README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, each checked by grep for `UNTESTABLE`, `upgrade to Tier 2`, `move R<n>`, `Verification` and `independently checkable`. None of them describes the changed behaviour, so none is false.
  - plugins/factory/README.md, as diffed.
  - The diffs of `guide/process.md` and `defaults/SDLC.md`.
- Commands run: `git status`, `git diff` and grep only. I did not run the gate. The prompt listed no stale lines.
- I could not confirm that `.sdlc/setup.json` matches what `sdlc.py record` writes. The gate's `drift` check covers that, and the diff touches the file.
