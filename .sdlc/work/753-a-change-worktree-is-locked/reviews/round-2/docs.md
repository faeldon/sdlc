Fix made; the NIT remains true.

VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1368: the lock paragraph runs long and sits inside the `cleanupPeriodDays` caveat; a short sentence break would read better. {docs S low}
- Done well: the REFERENCE paragraph gives the lock's reason, what close and drop do with it, and how to remove a locked worktree by hand. The rework made `_whole()` and `_comment_whole()` check `id`, `body` and the other comment fields that `view()` reads, so the kept code change was done.
- Read: `docs/REFERENCE.md` (lock paragraph), the diff stat, and `scripts/register_github.py`'s `_whole()` and `_comment_whole()`. I did not read AGENTS.md, README.md or CONTRIBUTING.md again for this round, because the rework touched no doc. I ran no commands or tests.
