The order stays as it is: 747 is stacked first and 752 goes on top of it.

- **The two changes overlap.** Both edit `plugins/factory/README.md`, `plugins/factory/scripts/factory.py` and `tests/test_land.py`. So the overlap rule doesn't say which goes first.
- **Each is "last" for a different reason.** 747 is large (+1229 −208), but it touches nothing on the sensitive list. 752 is small (+232 −76), but it is the risky one: it edits three sensitive paths, including the landing code (`landing.py`) and the GitHub tracker.
- **Risk is the better reason here.** With 752 on top, a gate or review fault in the landing or tracker code can be patched or put back without holding up 747 below it.
- **Conflicts fall on the smaller change.** Wherever the two clash in the shared files, the fix is made on 752's 232 lines rather than on 747's 1229.
- **Nothing forces another order.** Neither change depends on the other, there are no earlier calls, failures or open instructions, and no change has become ready to add.

RULING: CONTINUE
WHY: 752 is the risky change (three sensitive paths, including landing.py and the GitHub tracker) and the smaller one, so stacking it on 747 keeps risk last and puts the shared-file conflicts on its 232 lines, not on 747's 1229
