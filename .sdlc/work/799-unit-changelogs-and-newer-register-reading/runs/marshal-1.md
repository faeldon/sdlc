I'm keeping the current order: 799 first, then 811.

- **They overlap both ways.** Both changes edit `docs/REFERENCE.md` and `scripts/sdlc.py`, so "overlapped changes first" doesn't pick either one.
- **Size decides it.** 811 is about ten times 799's size (+1764 −66 against +186 −26) across 15 paths, so it goes last. It then stacks on 799's small edits to the two shared files, not the other way round.
- **799's sensitive path doesn't change that.** It touches `scripts/register_github.py`, but that file is its own, and the diff is small. Putting it last would mean stacking it on 811's large edits to the shared files, which risks more conflicts than it avoids.
- **No dependencies either way**, so any order is allowed.
- **Nothing to add.** No change has become ready since the train began.

I read the summary in the prompt but didn't open the change folders; the summary had enough to rule on order.

RULING: CONTINUE
WHY: the two overlap each other on docs/REFERENCE.md and scripts/sdlc.py, neither depends on the other, and 811 is ten times 799's size, so the small change goes first and the large one stacks on it last
