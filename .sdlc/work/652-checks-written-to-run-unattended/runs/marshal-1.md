I'm putting 654 first, then 652, then 653. None of the three depends on another, so the choice comes down to overlap, size and risk:

- **654 goes first.** It is small (+99 −13), and its only overlap is with 652 in `plugins/factory/scripts/factory.py`. Stacking 652 on top of it keeps any conflict in that file on 652's side, the larger change.
- **652 goes second.** It is the largest change (+441 −32 across 16 paths) and also touches `factory.py`, so it should come after the small change it overlaps.
- **653 goes last.** It overlaps neither of the others but has the riskier paths: it changes `.github/workflows/gate.yml` and `tests/remote_gate.py`, both on the base branch's sensitive list. At the tip, putting it back doesn't make the other two re-stack.

There are no earlier calls, failures or open instructions to weigh, and no change has become ready to add.

RULING: ORDER 654-session-starts-written-whole, 652-checks-written-to-run-unattended, 653-chromium-on-the-browser-shard
WHY: 654 is small and overlaps 652 in factory.py, so it goes first; the larger 652 stacks on it; 653 overlaps neither but touches the sensitive gate workflow and remote_gate.py, so it goes last.
