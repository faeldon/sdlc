- KEPT: security: C1: scripts/register_github.py:274-291: `view()` takes a `retired`/`moved` mark from a comment of any author. Lines 277 and 289 never test `association` against `TRUSTED`, which the notes branch at line 293 does. A stranger's mark on a lower-numbered holder therefore wins `setdefault` and can retire the wrong seed. The fix is to skip untrusted marks in both branches and add the stranger case to `test_a_hostile_comment_changes_no_neighbour`.

## Notes
I read `view()` and the `TRUSTED` uses. I ran nothing. One thing I didn't check: whether the plugin's own retired/moved comments carry a trusted association, because they're posted as the user's gh account. The notes marks are already filtered the same way, so I expect they do.
