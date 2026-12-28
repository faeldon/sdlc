I'd swap the order so 657 lands first and 651 last. Neither change overlaps the other, neither depends on the other, and they're about the same size (+1424 −312 and +1634 −95). Each also touches paths on the sensitive list.

The swap matters because of what 651 edits: `landing.py` and `train.py`, the train's own code. In this repo, close hands itself to the merged script, so if 651 closed first, 657 would close under new train code. Putting 651 last means the code doesn't change under the train until its final close.

Landing 657 first costs nothing at the gate. Its `check.sh` and gate changes are in the tip gate whichever order they stack in.

No change has become ready since the train began, so there's nothing to add.

RULING: ORDER 657-rounds-run-reached-tests, 651-reviews-run-where-they-catch
WHY: no overlaps or dependencies, and both are large and sensitive; 651 edits the train's own landing.py and train.py, so it lands last and the train's code doesn't change under its earlier close
