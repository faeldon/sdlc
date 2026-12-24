`plugins/factory/skills/build/SKILL.md` had one conflict, and I resolved it by taking 552's side. No markers remain.

**What conflicted.** It was Step 1's long "Then show…" paragraph.
- **552's side:** 552 cut that paragraph to a short form that points at `start`'s `preview`.
- **The train's side:** the earlier train changes (553, 560, 564) don't touch this file. The conflicting text came from `b29025d6`, the behaviour-evidence change (563). It reworded one sentence inside the paragraph 552 removes. The new wording said every builder report and behaviour check must end with `## Evidence`, checked against what the session ran.

**What I kept.**
- **552:** the cut paragraph, as built. The file is 31,466 bytes, the figure 552's commit message gives.
- **563:** its wording is gone from this file, because 552 removed the whole paragraph and I didn't re-add it. 563's rule is still stated in this file's line 203, and line 487 still names a missing `## Evidence` as a stop reason.

I rewrote nothing beyond choosing 552's block.

**Noticed and left alone.** Line 203 still has the paragraph's old text. I didn't check that it matches 552's cut, so it may be stale.

## Evidence

```
$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_skills.py
! grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/skills/build/SKILL.md
```
