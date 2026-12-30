I'm ruling CONTINUE, so the train bisects. The fault is almost certainly 747's, but none of the red lines meets what `factory.py` requires as evidence for a FAULT ruling, so that ruling would be refused anyway.

**Why it's 747's:**
- **What fails:** three tests in `tests/test_land_base.py`. In each, the `land-mend` or `land-reask` prompt sent now ends with an extra paragraph starting "To run the code from before the change, extract it…". The test's expected prompt doesn't have it.
- **Where the paragraph comes from:** 747's new `## before` part in `plugins/factory/prompts/common.md` (its R8–R9). Only 747 edits that file, and it adds the part to the end of every shell role's prompt.
- **Why the tests don't expect it:** at land-1, 747's resolver moved 747's three test edits into `tests/test_land_base.py`, which wasn't one of its conflicted files. The train refused that, citing an edit outside its conflicted files (`runs/land-step.md`), and `test_land_base.py` is not among 747's paths now. So the tests are back to expecting the prompt without the paragraph.
- **752 isn't involved:** it doesn't touch the prompts or this test file.

**Why not FAULT 747:**
- No red line names a path that only 747 edits. The one path the red names, `tests/test_land_base.py`, neither change edits.
- The matching output in 747's folder is from its builder's own test runs in `round-1.evidence.md`, not from a red gate. Its `round-1.gate.md` holds no such lines. The long lines also carry a different commit hash there, so they aren't word for word the same.

The bisect should land on 747, and its patch is to move its three test edits into `tests/test_land_base.py`.

No change can join, so there's no ADD.

RULING: CONTINUE
WHY: 747's new `## before` prompt part is the likely cause, but no red line names a path only 747 edits or appears in a red gate of 747's folder, so the bisect should find it
