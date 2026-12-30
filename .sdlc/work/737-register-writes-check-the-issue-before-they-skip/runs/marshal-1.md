I'm reordering the train so 742 stacks first and 737 goes on top.

- **The overlap:** the two changes overlap only in `docs/REFERENCE.md`. Since each overlaps the other, that doesn't decide which goes first.
- **Neither depends on the other**, so either order is allowed.
- **Size and risk decide it.** 742 is small (+120 -13) and touches no sensitive path. 737 is about six times larger (+787 -116) and edits `scripts/register_github.py`, which is on the sensitive list.

With the small, safe change underneath, 742 can close on its own if the tip goes red because of 737. 737 then carries any rebase over the shared doc. No newly ready changes are listed, so I'm not adding any.

RULING: ORDER 742-a-reply-after-a-slash-command-counts, 737-register-writes-check-the-issue-before-they-skip
WHY: neither depends on the other, and 742 is small with no sensitive paths while 737 is about six times larger and edits the sensitive scripts/register_github.py, so the risky one goes last
