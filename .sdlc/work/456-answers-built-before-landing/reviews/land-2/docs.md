VERDICT: PASS

No CHANGE lines. The docs match the diff, and the greps found no stale mention of the removed landing fix. These are the places I checked:
- `AGENTS.md` and `docs/REFERENCE.md` describe the landing as never editing code, and the new patch-round mechanism matches.
- The factory README documents the patch round, its steps table, the `[patch]` key, the `unbuilt` signal and the retired `fixed` signal. It also marks `runs/land-fix-carried` as a record only older landings leave.
- The remaining `land-fix` mentions are the README's two historical notes at lines 219 and 1036. `yes, with a change` survives only for the impact override at README 229, `land/SKILL.md` and REFERENCE 2359, which is still correct.

## Notes
- NIT: docs/REFERENCE.md:1141-1145: the line ending "…and lands after. One loop runs at a time, under a run lock in the git common dir" runs well past the surrounding wrap. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:2489: "factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration" is an overlong line. Rewrap it. {docs S low}
- NIT: plugins/factory/README.md:189: "only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same" is overlong. Rewrap it. {docs S low}

Done well:
- The "landing never edits code" rule is stated the same way in the REFERENCE, the README and AGENTS.
- The README's patch round section gives a clear question, a clear record list and a clear stop path.

I read the diffs of `AGENTS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, and the round-3 docs review. I grepped `README.md`, `AGENTS.md`, `docs/*.md`, the factory README and the factory skills for `land-fix`, `--fix`, `Fixed while landing` and `fixed =`. I didn't read the code diff in full. I did not read `docs/CONTRIBUTING.md` or `README.md` line by line; grep found nothing stale in either.
