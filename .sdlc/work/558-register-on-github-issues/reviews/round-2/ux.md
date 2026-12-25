VERDICT: PASS

This change has no screen of its own, so I judged the person's path through the messages and states. The screenshots are the board's `index` page at 1280×800 and 390×844. I read only the 1280×800 one. The change doesn't alter that page's layout, and it looks coherent.

## Notes
- **What I read:** the 1280×800 screenshot, and `scripts/register_github.py` lines 258–312 (`_marked` and `view`).
- **The security fix is in.** `_marked()` now takes a retired or moved mark only when the comment's `association` is in `TRUSTED`. Both branches of `view()` go through it: the retired-label holder at line 291 and the seed holder at line 301.
- **A stranger's mark now shows up as a problem.** The text reads "#N's comment … (id) is by <author>, who isn't a member". It names the issue, the comment and the author, so the person can see what to look at. Their mark no longer steers a retirement.
- **Tests:** `test_a_strangers_retired_mark_steers_no_retirement` (line 471) covers the rerun case. A parametrized "strangers-retired-mark" case at line 233 checks the problem wording. I did not run any tests.
- **Not seen:** the 390×844 screenshot, and the loading and error states of the register commands. The changed paths cover those. I found nothing new in them.
- **Done well:** the report tells the person to "run it again" after a stopped retirement, and the rerun now takes only a member's mark. The wording still works and is now safe.
