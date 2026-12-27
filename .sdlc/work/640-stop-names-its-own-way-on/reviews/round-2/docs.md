VERDICT: PASS

The kept change is done. `plugins/factory/README.md:360-364` now limits the reset-by-hand claim to the case where a round's code won't apply. Both `--eject` and `--stop` name the reset there, and `--eject` also names itself again. That matches `_rounds_way_on`. The left-edits wording ("change or discard before running `--eject` again, or, after `--stop`, to set aside or discard before that same reset by hand") matches `_left_way_on`.

## Notes
- NIT: plugins/factory/skills/land/resume.md:78: the "Every put-back keeps the landing's records…" line still runs past the wrap width of the paragraph around it, and the next line is long too. Re-wrap it. {docs S low}
- NIT: plugins/factory/README.md:363: "`--eject`'s then names `--eject` again" is still awkward. Say "and, for `--eject`, running it again". {docs S low}

Done well: the README now separates the patch-rounds refusal, which names the reset, from the left-edits refusal, which names only the edit-and-rerun way on. It also covers the `--stop` path.

I read `plugins/factory/README.md` (around lines 350-375), `plugins/factory/skills/land/resume.md` (lines 70-90), and `_left_way_on` and `_rounds_way_on` in `plugins/factory/scripts/train.py`. I also ran `git diff` on the README. I did not re-read AGENTS.md, README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md this round, because the rework didn't touch the areas they cover.
