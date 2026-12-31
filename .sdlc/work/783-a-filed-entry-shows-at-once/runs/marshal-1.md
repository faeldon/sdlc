The order stands as it is: 783 first, then 784.

- **Shared file:** the two changes touch only one file in common, `docs/REFERENCE.md`. Neither depends on the other, so either could legally go first.
- **Size and risk:** 783 is small (+306 −30) and has one sensitive path, `scripts/register_github.py`. 784 is about three times larger (+916 −57), spans 16 paths and has two sensitive paths, `scripts/land_record.py` and `scripts/trackers/github.py`. The rule puts large or risky changes last, so 784 goes on top.
- **Effect:** stacking 783 first keeps it clear of any fault in 784. If the tip goes red, 784 is the more likely cause and the easier one to put back.

No change has become ready since the train began, so there is nothing to add.

RULING: CONTINUE
WHY: 783 is small and 784 is large with two sensitive paths, so the existing order already puts the smaller change first; they share only docs/REFERENCE.md and neither depends on the other.
