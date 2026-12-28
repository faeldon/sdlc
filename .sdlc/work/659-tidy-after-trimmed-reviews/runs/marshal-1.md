I'm reordering the train to 659, 661, 663, 662, 660. The ruling is based on the overlaps, sizes and sensitive paths given in the prompt. I didn't open the change folders: no change depends on another, and there are no earlier calls, failures or instructions to read.

- **659, 661, 660 all overlap each other.** 659 and 660 both edit `factory.py`. 659 and 661 both edit `tests/test_board.py`. 660 and 661 both edit `docs/REFERENCE.md`. 659 and 661 are moderate in size (+133 -63 and +158 -28) and touch no sensitive paths, so they go first.
- **660 goes last.** It is by far the largest (+672 -61), it edits the sensitive `landing.py`, and it overlaps both 659 and 661. At the tip it takes in their factory and reference edits only once. If it needs a patch round, no other change is stacked on top of it to re-stack.
- **663 and 662 go in the middle.** Neither overlaps any other change. 663 is tiny (+4 -2, the manifests). 662 is small but changes both CI workflows, so it goes after 663 and just before 660.

There is nothing to add: no change has become ready since the train began.

RULING: ORDER 659-tidy-after-trimmed-reviews, 661-register-shows-what-is-free, 663-manifests-say-what-ships, 662-checkout-v7-setup-uv-v10, 660-reports-reads-and-fixed-nits
WHY: 659 and 661 overlap the most and are moderate with nothing sensitive, so they go first; 663 and 662 overlap nothing and are small, though both touch sensitive paths (manifests, workflows), so they go in the middle; 660 is the largest (+672), edits the sensitive landing.py and overlaps 659 and 661 in factory.py and REFERENCE.md, so it goes last, where any patch round it needs re-stacks nothing above it
